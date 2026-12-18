"""Evidence reader.

Every evidence file (JSON, SQL snapshot, log, text) is converted into the same
two structures:

* Obs      - one observation: "at time T, resource R of type X was in state S,
             and the record mentions these identifiers".
* Coverage - "this store/collection was captured at time T and listed exactly
             these resource ids", so a missing id means the record is absent.

Everything downstream (linking, state reconstruction, policy) works on these.
Images and PDFs are handled separately (see vision.py).
"""
from __future__ import annotations

import json
import re
import sqlite3
from dataclasses import dataclass, field
from pathlib import Path

from data import norm_email, norm_phone

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")
USER_RE = re.compile(r"\buser_\d+\b")
HASH_RE = re.compile(r"\b[0-9a-f]{64}\b")
PHONE_RE = re.compile(r"\+\d[\d ()\-]{6,}\d")

PREFIX_TYPES = [  # resource id prefix -> (system, record type)
    ("account_", "account_service", "USER_PROFILE"),
    ("search_", "search_service", "SEARCH_INDEX_ENTRY"),
    ("support_", "support_platform", "SUPPORT_MESSAGE"),
    ("analytics_", "analytics_platform", "ANALYTICS_PROFILE"),
    ("audit_record_", "security_service", "SECURITY_AUDIT_LOG"),
    ("backup_", "backup_service", "BACKUP_ARCHIVE"),
    ("export_", "export_service", "USER_EXPORT"),
    ("data_flow_", "integration_service", "DATA_FLOW"),
    ("tombstone_", "identity_service", "ACCOUNT_TOMBSTONE"),
    ("legal_", "legal_service", "LEGAL_HOLD_RECORD"),
    ("marketing_", "marketing_platform", "MARKETING_PROFILE"),
]
COLLECTION_TYPES = {
    "customer_profiles": "USER_PROFILE", "customer_analytics_reports": "ANALYTICS_PROFILE",
    "backup_catalog": "BACKUP_ARCHIVE", "connector_configurations": "DATA_FLOW",
    "customer_search_documents": "SEARCH_INDEX_ENTRY", "security_audit_events": "SECURITY_AUDIT_LOG",
    "support_conversations": "SUPPORT_MESSAGE", "ticket_attachments": "SUPPORT_ATTACHMENT",
    "customer_export_jobs": "USER_EXPORT", "deleted_customer_references": "ACCOUNT_TOMBSTONE",
    "retained_order_records": "LEGAL_HOLD_RECORD", "marketing_profiles": "MARKETING_PROFILE",
}
TABLE_TYPES = {
    "backup_restore_entries": "BACKUP_ARCHIVE", "connector_subscriptions": "DATA_FLOW",
    "customer_analytics_profiles": "ANALYTICS_PROFILE", "customer_exports": "USER_EXPORT",
    "customer_profiles": "USER_PROFILE", "customer_profiles_primary": "USER_PROFILE",
    "customer_profiles_failover_replica": "USER_PROFILE", "customer_search_documents": "SEARCH_INDEX_ENTRY",
    "search_documents_primary": "SEARCH_INDEX_ENTRY", "security_audit_records": "SECURITY_AUDIT_LOG",
    "support_records": "SUPPORT_MESSAGE",
}
STATE_WORDS = {"FOUND", "NOT_FOUND", "IDENTIFIABLE", "ANONYMIZED", "REDACTED", "ACTIVE", "DISABLED", "BLOCKED"}
PRESENT_STATES = {"FOUND", "IDENTIFIABLE", "ACTIVE"}


@dataclass
class Obs:
    file_id: str
    captured_at: str
    system: str
    resource_id: str
    rtype: str
    state: str
    subjects: frozenset = frozenset()
    raw: dict = field(default_factory=dict, repr=False)
    file_time: str = ""          # when the evidence *file* was captured (evidence_files.csv)
    store: str = ""              # which copy of the data this observation describes


@dataclass
class Coverage:
    file_id: str
    captured_at: str
    system: str
    rtype: str | None            # None = any record type of that system
    resource_ids: frozenset = frozenset()
    store: str = ""


def classify(resource_id: str) -> tuple[str | None, str | None]:
    for prefix, system, rtype in PREFIX_TYPES:
        if resource_id.startswith(prefix):
            return system, rtype
    return None, None


def subjects_of(obj) -> frozenset:
    """Every identifier mentioned anywhere inside a record."""
    text = json.dumps(obj, ensure_ascii=False) if not isinstance(obj, str) else obj
    out = {norm_email(e) for e in EMAIL_RE.findall(text)}
    out |= set(USER_RE.findall(text))
    out |= set(HASH_RE.findall(text))
    out |= {"tel:" + norm_phone(p) for p in PHONE_RE.findall(text)}
    return frozenset(out)


