"""Check the facts layer against the worked sample plans, or print compact views of single cases.

  python code/tools/check_facts.py                 -> facts_check.txt (mismatches only)
  python code/tools/check_facts.py --view case_03  -> view_cases.txt (compact per-case view)
"""
import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from agent import facts  # noqa: E402


def fmt(v):
    if v is None:
        return "-"
    if isinstance(v, float):
        return f"{v:.2f}".rstrip("0").rstrip(".")
    return str(v)


def clip(text, n):
    text = str(text or "")
    return text if len(text) <= n else text[:n] + "..."


def worked_plans():
    path = facts.DATASET / "sample_output.csv"
    with open(path, encoding="utf-8", newline="") as f:
        return {r["case_id"]: r for r in csv.DictReader(f)}


def view(case_id, out, worked):
    f = facts.build_case(facts.get_request(case_id))
    r = f["request"]
    w = out.write
    w(f"\n################ {case_id} ################\n")
    w(f"campaign={r['campaign_id']} as_of={r['as_of']} deadline={r['decision_deadline']} "
      f"budget={r['budget_usd']} objective={r['objective']}\n")
    w(f"success_event={r['success_event']} outcome_value={r['outcome_value_usd']} "
      f"incentive={r['incentive_cost_usd']}\n")
    w(f"secondary={r['secondary_metric']} {r['secondary_operator']} {r['secondary_limit_pct']}\n")
    w("QUESTION: " + r["question"] + "\n")
    if f["brief"]:
        for line in f["brief"]["text"].splitlines():
            if any(k in line for k in ("Primary metric", "Qualifying outcome", "Total budget", "Testing allowance")):
                w("BRIEF: " + clip(line.strip(), 420) + "\n")
    w("SCOPES:\n")
    for s in f["scopes"].values():
        w(f"  {s['scope_id']} elig={s['eligible']} cap={fmt(s['max_spend_usd'])} {s['country']}/{s['region']} | "
          f"{clip(s['audience'], 45)} | {s['channel']} {s['os']} {s['language']} {s['age_band']}\n")
    w("PAIRS (ad, scope):\n")
    for key in sorted(f["pairs"], key=lambda k: (k[1], k[0])):
        p = f["pairs"][key]
        hid = ""
        if p["hidden_outcome_rows"] or p["hidden_secondary_rows"] or p["hidden_limit_rows"]:
            hid = (f" [hidden: out={p['hidden_outcome_rows']} sec={p['hidden_secondary_rows']} "
                   f"lim={p['hidden_limit_rows']}]")
        defs = {o["definition"] for o in p["outcome_detail"] if o["definition"]}
        dnote = f" def={clip('; '.join(defs), 80)}" if defs else ""
        w(f"  {p['scope_id']} {p['ad_id']}{'(PEER)' if p['ad_source'] == 'peer' else ''} "
          f"nd={len(p['delivery_ids'])} spend={fmt(p['spend'])} out={fmt(p['outcomes'])}({p['outcome_status']}) "
          f"cpo={fmt(p['cost_per_outcome'])} | sec={fmt(p['sec_num'])}/{fmt(p['sec_den'])} w{fmt(p['sec_window'])} "
          f"{fmt(p['sec_rate_pct'])}% ({p['sec_status']}) meets={p['meets_limit']} | "
          f"adcap={fmt(p['ad_cap'])} cap={fmt(p['cap'])}{hid}{dnote}\n")
    if f["ab"]:
        w("AB TESTS:\n")
        for a in f["ab"]:
            w(f"  {a['comparison_id']} {a['arm_id']} {a['delivery_id']} reported={a['reported_on']} "
              f"changed={clip(a['changed_element'], 260)}\n")
    if f["video"]:
        w("VIDEO SEGMENTS:\n")
        for v in f["video"][:14]:
            w(f"  {v['delivery_id']} {v['segment_start_ms']}-{v['segment_end_ms']}ms "
              f"plays {v['playbacks_at_start']}->{v['playbacks_at_end']} cta={v['cta_clicks']} "
              f"rep={v['reported_on']}\n")
    plan = worked.get(case_id)
    if plan:
        w("WORKED PLAN:\n")
        w("  allocations=" + plan["allocations_json"] + "\n")
        w(f"  unallocated={plan['unallocated_budget_usd']}\n")
        w("  rationale=" + clip(plan["rationale"], 500) + "\n")
        for col in ("creative_recommendations_json", "comparisons_json"):
            items = json.loads(plan[col] or "[]")
            w(f"  {col}: {len(items)} item(s) " +
              "; ".join(f"{i.get('status', i.get('element', ''))}" for i in items) + "\n")


