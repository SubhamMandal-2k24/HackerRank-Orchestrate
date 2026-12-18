"""Pure arithmetic helpers for questions that ask for their own calculation. No I/O, no model calls."""
from __future__ import annotations

import math
from datetime import date, timedelta

from .facts import check_limit

EPS = 1e-9


def rate_pct(numerator, denominator):
    if numerator is None or not denominator:
        return None
    return numerator / denominator * 100


def stress_secondary(numerator, denominator, operator, limit, extra_numerator=1, extra_denominator=0):
    """What happens to the secondary rate if the cohort gets extra failures (cohort size held fixed by default)."""
    before = rate_pct(numerator, denominator)
    after = rate_pct(numerator + extra_numerator, denominator + extra_denominator)
    return {
        "rate_before_pct": None if before is None else round(before, 2),
        "rate_after_pct": None if after is None else round(after, 2),
        "meets_before": check_limit(before, operator, limit),
        "meets_after": check_limit(after, operator, limit),
    }


def max_tolerable_count(denominator, operator, limit_pct):
    """Largest failure count the reviewed cohort can have and still meet an upper limit."""
    if not denominator:
        return None
    exact = float(limit_pct) * denominator / 100
    if operator == "<=":
        return max(0, math.floor(exact + EPS))
    if operator == "<":
        return max(0, math.ceil(exact - EPS) - 1)
    return None


def project_outcomes(block_usd, historical_spend, historical_outcomes, round_down=True):
    """Scale a historical result to a block: block / historical spend * historical outcomes."""
    if not historical_spend or historical_outcomes is None:
        return None
    value = block_usd / historical_spend * historical_outcomes
    return math.floor(value + EPS) if round_down else round(value, 2)


def test_estimate(arm_costs, one_time_fees=0.0, available=None):
    total = round(sum(arm_costs) + one_time_fees, 2)
    return {
        "estimated_cost_usd": total,
        "available_for_test_usd": available,
        "fits_budget": None if available is None else total <= available + EPS,
    }


def fits_deadline(start_iso, delivery_days, reporting_lag_days, deadline_iso):
    """Result is ready after delivery plus reporting. Day-counting convention is unverified."""
    ready = date.fromisoformat(start_iso) + timedelta(days=delivery_days + reporting_lag_days)
    return {"result_ready_on": ready.isoformat(), "fits_deadline": ready <= date.fromisoformat(deadline_iso)}