def _present(v) -> bool:
    return v not in (None, "", "null", "None")


def state_of(rec: dict, rtype: str) -> str:
    """Derive the observable state of one record row."""
    for key in ("result", "state"):
        if str(rec.get(key, "")).upper() in STATE_WORDS:
            return str(rec[key]).upper()
    if "status_code" in rec:
        return "NOT_FOUND" if int(rec["status_code"]) == 404 else "FOUND"
    if rtype == "DATA_FLOW" and "enabled" in rec:
        return "ACTIVE" if str(rec["enabled"]).lower() in ("true", "1") else "DISABLED"
    if rtype == "BACKUP_ARCHIVE" and "restore_allowed" in rec:
        return "ACTIVE" if str(rec["restore_allowed"]).lower() in ("true", "1") else "BLOCKED"
    if rtype == "USER_EXPORT" and "download_available" in rec:
        return "FOUND" if str(rec["download_available"]).lower() in ("true", "1") else "NOT_FOUND"
    if "hits" in rec and isinstance(rec["hits"], dict):
        return "FOUND" if rec["hits"].get("total", 0) else "NOT_FOUND"
    if rtype == "ANALYTICS_PROFILE":
        ident = [rec.get(k) for k in ("user_id", "customer_reference", "email", "phone", "email_hash")]
        return "IDENTIFIABLE" if any(_present(v) for v in ident) else "ANONYMIZED"
    if rtype == "ACCOUNT_TOMBSTONE":
        ident = [rec.get(k) for k in ("name", "email", "phone", "email_hash")]
        return "IDENTIFIABLE" if any(_present(v) for v in ident) else "REDACTED"
    if rtype == "SUPPORT_MESSAGE" and any(k in rec for k in ("requester_email", "requester_name", "requester_phone")):
        ident = [rec.get(k) for k in ("requester_email", "requester_name", "requester_phone")]
        return "IDENTIFIABLE" if any(_present(v) for v in ident) else "REDACTED"
    if rtype == "SUPPORT_MESSAGE":
        text = json.dumps(rec, ensure_ascii=False)
        if "[REDACTED]" in text.upper() or "REDACTED" in text.upper():
            return "REDACTED"
        return "IDENTIFIABLE" if EMAIL_RE.search(text) or PHONE_RE.search(text) else "FOUND"
    return "FOUND"


def make_obs(rec: dict, file_id: str, captured_at: str, system: str | None = None,
             rtype: str | None = None) -> Obs | None:
    rid = rec.get("resource_id")
    if not rid:
        return None
    p_system, p_rtype = classify(rid)
    system = rec.get("system") or p_system or system or "unknown"
    rtype = rec.get("record_type") or rtype or p_rtype or "UNKNOWN"
    if rtype == "SUPPORT_MESSAGE" and ("file_name" in rec and "uploaded_by" in rec):
        rtype = "SUPPORT_ATTACHMENT"
    body = {k: v for k, v in rec.items() if k not in ("resource_id",)}
    subs = subjects_of(body)
    if rec.get("lookup_value"):
        subs = subs | subjects_of(str(rec["lookup_value"]))
    return Obs(file_id, rec.get("recorded_at") or rec.get("observed_at") or captured_at,
               system, rid, rtype, state_of(rec, rtype), subs, rec)


# ---------------------------------------------------------------- parsers
def parse_txt(path: Path, file_id: str, captured_at: str):
    obs = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("- ") or line.count("|") < 5:
            continue
        ts, system, rid, rtype, state, subject = [p.strip() for p in line[2:].split("|", 5)]
        rec = {"resource_id": rid, "system": system, "record_type": rtype, "result": state,
               "subject_reference": subject, "recorded_at": ts}
        o = make_obs(rec, file_id, ts)
        if o:
            obs.append(o)
    return obs, []


def _collection_coverage(file_id, ts, system, collection, records):
    rtype = COLLECTION_TYPES.get(collection)
    if rtype is None:
        return None
    ids = frozenset(r.get("resource_id") for r in records if r.get("resource_id"))
    return Coverage(file_id, ts, system, rtype, ids)


def parse_json(path: Path, file_id: str, captured_at: str):
    d = json.loads(path.read_text(encoding="utf-8"))
    obs, cov = [], []
    if "service_exports" in d:
        for svc, lists in d["service_exports"].items():
            for items in lists.values():
                for r in items:
                    o = make_obs(r, file_id, r.get("observed_at") or d.get("exported_at") or captured_at, svc)
                    if o:
                        obs.append(o)
    elif "snapshots" in d:
        for s in d["snapshots"]:
            ts = s.get("captured_at") or captured_at
            rtype = COLLECTION_TYPES.get(s["collection"])
            for r in s["records"]:
                o = make_obs(r, file_id, ts, s["data_store"], rtype)
                if o:
                    obs.append(o)
    else:
        ts = d.get("captured_at") or d.get("exported_at") or captured_at
        collection = d.get("collection")
        for r in d.get("records", []):
            o = make_obs(r, file_id, ts, d.get("source"), COLLECTION_TYPES.get(collection))
            if o:
                obs.append(o)
    return obs, cov


