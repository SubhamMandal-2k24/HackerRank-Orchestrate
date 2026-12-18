"""Proposed A/B tests for requests that ask for one.

The model only describes the design (arm names, the single thing that changes, what stays fixed) and quotes the
test prices stated in the request. Code verifies each quote and number against the request text, then computes
the cost (two arms plus any one-time fee) and compares it with the balance left after the rollout allocations.
The decision rule is written by code from the request's primary and secondary metrics.
"""
from __future__ import annotations

from . import compare, llm
from .allocate import num
from .terms import norm, numbers_in

SYSTEM = ("You design a single A/B test for a marketing budget review. Use only what the request states. "
          "Never calculate and never write a number that is not in the request. Return JSON only.")

PROPOSE_WORDS = ("propose", "recommend a test", "recommend an a/b", "design a test", "design a comparison",
                 "a/b test", "follow-up test", "next test", "per arm", "single creative edit", "test a single",
                 "test that", "isolate", "what a/b")

PRIMARY_PHRASE = {"cost_per_outcome": "cost per qualifying outcome",
                  "net_value": "net value per dollar spent",
                  "max_confirmed_outcomes": "confirmed outcomes per dollar spent"}


def wants_proposal(req):
    q = req["question"].lower()
    return any(w in q for w in PROPOSE_WORDS)


def verified_amount(item, question):
    if not isinstance(item, dict):
        return None
    try:
        value, quote = float(item["value"]), str(item["quote"])
    except Exception:
        return None
    if quote and norm(quote) in norm(question) and any(abs(n - value) < 1e-9 for n in numbers_in(quote)):
        return value, quote
    return None


def build_prompt(case, copy_lines):
    req = case["request"]
    return f"""Request question:
\"\"\"{req['question']}\"\"\"
Objective: {req['objective']}. Secondary metric: {req['secondary_metric']} {req['secondary_operator']} {req['secondary_limit_pct']} percent.
Ad copy of the client ads in this case (context only):
{copy_lines}

Design one proposed A/B test the client could run later. Return JSON:
{{"arms": ["short name of arm A", "short name of arm B"],
  "varied": ["the single thing that changes, one short sentence"],
  "held_fixed": ["up to 4 short items"],
  "per_arm_usd": {{"value": number or null, "quote": "exact words from the request stating the minimum media per arm"}},
  "setup_fee_usd": {{"value": number or null, "quote": "exact words from the request stating a one-time setup fee"}}}}
Rules: change only the one thing the request names. Each string under 150 characters. Do not write numbers that are not in the request. If the request states no per-arm media or no setup fee, use value null and quote "". Do not calculate anything."""


def build_proposal(case, result, has_completed, use_model=True):
    """Returns (proposal or None, info)."""
    req = case["request"]
    info = {}
    if not use_model or not wants_proposal(req):
        return None, info

    funded = [a["ad_variant_id"] for a in result["allocations"]]
    ads = funded + [a for a, row in case["ads"].items() if row.get("ad_source") == "campaign" and a not in funded]
    copy_lines = "\n".join(f"- {a}: {(case['ads'][a].get('ad_copy') or '')[:200]}" for a in ads[:3] if a in case["ads"]) or "(none)"
    try:
        raw = llm.ask_json(build_prompt(case, copy_lines), tier="fast", system=SYSTEM,
                           purpose="proposal", case_id=req["case_id"])
    except llm.LLMError as e:
        info["model_error"] = str(e)[:200]
        raw = {}
    if not isinstance(raw, dict):
        raw = {}

    allowed = {float(i) for i in range(0, 11)}
    compare.collect_numbers(req["question"], allowed)
    compare.collect_numbers(req.get("budget_usd"), allowed)
    compare.collect_numbers(req.get("secondary_limit_pct"), allowed)

    arms = compare.clean_items(raw.get("arms"), allowed, 2)
    if not arms or len(arms) != 2:
        info["fallback_arms"] = True
        arms = ["current version", "version with the single edit named in the request"]
    varied = compare.clean_items(raw.get("varied"), allowed, 1)
    if not varied:
        info["fallback_varied"] = True
        varied = ["the single creative edit named in the request"]
    held = compare.clean_items(raw.get("held_fixed"), allowed, 4)
    if not held:
        info["fallback_held"] = True
        held = ["audience", "placement", "offer", "destination", "CTA"]

    metric = req["secondary_metric"].replace("_", " ")
    rule = (f"Switch to the variant if it improves {PRIMARY_PHRASE.get(req['objective'], 'the primary metric')} and "
            f"{metric} stays {req['secondary_operator']} {float(req['secondary_limit_pct']):g}% in both arms "
            "after reporting settles.")
    prop = {"status": "proposed", "comparison_id": None, "arms": arms, "varied": varied,
            "held_fixed": held, "decision_rule": rule}

    per = verified_amount(raw.get("per_arm_usd"), req["question"])
    fee = verified_amount(raw.get("setup_fee_usd"), req["question"])
    if per:
        fee_v = fee[0] if fee else 0.0
        est = round(2 * per[0] + fee_v, 2)
        avail = result["unallocated_budget_usd"]
        prop["estimated_cost_usd"] = num(est)
        prop["available_for_test_usd"] = num(avail)
        prop["fits_budget"] = est <= float(avail) + 1e-9
        basis = f"Two arms at ${per[0]:g} of media each"
        if fee:
            basis += f" plus a one-time ${fee[0]:g} setup fee"
        prop["cost_basis"] = basis + f", as stated in the request: \"{per[1][:140]}\""
    else:
        info["no_test_price"] = True
    return prop, info