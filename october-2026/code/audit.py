"""Audit one deletion request: link evidence to the person, reconstruct the
state of every linked record at audit_at, apply deletion_rules.csv and emit the
ordered findings / remediation / verification steps."""
from __future__ import annotations

from collections import defaultdict

from data import Dataset, norm_phone
from evidence import PRESENT_STATES, EvidenceStore, classify
from identity import Identity, resolve_identity
from intent import classify_intent
from linking import link_by_activity

FINDING_ORDER = ["REPORT_REMAINING_RECORD", "REPORT_EXPOSED_PII", "REPORT_ACTIVE_DATA_FLOW", "REPORT_RESTORE_RISK"]
REMEDIATION_ORDER = ["DISABLE_DATA_FLOW", "BLOCK_RESTORE", "DELETE_RECORD", "REDACT_RECORD", "ANONYMIZE_RECORD"]
VERIFY_ORDER = ["VERIFY_RECORD_ABSENT", "VERIFY_RECORD_PRESENT", "VERIFY_RECORD_REDACTED",
                "VERIFY_RECORD_ANONYMIZED", "VERIFY_DATA_FLOW_DISABLED", "VERIFY_RESTORE_BLOCKED"]
STATE_FOR_OP = {
    "REPORT_REMAINING_RECORD": "PRESENT", "REPORT_EXPOSED_PII": "PRESENT", "REPORT_ACTIVE_DATA_FLOW": "ACTIVE",
    "REPORT_RESTORE_RISK": "ACTIVE", "DISABLE_DATA_FLOW": "DISABLED", "BLOCK_RESTORE": "BLOCKED",
    "DELETE_RECORD": "ABSENT", "REDACT_RECORD": "REDACTED", "ANONYMIZE_RECORD": "ANONYMIZED",
    "VERIFY_RECORD_ABSENT": "ABSENT", "VERIFY_RECORD_PRESENT": "PRESENT", "VERIFY_RECORD_REDACTED": "REDACTED",
    "VERIFY_RECORD_ANONYMIZED": "ANONYMIZED", "VERIFY_DATA_FLOW_DISABLED": "DISABLED",
    "VERIFY_RESTORE_BLOCKED": "BLOCKED",
}
SYSTEM_OF_TYPE = {
    "USER_PROFILE": "account_service", "SEARCH_INDEX_ENTRY": "search_service", "SUPPORT_MESSAGE": "support_platform",
    "SUPPORT_ATTACHMENT": "support_platform", "ANALYTICS_PROFILE": "analytics_platform",
    "SECURITY_AUDIT_LOG": "security_service", "BACKUP_ARCHIVE": "backup_service", "USER_EXPORT": "export_service",
    "DATA_FLOW": "integration_service", "ACCOUNT_TOMBSTONE": "identity_service", "LEGAL_HOLD_RECORD": "legal_service",
    "MARKETING_PROFILE": "marketing_platform",
}


def rule_actions(ds: Dataset) -> dict:
    return {r["data_category"]: r["required_action"] for r in ds.rules}


def identifier_keys(ident: Identity) -> set:
    keys = set(ident.emails) | set(ident.hashes) | {"tel:" + p for p in ident.phones}
    if ident.user_id:
        keys.add(ident.user_id)
    return keys


def link_resources(ident: Identity, store: EvidenceStore, audit_at: str) -> set:
    """Which resources belong to this person?  Linking may use any evidence file, even one captured
    after audit_at (it only tells us who a record belongs to); the *state* is still read at audit_at."""
    keys = identifier_keys(ident)
    return {o.resource_id for o in store.obs if o.subjects & keys}


def resolve_state(resource_id: str, store: EvidenceStore, audit_at: str):
    """State of a record at audit_at.

    A record can live in several copies (primary store, replica).  Each copy is judged by its own
    latest evidence; the record counts as present if ANY copy still holds it.  Evidence only counts
    once the file itself exists at audit time, whatever times its records claim."""
    mine = [o for o in store.obs if o.resource_id == resource_id and o.captured_at <= audit_at]
    timely = [o for o in mine if o.file_time <= audit_at]          # file existed at audit time
    # a file exported after audit_at is only a fallback, for records nothing timely describes
    events = [(o.captured_at, o.state, o.file_id, o.store, o.file_time, o) for o in (timely or mine)]
    system, rtype = classify(resource_id)
    if events:
        rtype = next((e[5].rtype for e in events if e[5].rtype != "UNKNOWN"), events[0][5].rtype)
        system = events[0][5].system
    if rtype is None:
        return None
    if rtype not in ("SECURITY_AUDIT_LOG", "LEGAL_HOLD_RECORD"):
        for c in store.coverage:   # a full-table SQL snapshot that lacks the record proves it is absent from that copy
            if c.captured_at <= audit_at and c.system == system and c.rtype in (None, rtype) and resource_id not in c.resource_ids:
                events.append((c.captured_at, "ABSENT", c.file_id, c.store, c.captured_at, None))
    if not events:
        return None
    latest_per_copy = {}
    for ev in sorted(events, key=lambda e: (e[0], e[1] in PRESENT_STATES, e[4], e[2])):
        latest_per_copy[ev[3]] = ev                    # later (or, at a tie, data-holding) event wins per copy
    copies = list(latest_per_copy.values())
    present = [c for c in copies if c[1] in PRESENT_STATES]
    pool = present or copies
    chosen = sorted(pool, key=lambda e: (e[0], e[4], e[2]))[-1]
    return {"rtype": rtype, "system": system, "state": chosen[1], "file_id": chosen[2], "time": chosen[0]}