def parse_sql(path: Path, file_id: str, captured_at: str):
    con = sqlite3.connect(":memory:")
    con.row_factory = sqlite3.Row
    con.executescript(path.read_text(encoding="utf-8"))
    obs, cov = [], []
    tables = [r[0] for r in con.execute("select name from sqlite_master where type='table'")]
    scope = [r["origin_system"] for r in con.execute("select * from snapshot_scope")] if "snapshot_scope" in tables else []
    for t in tables:
        if t == "snapshot_scope":
            continue
        rows = [dict(r) for r in con.execute(f"select * from {t}")]
        if "record_json" in rows[0] if rows else False:
            for r in rows:
                rec = json.loads(r["record_json"])
                rec["resource_id"] = r["resource_id"]
                o = make_obs(rec, file_id, captured_at, r["origin_system"])
                if o:
                    obs.append(o)
            for system in set([r["origin_system"] for r in rows]) | set(scope):
                cov.append(Coverage(file_id, captured_at, system, None,
                                    frozenset(r["resource_id"] for r in rows if r["origin_system"] == system)))
            continue
        rtype = TABLE_TYPES.get(t)
        for r in rows:
            o = make_obs(r, file_id, captured_at, None, rtype)
            if o:
                o.store = "replica" if "replica" in t else ""
                obs.append(o)
        if rtype:
            system = (classify(rows[0]["resource_id"])[0] if rows else None)
            system = system or {"USER_PROFILE": "account_service", "SEARCH_INDEX_ENTRY": "search_service",
                                "ANALYTICS_PROFILE": "analytics_platform", "SECURITY_AUDIT_LOG": "security_service",
                                "SUPPORT_MESSAGE": "support_platform", "BACKUP_ARCHIVE": "backup_service",
                                "DATA_FLOW": "integration_service", "USER_EXPORT": "export_service"}[rtype]
            cov.append(Coverage(file_id, captured_at, system, rtype, frozenset(r["resource_id"] for r in rows),
                                "replica" if "replica" in t else ""))
    return obs, cov


KV_RE = re.compile(r'(\w+)=("[^"]*"|\S+)')
TRACE_RE = re.compile(r"\btr-[\w-]+")
NULLS = (None, "", "null", "None")


def _line_to_kv(line: str) -> dict:
    """Read one log line in any of the formats found in the evidence set:
    key=value, syslog, bracketed, pipe separated, JSON lines and the cloud
    export where everything is escaped inside message="..."."""
    text = line
    m = re.search(r'message="(.*)"\s*$', line)
    if m:                                             # cloud runtime export
        text = m.group(1).replace('\\"', '"') + " " + line[:m.start()]
    kv: dict = {}
    j = re.search(r"\{.*\}", line)
    if j:                                             # JSON lines
        try:
            kv.update({k: str(v) for k, v in json.loads(j.group(0)).items()})
        except ValueError:
            pass
    kv.update({k: v.strip('"') for k, v in KV_RE.findall(text)})
    if "event" not in kv:
        m = re.search(r"\] (\w+): ", line) or re.search(r"\| (\w+) \| \w+=", line)
        if m:
            kv["event"] = m.group(1)
    t = TRACE_RE.search(line)
    kv.setdefault("trace_id", kv.get("requestId") or (t.group(0) if t else ""))
    return kv


def _flag(v) -> bool:
    return str(v).lower() == "true"


