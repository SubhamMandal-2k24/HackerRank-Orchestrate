"""Compare allocations between two output files.  python code/tools/compare_outputs.py a.csv b.csv"""
import csv
import json
import sys


def load(path):
    with open(path, encoding="utf-8", newline="") as f:
        return {r["case_id"]: r for r in csv.DictReader(f)}


a, b = load(sys.argv[1]), load(sys.argv[2])
changed = [c for c in a if c in b and (a[c]["allocations_json"] != b[c]["allocations_json"]
                                       or a[c]["unallocated_budget_usd"] != b[c]["unallocated_budget_usd"])]
print(f"{len(changed)} of {len(a)} cases changed allocations")
for c in changed[:20]:
    sa = [(x["ad_variant_id"], x["scope"]["scope_id"], x["allocation_usd"]) for x in json.loads(a[c]["allocations_json"])]
    sb = [(x["ad_variant_id"], x["scope"]["scope_id"], x["allocation_usd"]) for x in json.loads(b[c]["allocations_json"])]
    print(f"  {c}: {sa} unalloc={a[c]['unallocated_budget_usd']}  ->  {sb} unalloc={b[c]['unallocated_budget_usd']}")