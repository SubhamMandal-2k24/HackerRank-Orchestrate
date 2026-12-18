"""Run the deletion audit for every request and write output.csv.

    python code/main.py              # all requests -> output.csv in the repo root
    python code/main.py --samples    # the 32 sample requests -> output_samples.csv, then evaluate
"""
from __future__ import annotations

import argparse
import csv
import json

from audit import audit_case, build_links
from data import DATASET, ROOT, load_dataset, read_csv
from evaluate import evaluate
from evidence import load_evidence


def run(requests_file: str, out_path):
    ds = load_dataset(requests_file=requests_file)
    store = load_evidence(ds)
    # the activity log mixes every request, so linking looks at the sample and the main requests together
    known = {c["case_id"]: c for c in read_csv(DATASET / "sample_deletion_requests.csv") + read_csv(DATASET / "deletion_requests.csv")}
    for item in store.unread:
        print(f"warning: could not read {item['file_id']} ({item['file_path']}): {item.get('error', 'unsupported type')}")
    links = build_links(ds, store, list(known.values()))
    rows = []
    for case in sorted(ds.requests, key=lambda r: int(r["case_id"].split("_")[-1])):
        status, steps = audit_case(ds, store, case, links)
        rows.append({"case_id": case["case_id"], "deletion_status": status,
                     "steps_json": json.dumps(steps, ensure_ascii=False)})
    with open(out_path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["case_id", "deletion_status", "steps_json"])
        w.writeheader(); w.writerows(rows)
    return rows


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--samples", action="store_true")
    args = ap.parse_args()
    if args.samples:
        out = ROOT / "output_samples.csv"
        run("sample_deletion_requests.csv", out)
        evaluate(out, DATASET / "sample_output.csv")
    else:
        out = ROOT / "output.csv"
        rows = run("deletion_requests.csv", out)
        print(f"wrote {len(rows)} rows to {out}")