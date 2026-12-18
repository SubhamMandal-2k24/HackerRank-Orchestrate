"""Dataset loading and small normalisation helpers.

Only the Python standard library is used. Paths are resolved relative to this
file, so the code works from any checkout location.
"""
from __future__ import annotations

import csv
import hashlib
import re
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATASET = ROOT / "dataset"


def read_csv(path: Path) -> list[dict]:
    with open(path, newline="", encoding="utf-8-sig") as fh:
        return list(csv.DictReader(fh))


def norm_email(value: str) -> str:
    return (value or "").strip().lower()


def norm_phone(value: str) -> str:
    """Digits only, so '+971 50 482 7316' and '971504827316' compare equal."""
    return re.sub(r"\D", "", value or "")


def email_hash(email: str) -> str:
    """The dataset stores sha256 of the lower-cased email address."""
    return hashlib.sha256(norm_email(email).encode("utf-8")).hexdigest()


@dataclass
class Dataset:
    requests: list[dict]
    identities: list[dict]
    audit: list[dict]
    activity: list[dict]
    rules: list[dict]
    evidence: list[dict]
    dataset_dir: Path = DATASET

    # indexes, built in __post_init__
    identity_by_user: dict = field(default_factory=dict)
    identity_by_email: dict = field(default_factory=dict)
    identity_by_hash: dict = field(default_factory=dict)
    audit_by_user: dict = field(default_factory=lambda: defaultdict(list))
    activity_by_resource: dict = field(default_factory=lambda: defaultdict(list))
    evidence_by_id: dict = field(default_factory=dict)

    def __post_init__(self) -> None:
        for row in self.identities:
            self.identity_by_user[row["user_id"]] = row
            self.identity_by_email[norm_email(row["email"])] = row
            self.identity_by_hash[row["email_hash"].strip().lower()] = row
        for row in sorted(self.audit, key=lambda r: (r["event_time"], r["audit_id"])):
            self.audit_by_user[row["user_id"]].append(row)
        self.activity.sort(key=lambda r: (r["event_time"], r["activity_id"]))
        for row in self.activity:
            self.activity_by_resource[row["resource_id"]].append(row)
        for row in self.evidence:
            self.evidence_by_id[row["file_id"]] = row


def load_dataset(dataset_dir: Path = DATASET, requests_file: str = "deletion_requests.csv") -> Dataset:
    d = Path(dataset_dir)
    return Dataset(
        requests=read_csv(d / requests_file),
        identities=read_csv(d / "user_identities.csv"),
        audit=read_csv(d / "user_audit_log.csv"),
        activity=read_csv(d / "system_activity.csv"),
        rules=read_csv(d / "deletion_rules.csv"),
        evidence=read_csv(d / "evidence_files.csv"),
        dataset_dir=d,
    )