def same(a, b, tol=0.011):
    if a is None or b is None:
        return a is None and b is None
    return abs(float(a) - float(b)) <= tol


def compare(f, plan):
    issues = []
    pairs = f["pairs"]
    for e in json.loads(plan["decision_metrics_json"] or "[]"):
        key = (e.get("ad_variant_id"), (e.get("scope") or {}).get("scope_id"))
        p = pairs.get(key)
        if p is None:
            issues.append(("missing_pair", str(key)))
            continue
        pr, se = e.get("primary") or {}, e.get("secondary") or {}
        if pr.get("name") == "cost_per_outcome":
            if not same(pr.get("value"), p["cost_per_outcome"]):
                issues.append(("primary_value", f"{key} worked={pr.get('value')} mine={p['cost_per_outcome']}"))
        else:
            issues.append(("primary_other_name", f"{key} {pr.get('name')} worked={pr.get('value')}"))
        if pr.get("status") != p["outcome_status"]:
            issues.append(("primary_status", f"{key} worked={pr.get('status')} mine={p['outcome_status']}"))
        if not same(se.get("value"), p["sec_rate_pct"]):
            issues.append(("sec_value", f"{key} worked={se.get('value')} mine={p['sec_rate_pct']}"))
        if se.get("status") != p["sec_status"]:
            issues.append(("sec_status", f"{key} worked={se.get('status')} mine={p['sec_status']}"))
        if se.get("meets_limit") != p["meets_limit"]:
            issues.append(("meets_limit", f"{key} worked={se.get('meets_limit')} mine={p['meets_limit']}"))
        if "spend_usd" in e and not same(e["spend_usd"], p["spend"]):
            issues.append(("spend", f"{key} worked={e['spend_usd']} mine={p['spend']}"))
        if "qualifying_outcomes" in e and not same(e["qualifying_outcomes"], p["outcomes"], 0.001):
            issues.append(("outcomes", f"{key} worked={e['qualifying_outcomes']} mine={p['outcomes']}"))

    total, by_scope = 0.0, Counter()
    for a in json.loads(plan["allocations_json"] or "[]"):
        key = (a.get("ad_variant_id"), (a.get("scope") or {}).get("scope_id"))
        amt = float(a.get("allocation_usd") or 0)
        total += amt
        by_scope[key[1]] += amt
        p = pairs.get(key)
        if p is None:
            issues.append(("alloc_missing_pair", str(key)))
            continue
        if not p["scope_eligible"]:
            issues.append(("alloc_not_eligible", str(key)))
        if p["meets_limit"] is not True:
            issues.append(("alloc_secondary_not_pass", f"{key} meets={p['meets_limit']} status={p['sec_status']}"))
        if p["cap"] is not None and amt > p["cap"] + 1e-9:
            issues.append(("alloc_over_pair_cap", f"{key} alloc={amt} cap={p['cap']}"))
    for sid, amt in by_scope.items():
        cap = f["scopes"][sid]["max_spend_usd"] if sid in f["scopes"] else None
        if cap is not None and amt > cap + 1e-9:
            issues.append(("alloc_over_scope_cap", f"{sid} alloc={amt} scope_cap={cap}"))
    budget = float(f["request"]["budget_usd"])
    unalloc = float(plan["unallocated_budget_usd"] or 0)
    if abs(total + unalloc - budget) > 0.01:
        issues.append(("budget_identity", f"alloc={total} + unalloc={unalloc} != budget={budget}"))
    return issues


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--view", nargs="*")
    args = ap.parse_args()
    worked = worked_plans()

    if args.view:
        with open("view_cases.txt", "w", encoding="utf-8") as out:
            for cid in args.view:
                view(cid, out, worked)
        print("Wrote view_cases.txt")
        return

    kinds, bad_cases, lines = Counter(), 0, []
    samples = facts.load_requests("sample_marketing_requests.csv")
    for req in samples:
        cid = req["case_id"]
        if cid not in worked:
            lines.append(f"{cid}: no worked plan")
            continue
        issues = compare(facts.build_case(req), worked[cid])
        if issues:
            bad_cases += 1
            lines.append(f"{cid}: {len(issues)} issue(s)")
            for kind, text in issues[:5]:
                lines.append(f"   {kind}: {text}")
        for kind, _ in issues:
            kinds[kind] += 1
    summary = [f"cases checked: {len(samples)}; cases with issues: {bad_cases}",
               f"issue kinds: {dict(kinds)}", ""]
    with open("facts_check.txt", "w", encoding="utf-8") as out:
        out.write("\n".join(summary + lines) + "\n")
    print("\n".join(summary))
    print("Wrote facts_check.txt")


if __name__ == "__main__":
    main()