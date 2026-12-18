"""Print the comparisons in an output file and how the wording check went.
  python code/tools/show_comparisons.py output.csv case_41 case_52
"""
import csv
import json
import sys
from pathlib import Path

path, ids = sys.argv[1], sys.argv[2:]
with open(path, encoding="utf-8", newline="") as f:
    rows = {r["case_id"]: r for r in csv.DictReader(f)}
for cid in ids:
    print("=====", cid)
    for c in json.loads(rows[cid]["comparisons_json"]):
        print(json.dumps(c, indent=1, ensure_ascii=False))
    trace = Path("code/evaluation/traces") / f"{cid}.json"
    if trace.exists():
        print("wording check:", json.loads(trace.read_text(encoding="utf-8")).get("comparisons_info"))