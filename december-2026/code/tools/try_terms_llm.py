"""Run the term extractor on the 12 hand-checked cases and the 37 samples, then allocate with the extracted terms.
Needs GEMINI_API_KEY set in this terminal.  Writes terms_check.txt.
"""
import csv
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
os.environ.setdefault("RUN_ID", "terms_test")
from agent import facts, llm  # noqa: E402
from agent.allocate import allocate, public_allocations  # noqa: E402
from agent.terms import extract_terms  # noqa: E402
from try_terms import CHECKS  # noqa: E402


def amounts(allocs):
    return {(a["ad_variant_id"], a["scope"]["scope_id"]): float(a["allocation_usd"]) for a in allocs}


def short(terms):
    return {"unit_value": terms.get("unit_value"), "single_block": terms.get("single_block"),
            "rejected": terms.get("_rejected")}


def main():
    lines, bad = [], 0
    for cid, _, expected, unalloc in CHECKS:
        case = facts.build_case(facts.get_request(cid, "marketing_requests.csv"))
        terms, info = extract_terms(case)
        res = allocate(case, terms)
        got = amounts(public_allocations(res))
        ok = got == {k: float(v) for k, v in expected.items()} and abs(res["unallocated_budget_usd"] - unalloc) < 0.01
        bad += 0 if ok else 1
        lines.append(f"{'PASS' if ok else 'FAIL'} {cid}: {got} unalloc={res['unallocated_budget_usd']} terms={short(terms)}"
                     + ("" if ok else f"\n     expected {expected} unalloc={unalloc}; error={info.get('error')}"))
    lines.append(f"\nhand-checked: {len(CHECKS) - bad} of {len(CHECKS)} passed\n")

    with open(facts.DATASET / "sample_output.csv", encoding="utf-8", newline="") as f:
        worked = {r["case_id"]: r for r in csv.DictReader(f)}
    exact, diffs = 0, []
    for req in facts.load_requests("sample_marketing_requests.csv"):
        case = facts.build_case(dict(req))
        terms, info = extract_terms(case)
        res = allocate(case, terms)
        plan = worked[req["case_id"]]
        theirs = amounts(json.loads(plan["allocations_json"] or "[]"))
        if amounts(public_allocations(res)) == theirs and abs(res["unallocated_budget_usd"] - float(plan["unallocated_budget_usd"])) < 0.01:
            exact += 1
        else:
            diffs.append(f"  {req['case_id']}: mine={amounts(public_allocations(res))} worked={theirs} terms={short(terms)}")
    lines.append(f"samples exact match with extracted terms: {exact} of 37")
    lines += diffs
    lines.append("ledger: " + json.dumps(llm.ledger_summary("terms_test")))
    Path("terms_check.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()