def plan_for(rtype: str, state: str, action: str):
    """Return (finding_op | None, remediation_op | None, verification_op | None).

    The observed state decides what is wrong; deletion_rules.csv decides how to fix it:
      FOUND         -> a record that should be gone still exists          -> DELETE
      IDENTIFIABLE  -> a kept record still carries identifiers            -> REDACT / ANONYMIZE
      NOT_FOUND     -> already gone                                       -> verify absent
    """
    absent = state in ("NOT_FOUND", "ABSENT")
    if rtype == "BACKUP_ARCHIVE":
        return (("REPORT_RESTORE_RISK", "BLOCK_RESTORE", "VERIFY_RESTORE_BLOCKED") if state == "ACTIVE"
                else (None, None, "VERIFY_RESTORE_BLOCKED"))
    if rtype == "DATA_FLOW":
        return (("REPORT_ACTIVE_DATA_FLOW", "DISABLE_DATA_FLOW", "VERIFY_DATA_FLOW_DISABLED") if state == "ACTIVE"
                else (None, None, "VERIFY_DATA_FLOW_DISABLED"))
    if absent:
        return (None, None, "VERIFY_RECORD_ABSENT")
    if state == "REDACTED":
        return (None, None, "VERIFY_RECORD_REDACTED")
    if state == "ANONYMIZED":
        return (None, None, "VERIFY_RECORD_ANONYMIZED")
    if action == "RETAIN":
        if state == "IDENTIFIABLE":
            return ("REPORT_EXPOSED_PII", "REDACT_RECORD", "VERIFY_RECORD_REDACTED")
        return (None, None, "VERIFY_RECORD_PRESENT")
    if state == "IDENTIFIABLE" and action in ("REDACT", "ANONYMIZE"):
        remedy = "REDACT_RECORD" if action == "REDACT" else "ANONYMIZE_RECORD"
        check = "VERIFY_RECORD_REDACTED" if action == "REDACT" else "VERIFY_RECORD_ANONYMIZED"
        return ("REPORT_EXPOSED_PII", remedy, check)
    return ("REPORT_REMAINING_RECORD", "DELETE_RECORD", "VERIFY_RECORD_ABSENT")


def build_steps(items: list, complete: bool) -> list:
    """items: dicts with system, resource, finding, remediation, verification, file_id."""
    groups = {"FINDING": [], "REMEDIATION": [], "VERIFICATION": []}
    for it in items:
        if it["finding"]:
            groups["FINDING"].append((it["finding"], it, it["file_id"]))
        if it["remediation"]:
            groups["REMEDIATION"].append((it["remediation"], it, ""))
        if it["verification"]:
            groups["VERIFICATION"].append((it["verification"], it, it["file_id"] if complete else ""))
    steps, n = [], 0
    for phase, order in (("FINDING", FINDING_ORDER), ("REMEDIATION", REMEDIATION_ORDER), ("VERIFICATION", VERIFY_ORDER)):
        for op, it, ev in sorted(groups[phase], key=lambda g: (order.index(g[0]), g[1]["system"], g[1]["resource"])):
            n += 1
            steps.append({"step_no": n, "phase": phase, "system_id": it["system"], "resource_id": it["resource"],
                          "operation": op, "state": STATE_FOR_OP[op], "evidence_id": ev})
    return steps


def build_links(ds: Dataset, store: EvidenceStore, cases: list) -> dict:
    """Resources per case: first through evidence, then (for records with no identifiers left)
    through the deletion worker's activity.  `cases` must contain every known request."""
    ev = {c["case_id"]: link_resources(resolve_identity(ds, c["email"], c["audit_at"]), store, c["audit_at"]) for c in cases}
    asking = [c for c in cases if classify_intent(c["request_text"])[0]]
    extra = link_by_activity(ds.activity, asking, ev)
    extra = {c["case_id"]: extra.get(c["case_id"], set()) for c in cases}
    return {cid: ev[cid] | extra[cid] for cid in ev}


def audit_case(ds: Dataset, store: EvidenceStore, case: dict, links: dict):
    wants_deletion, _reason = classify_intent(case["request_text"])
    if not wants_deletion:
        return "NOT_APPLICABLE", []
    ident = resolve_identity(ds, case["email"], case["audit_at"])
    actions = rule_actions(ds)
    items = []
    for rid in sorted(links[case["case_id"]]):
        st = resolve_state(rid, store, case["audit_at"])
        if not st:
            continue
        action = actions.get(st["rtype"])
        finding, remediation, verification = plan_for(st["rtype"], st["state"], action)
        if not (finding or verification):
            continue
        items.append({"system": SYSTEM_OF_TYPE.get(st["rtype"], st["system"]), "resource": rid, "finding": finding,
                      "remediation": remediation, "verification": verification, "file_id": st["file_id"]})
    complete = not any(i["finding"] for i in items)
    return ("COMPLETE" if complete else "INCOMPLETE"), build_steps(items, complete)