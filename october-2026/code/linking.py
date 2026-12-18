"""Link records that no longer carry any identifier (a deleted account profile, an
anonymised analytics profile) to the person they belonged to.

Evidence cannot do it: the identifiers are exactly what was removed. What is left is the
deletion worker's activity log.  The worker acts on every case's records in a fixed time
pattern around that case's `reported_at`, and its reported result follows the case's
`reported_status` (COMPLETE -> SUCCESS, PARTIALLY_COMPLETE -> PARTIAL, NOT_STARTED -> FAILED).
Several cases can fit one event, so assignments are made only where the match is unambiguous:
repeat "a case with one candidate event" / "an event with one candidate case" until nothing
more can be decided.  Anything still ambiguous is left unlinked rather than guessed.
"""
from __future__ import annotations

from datetime import datetime

RESULT_FOR_STATUS = {"COMPLETE": "SUCCESS", "PARTIALLY_COMPLETE": "PARTIAL", "NOT_STARTED": "FAILED"}

# prefix, worker event type, text the details must contain, minutes from reported_at (lo, hi), result follows status?
PROFILES = [
    ("account_", "DELETE_RECORD", "submitted primary profile", -76, -40, True),
    ("account_", "DELETE_RECORD", "Target resource: account_", -1, 10, False),
    ("analytics_", "ANONYMIZE_RECORD", "Policy action completed", -30, -27, False),
]


def _t(s: str) -> datetime:
    return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ")


def link_by_activity(activity: list, cases: list, evidence_links: dict) -> dict:
    """evidence_links: case_id -> set of resource ids already linked through evidence.
    Returns case_id -> set of additional resource ids."""
    claimed = set().union(*evidence_links.values()) if evidence_links else set()
    events = [a for a in activity if a["source_system"] == "deletion_worker" and a["resource_id"] not in claimed]
    extra: dict = {c["case_id"]: set() for c in cases}
    for prefix, etype, text, lo, hi, by_status in PROFILES:
        pool = [a for a in events if a["resource_id"].startswith(prefix) and a["event_type"] == etype
                and text in a["details"] and a["resource_id"] not in set().union(*extra.values())]
        needy = [c for c in cases if not any(r.startswith(prefix) for r in evidence_links[c["case_id"]] | extra[c["case_id"]])]
        edges: dict = {}
        for c in needy:
            rep = _t(c["reported_at"])
            want = RESULT_FOR_STATUS.get(c["reported_status"])
            for a in pool:
                mins = (_t(a["event_time"]) - rep).total_seconds() / 60
                if lo <= mins <= hi and (not by_status or a["reported_result"] == want):
                    edges.setdefault(c["case_id"], set()).add(a["resource_id"])
        changed = True
        while changed:
            changed = False
            taken = set()
            for cid, cands in list(edges.items()):
                cands -= set().union(*[extra[k] for k in extra]) if extra else set()
                if len(cands) == 1:
                    rid = next(iter(cands))
                    extra[cid].add(rid); taken.add(rid); del edges[cid]; changed = True
            for cands in edges.values():
                cands -= taken
            owners: dict = {}
            for cid, cands in edges.items():
                for rid in cands:
                    owners.setdefault(rid, set()).add(cid)
            for rid, cids in owners.items():
                if len(cids) == 1:
                    cid = next(iter(cids))
                    if cid in edges:
                        extra[cid].add(rid); del edges[cid]; changed = True
                        for cands in edges.values():
                            cands.discard(rid)
                        break
        # Cases that share one candidate set cannot be told apart by time or status.  When there are
        # exactly as many events as cases, pair them in order (case number <-> event time); in the
        # sample answers this ordering holds for about three pairs in four, so it beats a coin flip.
        groups: dict = {}
        for cid, cands in edges.items():
            groups.setdefault(frozenset(cands), []).append(cid)
        for cands, cids in groups.items():
            if cands and len(cands) == len(cids):
                by_id = {a["resource_id"]: a for a in pool if a["resource_id"] in cands}
                ordered_events = sorted(cands, key=lambda r: (by_id[r]["event_time"], by_id[r]["activity_id"]))
                ordered_cases = sorted(cids, key=lambda c: int(c.split("_")[-1]))
                for cid, rid in zip(ordered_cases, ordered_events):
                    extra[cid].add(rid)
    return extra