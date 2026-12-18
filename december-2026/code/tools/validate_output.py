"""Validate a generated output file against the contract and the data.
  python code/tools/validate_output.py output.csv marketing_requests.csv
"""
import csv
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from agent import facts  # noqa: E402

COLUMNS = ["case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json",
           "creative_recommendations_json", "comparisons_json", "evidence_refs_json", "rationale"]
JSON_COLS = [c for c in COLUMNS if c.endswith("_json")]


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else "output.csv"
    req_file = sys.argv[2] if len(sys.argv) > 2 else "marketing_requests.csv"
    raw = Path(out_path).read_bytes()
    problems = Counter()
    examples = {}

    def bad(kind, detail):
        problems[kind] += 1
        examples.setdefault(kind, detail)

    if b"\r\n" in raw:
        bad("crlf_line_endings", "file contains CRLF")
    with open(out_path, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != COLUMNS:
            bad("header", str(reader.fieldnames))
        rows = list(reader)
    requests = {r["case_id"]: dict(r) for r in facts.load_requests(req_file)}
    ids = [r["case_id"] for r in rows]
    if len(rows) != len(requests) or set(ids) != set(requests) or len(set(ids)) != len(ids):
        bad("case_coverage", f"{len(rows)} rows, {len(set(ids))} unique, {len(requests)} requests")

    for row in rows:
        cid = row["case_id"]
        req = requests.get(cid)
        parsed = {}
        for c in JSON_COLS:
            try:
                v = json.loads(row[c])
                if not isinstance(v, list) or any(not isinstance(x, dict) for x in v):
                    bad("json_not_array_of_objects", f"{cid} {c}")
                parsed[c] = v
            except Exception:
                bad("json_parse", f"{cid} {c}")
        if not req or "allocations_json" not in parsed:
            continue
        case = facts.build_case(req)
        total, by_scope = 0.0, Counter()
        for a in parsed["allocations_json"]:
            key = (a.get("ad_variant_id"), (a.get("scope") or {}).get("scope_id"))
            amt = float(a.get("allocation_usd") or 0)
            total += amt
            by_scope[key[1]] += amt
            p = case["pairs"].get(key)
            if p is None:
                bad("allocation_pair_not_in_case", f"{cid} {key}")
                continue
            if not p["scope_eligible"]:
                bad("allocation_in_ineligible_scope", f"{cid} {key}")
            if p["ad_source"] != "campaign":
                bad("allocation_to_peer_ad", f"{cid} {key}")
            if p["cap"] is not None and amt > p["cap"] + 1e-6:
                bad("allocation_over_cap", f"{cid} {key} {amt}>{p['cap']}")
            if amt < 0:
                bad("negative_allocation", f"{cid} {key}")
        for sid, amt in by_scope.items():
            cap = case["scopes"].get(sid, {}).get("max_spend_usd")
            if cap is not None and amt > cap + 1e-6:
                bad("scope_over_cap", f"{cid} {sid} {amt}>{cap}")
        budget = float(req["budget_usd"])
        if abs(total + float(row["unallocated_budget_usd"]) - budget) > 0.01:
            bad("budget_identity", f"{cid} alloc {total} + unalloc {row['unallocated_budget_usd']} != {budget}")
        if total > budget + 1e-6:
            bad("over_budget", cid)

    print(f"rows: {len(rows)}; problems: {sum(problems.values())}")
    for kind, n in problems.most_common():
        print(f"  {n:4d} {kind}   e.g. {examples[kind]}")


if __name__ == "__main__":
    main()