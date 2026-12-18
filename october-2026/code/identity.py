"""Identity resolution: from the email in a request to every identifier the
person has ever used (current and historical emails, phones, email hashes).

Run `python code/identity.py` for a self-check over every request.
"""
from __future__ import annotations

from dataclasses import dataclass, field

from data import Dataset, email_hash, load_dataset, norm_email, norm_phone


@dataclass
class Identity:
    case_email: str
    user_id: str | None
    matched_via: str                      # 'current' | 'history' | 'hash' | 'none'
    current: dict | None = None
    emails: set = field(default_factory=set)      # lower-cased
    phones: set = field(default_factory=set)      # digits only
    hashes: set = field(default_factory=set)      # sha256 hex, lower-cased
    names: set = field(default_factory=set)
    history: list = field(default_factory=list)   # audit rows up to audit_at
    ignored_future_events: int = 0

    def knows_email(self, value: str) -> bool:
        return norm_email(value) in self.emails

    def knows_phone(self, value: str) -> bool:
        return bool(norm_phone(value)) and norm_phone(value) in self.phones

    def knows_hash(self, value: str) -> bool:
        return (value or "").strip().lower() in self.hashes


def _find_user(ds: Dataset, email: str) -> tuple[str | None, str]:
    e = norm_email(email)
    row = ds.identity_by_email.get(e)
    if row:
        return row["user_id"], "current"
    for audit_rows in ds.audit_by_user.values():
        for a in audit_rows:
            if a["field_name"] == "email" and e in (norm_email(a["old_value"]), norm_email(a["new_value"])):
                return a["user_id"], "history"
    row = ds.identity_by_hash.get(email_hash(e))
    if row:
        return row["user_id"], "hash"
    return None, "none"


def resolve_identity(ds: Dataset, email: str, audit_at: str) -> Identity:
    user_id, via = _find_user(ds, email)
    ident = Identity(case_email=norm_email(email), user_id=user_id, matched_via=via)
    ident.emails.add(norm_email(email))
    ident.hashes.add(email_hash(email))
    if user_id is None:
        return ident

    cur = ds.identity_by_user.get(user_id)
    ident.current = cur
    if cur:
        ident.emails.add(norm_email(cur["email"]))
        ident.phones.add(norm_phone(cur["phone"]))
        ident.hashes.add(cur["email_hash"].strip().lower())
        ident.names.add(cur["name"].strip())

    for a in ds.audit_by_user.get(user_id, []):
        if a["event_time"] > audit_at:
            ident.ignored_future_events += 1
            continue
        ident.history.append(a)
        for v in (a["old_value"], a["new_value"]):
            if a["field_name"] == "email":
                ident.emails.add(norm_email(v))
                ident.hashes.add(email_hash(v))
            elif a["field_name"] == "phone":
                ident.phones.add(norm_phone(v))
            elif a["field_name"] == "email_hash":
                ident.hashes.add(v.strip().lower())
    ident.phones.discard("")
    return ident


if __name__ == "__main__":
    ds = load_dataset()
    counts: dict = {}
    problems = 0
    for r in ds.requests:
        i = resolve_identity(ds, r["email"], r["audit_at"])
        counts[i.matched_via] = counts.get(i.matched_via, 0) + 1
        if i.user_id is None or (i.current and i.current["email_hash"] not in i.hashes):
            problems += 1
            print("PROBLEM", r["case_id"], r["email"])
    print("requests:", len(ds.requests))
    print("matched via:", counts)
    print("problems:", problems)
    sample = resolve_identity(ds, ds.requests[0]["email"], ds.requests[0]["audit_at"])
    print("example:", ds.requests[0]["case_id"], sample.user_id, len(sample.emails), "emails,",
          len(sample.phones), "phones,", len(sample.hashes), "hashes")