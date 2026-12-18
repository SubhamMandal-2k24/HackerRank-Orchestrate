"""Did the person actually ask for deletion?

Requests arrive in many languages and wordings.  Most are plain deletion or deletion-audit
requests; a few ask for something else (update a phone number, export data, stop marketing mail)
and say explicitly that the account must stay.  Those get NOT_APPLICABLE.

The default is "deletion requested": a wrong NOT_APPLICABLE throws away a whole audit, so the
text must carry an explicit statement that the account stays (or that this is not a deletion
request) before we decide otherwise.  `classify_intent` returns the decision and the cue that
triggered it, so the choice can be explained.
"""
from __future__ import annotations

import re

KEEP_ACCOUNT_CUES = [
    r"\b(do not|don't|dont|never)\s+(close|delete|remove|erase|deactivate)\b",
    r"\bnot\s+(asking|requesting)\s+(for\s+)?(a\s+)?(deletion|erasure|removal)\b",
    r"\bnot\s+a\s+request\s+to\s+(delete|erase|remove|close)\b",
    r"\b(keep|leave)\s+(the|my|this)\s+(account|profile)\b",
    r"\bkeep\s+the\s+account\s+as\s+it\s+is\b",
    r"\b(leave|keep)\s+(my\s+)?(profile|purchase history|order history)\b.*\bin place\b",
    r"\bwithout\s+(removing|deleting|closing)\b",
    r"\bI\s+(still|continue to)\s+(use|need|want)\b",
    r"\bI\s+want\s+to\s+continue\s+using\b",
    r"\bmarketing\s+lists?\s+only\b",
]
_KEEP = re.compile("|".join(KEEP_ACCOUNT_CUES), re.IGNORECASE)


def classify_intent(text: str) -> tuple[bool, str]:
    """Returns (deletion_requested, reason)."""
    m = _KEEP.search(text or "")
    if m:
        return False, f"account explicitly stays: '{m.group(0)}'"
    return True, "no statement that the account stays"


def requests_deletion(text: str) -> bool:
    return classify_intent(text)[0]


if __name__ == "__main__":
    import csv
    from data import DATASET, read_csv
    rows = read_csv(DATASET / "sample_deletion_requests.csv") + read_csv(DATASET / "deletion_requests.csv")
    no = [r for r in rows if not requests_deletion(r["request_text"])]
    print("non-deletion requests:", len(no), "of", len(rows))
    for r in no:
        print(r["case_id"], "|", classify_intent(r["request_text"])[1], "|", r["request_text"][:70])