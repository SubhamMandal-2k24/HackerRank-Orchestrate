"""Extra evaluation cases written by hand (not taken from the provided dataset).

Each case builds a tiny in-memory world - a few users, some observations - and states what a
correct audit must say.  They test behaviour the sample answers only touch indirectly: aliases,
look-alike people, replicas, retention, recreation paths and the audit-time cut-off.
The real deletion rules from dataset/deletion_rules.csv are used, so policy is not re-implemented here.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from audit import audit_case, build_links           # noqa: E402
from data import DATASET, Dataset, email_hash, read_csv  # noqa: E402
from evidence import Coverage, EvidenceStore, Obs, subjects_of  # noqa: E402

AUDIT_AT = "2026-09-10T12:00:00Z"


def identity(user_id, name, email, phone):
    return {"user_id": user_id, "name": name, "email": email, "phone": phone,
            "email_hash": email_hash(email), "created_at": "2025-01-01T00:00:00Z",
            "updated_at": "2026-01-01T00:00:00Z"}


def obs(file_id, rid, rtype, system, state, subject_text="", at="2026-09-09T10:00:00Z", file_time=None, store=""):
    return Obs(file_id, at, system, rid, rtype, state, subjects_of(subject_text), {}, file_time or at, store)


def world(identities, audit=(), evidence_obs=(), coverage=()):
    ds = Dataset(requests=[], identities=list(identities), audit=list(audit), activity=[],
                 rules=read_csv(DATASET / "deletion_rules.csv"), evidence=[])
    return ds, EvidenceStore(obs=list(evidence_obs), coverage=list(coverage))


def request(case_id, email, text="Please delete my account and personal data."):
    return {"case_id": case_id, "email": email, "requested_at": "2026-09-01T09:00:00Z",
            "reported_status": "COMPLETE", "reported_at": "2026-09-02T09:00:00Z",
            "audit_at": AUDIT_AT, "request_text": text}


def run(ds, store, case):
    links = build_links(ds, store, [case])
    status, steps = audit_case(ds, store, case, links)
    return status, [(s["phase"], s["operation"], s["resource_id"], s["evidence_id"]) for s in steps]


def case_not_applicable():
    u = identity("user_900", "Dana Fox", "dana.fox@example.com", "+15550001")
    ds, st = world([u], evidence_obs=[obs("evidence_900", "account_9001", "USER_PROFILE", "account_service", "FOUND", u["email"])])
    got = run(ds, st, request("custom_1", u["email"], "Please update my phone number. Leave the account active."))
    return got == ("NOT_APPLICABLE", []), got


def case_old_email_alias():
    u = identity("user_901", "Eli Moss", "eli.moss@example.com", "+15550002")
    old = "eli.old@example.com"
    audit = [{"audit_id": "audit_900", "user_id": "user_901", "event_time": "2026-03-01T00:00:00Z",
              "field_name": "email", "old_value": old, "new_value": u["email"]}]
    # the leftover record only exposes the hash of the OLD address
    ds, st = world([u], audit, [obs("evidence_901", "search_9011", "SEARCH_INDEX_ENTRY", "search_service", "FOUND", email_hash(old))])
    status, steps = run(ds, st, request("custom_2", old))
    ok = status == "INCOMPLETE" and ("FINDING", "REPORT_REMAINING_RECORD", "search_9011", "evidence_901") in steps
    return ok, (status, steps)


def case_lookalike_is_not_linked():
    a = identity("user_902", "Mateo Rios", "mateo.rios@example.com", "+15550003")
    b = identity("user_903", "Mateo Rios Gil", "mateo.riosgil@example.com", "+15550004")
    o = [obs("evidence_902", "account_9021", "USER_PROFILE", "account_service", "NOT_FOUND", a["email"]),
         obs("evidence_902", "account_9031", "USER_PROFILE", "account_service", "FOUND", b["email"] + " Mateo Rios Gil")]
    ds, st = world([a, b], evidence_obs=o)
    status, steps = run(ds, st, request("custom_3", a["email"]))
    ok = status == "COMPLETE" and all(s[2] != "account_9031" for s in steps) and any(s[2] == "account_9021" for s in steps)
    return ok, (status, steps)


def case_replica_still_holds_record():
    u = identity("user_904", "Ola Berg", "ola.berg@example.com", "+15550005")
    o = [obs("evidence_903", "account_9041", "USER_PROFILE", "account_service", "NOT_FOUND", u["email"], "2026-09-08T10:00:00Z"),
         obs("evidence_904", "account_9041", "USER_PROFILE", "account_service", "FOUND", u["email"], "2026-09-07T10:00:00Z", store="replica")]
    ds, st = world([u], evidence_obs=o)
    status, steps = run(ds, st, request("custom_4", u["email"]))
    ok = status == "INCOMPLETE" and ("FINDING", "REPORT_REMAINING_RECORD", "account_9041", "evidence_904") in steps
    return ok, (status, steps)


def case_retained_audit_record_kept():
    u = identity("user_905", "Pia Lund", "pia.lund@example.com", "+15550006")
    o = [obs("evidence_905", "account_9051", "USER_PROFILE", "account_service", "NOT_FOUND", u["email"]),
         obs("evidence_905", "audit_record_9052", "SECURITY_AUDIT_LOG", "security_service", "FOUND", "user_905")]
    ds, st = world([u], evidence_obs=o)
    status, steps = run(ds, st, request("custom_5", u["email"]))
    ok = (status == "COMPLETE" and ("VERIFICATION", "VERIFY_RECORD_PRESENT", "audit_record_9052", "evidence_905") in steps
          and not any(s[1] == "DELETE_RECORD" for s in steps))
    return ok, (status, steps)


def case_active_flow_can_recreate_data():
    u = identity("user_906", "Raj Pal", "raj.pal@example.com", "+15550007")
    o = [obs("evidence_906", "account_9061", "USER_PROFILE", "account_service", "NOT_FOUND", u["email"]),
         obs("evidence_906", "data_flow_9062", "DATA_FLOW", "integration_service", "ACTIVE", u["email"])]
    ds, st = world([u], evidence_obs=o)
    status, steps = run(ds, st, request("custom_6", u["email"]))
    ops = [s[1] for s in steps]
    ok = status == "INCOMPLETE" and ops.index("REPORT_ACTIVE_DATA_FLOW") < ops.index("DISABLE_DATA_FLOW") < ops.index("VERIFY_DATA_FLOW_DISABLED")
    return ok, (status, steps)


def case_evidence_after_audit_is_ignored():
    u = identity("user_907", "Zoe Ng", "zoe.ng@example.com", "+15550008")
    o = [obs("evidence_907", "account_9071", "USER_PROFILE", "account_service", "NOT_FOUND", u["email"], "2026-09-09T10:00:00Z"),
         obs("evidence_908", "account_9071", "USER_PROFILE", "account_service", "FOUND", u["email"], "2026-09-20T10:00:00Z")]
    ds, st = world([u], evidence_obs=o)
    status, steps = run(ds, st, request("custom_7", u["email"]))
    return status == "COMPLETE", (status, steps)


CASES = [
    ("Not a deletion request -> NOT_APPLICABLE with no steps", case_not_applicable),
    ("Request sent from an old email address still finds the person's records", case_old_email_alias),
    ("Look-alike person (similar name and email) is not linked", case_lookalike_is_not_linked),
    ("Replica still holds a record the primary has deleted -> INCOMPLETE", case_replica_still_holds_record),
    ("Required audit record is verified present, never deleted", case_retained_audit_record_kept),
    ("Active data flow is reported, disabled, then verified (in that order)", case_active_flow_can_recreate_data),
    ("Evidence created after audit_at does not change the result", case_evidence_after_audit_is_ignored),
]


def run_custom_cases():
    results = []
    for title, fn in CASES:
        try:
            ok, detail = fn()
        except Exception as exc:                     # a crash is a failure, not a skipped test
            ok, detail = False, repr(exc)
        results.append((title, ok, detail))
    return results


if __name__ == "__main__":
    for title, ok, detail in run_custom_cases():
        print(("PASS" if ok else "FAIL"), "-", title)
        if not ok:
            print("     ", detail)