"""Check the allocator on the eight hand-read cases, with the terms a model would extract from the question.

Expected values were worked out by hand from view_cases.txt, before running this.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from agent import facts  # noqa: E402
from agent.allocate import allocate, public_allocations  # noqa: E402

CHECKS = [
    ("case_36", {"unit_value": {"ad_09": 22, "ad_11": 25}}, {("ad_09", "scope_1379"): 125}, 0),
    ("case_38", None, {("ad_67", "scope_329"): 145}, 0),
    ("case_50", None, {("ad_01", "scope_287"): 47, ("ad_05", "scope_288"): 68}, 51),
    ("case_54", {"single_block": True}, {("ad_41", "scope_336"): 150}, 10),
    ("case_58", None, {("ad_131", "scope_241"): 120}, 0),
    ("case_59", {"single_block": True, "unit_value": {"ad_101": 9.20, "ad_102": 6.30}},
     {("ad_101", "scope_340"): 135}, 0),
    ("case_62", None, {("ad_136", "scope_675"): 62}, 63),
    ("case_68", None, {("ad_92", "scope_1092"): 125}, 0),
    ("case_76", None, {("ad_23", "scope_353"): 135}, 0),
    ("case_83", None, {("ad_76", "scope_356"): 77}, 78),
    ("case_164", None, {("ad_01", "scope_400"): 120}, 0),
    ("case_323", None, {("ad_05", "scope_490"): 120}, 0),
]


def run(cid, terms):
    case = facts.build_case(facts.get_request(cid, "marketing_requests.csv"))
    res = allocate(case, terms)
    got = {(a["ad_variant_id"], a["scope"]["scope_id"]): float(a["allocation_usd"]) for a in public_allocations(res)}
    return got, res["unallocated_budget_usd"]


def main():
    bad = 0
    for cid, terms, expected, unalloc in CHECKS:
        got, got_un = run(cid, terms)
        ok = got == {k: float(v) for k, v in expected.items()} and abs(got_un - unalloc) < 0.01
        bad += 0 if ok else 1
        print(f"{'PASS' if ok else 'FAIL'} {cid}: got {got} unalloc={got_un}" + ("" if ok else f"  expected {expected} unalloc={unalloc}"))
    got, got_un = run("case_54", None)
    print(f"\ncase_54 WITHOUT block terms (shows the partial-block problem): {got} unalloc={got_un}")
    print(f"\n{len(CHECKS) - bad} of {len(CHECKS)} passed")


if __name__ == "__main__":
    main()