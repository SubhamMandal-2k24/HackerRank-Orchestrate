import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from agent import calc  # noqa: E402

assert calc.max_tolerable_count(23, "<=", 6) == 1
assert calc.max_tolerable_count(25, "<=", 8) == 2
assert calc.max_tolerable_count(25, "<", 8) == 1
assert calc.max_tolerable_count(25, ">=", 8) is None

s = calc.stress_secondary(1, 16, "<=", 9)
assert s["meets_before"] is True and s["meets_after"] is False and s["rate_after_pct"] == 12.5

assert calc.project_outcomes(150, 1453.08, 108) == 11
assert calc.project_outcomes(71, 1453.08, 156) == 7

t = calc.test_estimate([47, 47], 0, 60)
assert t["estimated_cost_usd"] == 94 and t["fits_budget"] is False

d = calc.fits_deadline("2026-01-27", 2, 2, "2026-01-31")
assert d["result_ready_on"] == "2026-01-31" and d["fits_deadline"] is True

print("calc tests passed")