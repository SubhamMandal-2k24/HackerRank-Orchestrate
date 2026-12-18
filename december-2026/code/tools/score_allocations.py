"""Score the deterministic allocator against the worked sample plans.  Writes alloc_check.txt."""
import csv
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from agent import facts  # noqa: E402
from agent.allocate import allocate, public_allocations  # noqa: E402


def amounts(allocs):
    return {(a["ad_variant_id"], a["scope"]["scope_id"]): float(a["allocation_usd"]) for a in allocs}


def main():
    with open(facts.DATASET / "sample_output.csv", encoding="utf-8", newline="") as f:
        worked = {r["case_id"]: r for r in csv.DictReader(f)}

    exact, same_pairs, different, lines = 0, 0, 0, []
    for req in facts.load_requests("sample_marketing_requests.csv"):
        cid = req["case_id"]
        case = facts.build_case(dict(req))
        mine = allocate(case)
        mine_amt = amounts(public_allocations(mine))
        plan = worked[cid]
        theirs_amt = amounts(json.loads(plan["allocations_json"] or "[]"))
        theirs_unalloc = float(plan["unallocated_budget_usd"] or 0)

        if mine_amt == theirs_amt and abs(mine["unallocated_budget_usd"] - theirs_unalloc) < 0.01:
            exact += 1
            continue
        if set(mine_amt) == set(theirs_amt):
            same_pairs += 1
            kind = "SAME PAIRS, DIFFERENT AMOUNTS"
        else:
            different += 1
            kind = "DIFFERENT PAIRS"
        r = case["request"]
        lines.append(f"\n--- {cid} [{kind}] objective={r['objective']} budget={r['budget_usd']}")
        lines.append("Q: " + r["question"][:420])
        lines.append(f"mine:   {mine_amt}  unalloc={mine['unallocated_budget_usd']}")
        lines.append(f"worked: {theirs_amt}  unalloc={theirs_unalloc}")
        lines.append("excluded: " + str(dict(Counter(x for e in mine["excluded"] for x in e["reasons"]))))
        lines.append("top ranked: " + str(mine["ranked"][:4]))
        if mine["notes"]:
            lines.append("notes: " + "; ".join(mine["notes"]))

    total = len(facts.load_requests("sample_marketing_requests.csv"))
    summary = (f"samples: {total}  exact match: {exact}  same pairs but different amounts: {same_pairs}  "
               f"different pairs: {different}")
    with open("alloc_check.txt", "w", encoding="utf-8") as out:
        out.write(summary + "\n" + "\n".join(lines) + "\n")
    print(summary)
    print("Wrote alloc_check.txt")


if __name__ == "__main__":
    main()