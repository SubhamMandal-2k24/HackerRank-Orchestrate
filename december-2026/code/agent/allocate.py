"""Deterministic allocation from the facts layer. No model calls.

`terms` carries values the model read from the question text or the limit reasons; this code applies them:
  unit_value: {ad_id: usd per qualifying unit, before the request's incentive}
  single_block: True   (book one complete block at its signed amount, no partial blocks)
  secondary_operator / secondary_limit_pct   (override when the request text redefines the limit)

Unverified assumptions (tested, not trusted):
  - an eligible scope with no stated cap is limited only by the budget left
  - ad_limits.remaining_capacity is ignored
  - the request's incentive_cost_usd is subtracted from every unit value
"""
from __future__ import annotations

from collections import defaultdict

from .calc import project_outcomes
from .facts import check_limit


def num(x):
    x = float(x)
    return int(x) if x.is_integer() else round(x, 2)


def unit_value(req, terms, ad_id):
    """Net dollar value of one qualifying outcome, or None when no value is known."""
    base = None
    if ad_id in (terms.get("unit_value") or {}):
        base = float(terms["unit_value"][ad_id])
    elif req.get("outcome_value_usd") not in (None, ""):
        base = float(req["outcome_value_usd"])
    if base is None:
        return None
    incentive = req.get("incentive_cost_usd")
    return base - (float(incentive) if incentive not in (None, "") else 0.0)


def passes_secondary(p, req, terms):
    op = terms.get("secondary_operator") or req["secondary_operator"]
    limit = terms.get("secondary_limit_pct", req["secondary_limit_pct"])
    if p["sec_num"] is None or not p["sec_den"]:
        return None
    return check_limit(p["sec_num"] / p["sec_den"] * 100, op, limit)


def exclusion_reasons(p, req, terms):
    reasons = []
    if p["ad_source"] != "campaign":
        reasons.append("not a client ad")
    if not p["scope_eligible"]:
        reasons.append("scope not eligible")
    if p["cap"] is not None and p["cap"] <= 0:
        reasons.append("no spend room")
    if p["outcome_status"] != "confirmed":
        reasons.append(f"outcome {p['outcome_status']}")
    if p["sec_status"] != "confirmed":
        reasons.append(f"secondary {p['sec_status']}")
    elif passes_secondary(p, req, terms) is not True:
        reasons.append("fails secondary limit")
    return reasons


def efficiency(req, p, terms):
    """Higher is better. Returns (score, extra), or (None, reason)."""
    spend, outcomes = p["spend"], p["outcomes"]
    if not outcomes or not spend:
        return None, "no outcomes or no spend"
    if req["objective"] == "net_value":
        value = unit_value(req, terms, p["ad_id"])
        if value is None:
            return None, "no unit value"
        net = outcomes * value - spend
        if net <= 0:
            return None, "net value not positive"
        return net / spend, {"net_usd": round(net, 2), "net_per_dollar": round(net / spend, 4)}
    return outcomes / spend, {"cost_per_outcome": p["cost_per_outcome"]}


def block_candidate(p, budget, req, terms):
    """One complete block at the signed amount (the pair's cap), projected from its own history.
    Score is projected outcomes, or net value of the block when the objective is net_value."""
    cap = p["cap"]
    if cap is None:
        return None, "no signed block amount"
    if cap > budget:
        return None, "block larger than budget"
    n = project_outcomes(cap, p["spend"], p["outcomes"])
    if n is None:
        return None, "cannot project"
    extra = {"block_usd": cap, "projected_outcomes": n}
    if req["objective"] == "net_value":
        value = unit_value(req, terms, p["ad_id"])
        if value is None:
            return None, "no unit value"
        net = round(n * value - cap, 2)
        if net <= 0:
            return None, "net value not positive"
        extra["net_usd"] = net
        return net, extra
    return n, extra


def allocate(case, terms=None):
    terms = terms or {}
    req = case["request"]
    budget = float(req["budget_usd"])
    single_block = bool(terms.get("single_block"))
    ranked, excluded = [], []

    for p in case["pairs"].values():
        reasons = exclusion_reasons(p, req, terms)
        if reasons:
            excluded.append({"ad_id": p["ad_id"], "scope_id": p["scope_id"], "reasons": reasons})
            continue
        score, extra = block_candidate(p, budget, req, terms) if single_block else efficiency(req, p, terms)
        if score is None:
            excluded.append({"ad_id": p["ad_id"], "scope_id": p["scope_id"], "reasons": [extra]})
        else:
            ranked.append((score, extra, p))

    if single_block:
        ranked.sort(key=lambda t: (-t[0], t[1]["block_usd"], t[2]["ad_id"], t[2]["scope_id"]))
        ranked = ranked[:1]
    else:
        ranked.sort(key=lambda t: (-t[0], -(t[2]["outcomes"] or 0), t[2]["ad_id"], t[2]["scope_id"]))

    remaining = budget
    used_by_scope = defaultdict(float)
    allocations, notes = [], []
    for score, extra, p in ranked:
        if remaining <= 0:
            break
        if single_block:
            amount = float(p["cap"])
        else:
            room = [remaining]
            if p["cap"] is not None:
                room.append(p["cap"])
            if p["scope_cap"] is not None:
                room.append(p["scope_cap"] - used_by_scope[p["scope_id"]])
            if p["cap"] is None and p["scope_cap"] is None:
                notes.append(f"{p['ad_id']}/{p['scope_id']}: no cap stated, limited by budget only")
            amount = round(min(room), 2)
        if amount <= 0:
            continue
        used_by_scope[p["scope_id"]] += amount
        remaining = round(remaining - amount, 2)
        allocations.append({"ad_variant_id": p["ad_id"], "scope": {"scope_id": p["scope_id"]},
                            "allocation_usd": num(amount), "_rank_score": round(score, 4),
                            **{"_" + k: v for k, v in extra.items()}})

    if single_block:
        notes.append("single complete block mode (from question text)")
    if any(p["ad_limit_row"] and p["ad_limit_row"]["remaining_capacity"] is not None for p in case["pairs"].values()):
        notes.append("some ad limits carry remaining_capacity, which is not applied yet")
    if (req.get("incentive_cost_usd") or "") != "":
        notes.append("incentive_cost_usd subtracted from unit value (unverified assumption)")
    if any(p["dashboard_rows_skipped"] for p in case["pairs"].values()):
        notes.append("dashboard/placeholder outcome rows were skipped")

    return {"allocations": allocations, "unallocated_budget_usd": num(remaining),
            "ranked": [(s, p["ad_id"], p["scope_id"]) for s, _, p in ranked],
            "excluded": excluded, "notes": notes}


def public_allocations(result):
    return [{k: v for k, v in a.items() if not k.startswith("_")} for a in result["allocations"]]