def _log_state(event: str, kv: dict) -> str | None:
    if event == "profile_lookup_completed":
        return "NOT_FOUND" if kv.get("rows") == "0" or kv.get("http_status") == "404" else "FOUND"
    if event == "index_query_completed":
        return "FOUND" if kv.get("result") == "hit" else "NOT_FOUND"
    if event in ("contact_query_completed", "contact_lookup_completed"):
        return "FOUND" if kv.get("rows", "0") not in ("0", "") else "NOT_FOUND"
    if event in ("message_pii_scan", "attachment_pii_scan"):
        return "IDENTIFIABLE"
    if event == "message_read":
        return "IDENTIFIABLE" if EMAIL_RE.search(kv.get("message_text", "")) else "REDACTED"
    if event in ("analytics_profile_read", "analytics_identity_scan"):
        if kv.get("direct_identifiers") is not None:
            return "ANONYMIZED" if kv["direct_identifiers"] == "0" else "IDENTIFIABLE"
        return "IDENTIFIABLE" if kv.get("matched_value") else "ANONYMIZED"
    if event == "analytics_profile_read_completed":
        ident = [kv.get(k) for k in ("customer_reference", "email", "phone", "email_hash")]
        return "IDENTIFIABLE" if any(v not in NULLS for v in ident) else "ANONYMIZED"
    if event == "audit_record_read_completed":
        return "FOUND" if kv.get("rows", "1") != "0" else "NOT_FOUND"
    if event in ("connector_config_read_completed", "connector_config_loaded", "connector_heartbeat"):
        return "ACTIVE" if _flag(kv.get("enabled")) and kv.get("scheduler_registered", "true") != "false" else "DISABLED"
    if event == "restore_policy_read_completed":
        return "ACTIVE" if _flag(kv.get("restore_allowed")) else "BLOCKED"
    if event == "restore_candidate_evaluated":
        return "ACTIVE" if _flag(kv.get("eligible")) and not _flag(kv.get("deletion_block")) else "BLOCKED"
    if event == "restore_authorization_completed":
        return "BLOCKED" if kv.get("decision") == "deny" else "ACTIVE"
    if event in ("export_metadata_read_completed", "export_download_check_completed"):
        return "FOUND" if _flag(kv.get("available")) else "NOT_FOUND"
    if event == "support_ticket_read_completed":
        ident = [kv.get(k) for k in ("customer_reference", "requester_email", "requester_name", "requester_phone")]
        return "IDENTIFIABLE" if any(v not in NULLS for v in ident) else "REDACTED"
    if event == "record_lookup":
        return kv.get("result") if kv.get("result") in STATE_WORDS else None
    return None


def parse_log(path: Path, file_id: str, captured_at: str):
    lines = []
    for line in path.read_text(encoding="utf-8").splitlines():
        kv = _line_to_kv(line)
        first = line.split(" ", 1)[0]
        kv["_ts"] = first if re.match(r"\d{4}-\d\d-\d\dT", first) else captured_at
        lines.append(kv)
    trace_subjects: dict = {}                         # identifiers named anywhere in the same trace
    for kv in lines:
        t = kv.get("trace_id")
        if t:
            vals = " ".join(str(v) for k, v in kv.items() if not k.startswith("_"))
            trace_subjects.setdefault(t, set()).update(subjects_of(vals))
    obs = []
    for kv in lines:
        rid, event = kv.get("resource_id"), kv.get("event", "")
        if not rid:
            continue
        if event.endswith("_complete"):
            event += "d"
        state = _log_state(event, kv)
        if not state:
            continue
        subs = set(trace_subjects.get(kv.get("trace_id"), set()))
        subs |= subjects_of(" ".join(str(v) for k, v in kv.items() if not k.startswith("_")))
        p_system, p_rtype = classify(rid)
        rtype = kv.get("record_type") or p_rtype or "UNKNOWN"
        obs.append(Obs(file_id, kv["_ts"], kv.get("system") or p_system or "unknown", rid, rtype, state,
                       frozenset(subs), kv))
    return obs, []


PARSERS = {".txt": parse_txt, ".json": parse_json, ".sql": parse_sql, ".log": parse_log}


@dataclass
class EvidenceStore:
    obs: list = field(default_factory=list)
    coverage: list = field(default_factory=list)
    unread: list = field(default_factory=list)       # images / pdfs / failures


def load_evidence(ds) -> EvidenceStore:
    import vision                                     # imported here: vision itself imports this module
    known = {norm_email(r["email"]): r for r in ds.identities}
    cache = vision._load_cache()
    catalog = vision.catalog_from_activity(ds.activity)
    store = EvidenceStore()
    for row in ds.evidence:
        path = ds.dataset_dir / row["file_path"]
        suffix = path.suffix.lower()
        if suffix == ".png":
            parser = lambda p, fid, ts: vision.parse_image(p, fid, ts, row["file_path"], known, ds.identity_by_user, cache, catalog)
        elif suffix == ".pdf":
            parser = vision.parse_pdf
        else:
            parser = PARSERS.get(suffix)
        if parser is None:
            store.unread.append(row)
            continue
        try:
            o, c = parser(path, row["file_id"], row["captured_at"])
        except Exception as exc:                      # keep going, but never silently
            store.unread.append({**row, "error": repr(exc)})
            continue
        replica_file = "replica" in row["file_path"].lower()
        for item in o:
            item.file_time = row["captured_at"]
            if replica_file:
                item.store = "replica"
        for item in c:
            if replica_file:
                item.store = "replica"
        store.obs.extend(o)
        store.coverage.extend(c)
    return store