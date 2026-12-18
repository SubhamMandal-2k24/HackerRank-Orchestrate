"""Entry point.  python code/run.py --requests marketing_requests.csv --out output.csv [--no-model]

Facts and allocation are deterministic. The model extracts terms stated in the request text (each verified in code
against the source text), writes the wording of completed comparisons (numbers written by code) and describes
proposed tests (cost arithmetic by code). Each model step is shielded: if it fails, the deterministic plan is kept
and the failure is recorded in the case trace. Writes one row per request plus one trace file per case under
evaluation/traces/.
"""
import argparse
import csv
import json
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from agent import allocate as alloc, compare, config, facts, llm, proposals  # noqa: E402
from agent.terms import extract_terms  # noqa: E402

COLUMNS = ["case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json",
           "creative_recommendations_json", "comparisons_json", "evidence_refs_json", "rationale"]


def dumps(x):
    return json.dumps(x, ensure_ascii=False, separators=(",", ":"))


def r2(x):
    return None if x is None else round(float(x), 2)


def empty_terms():
    return {"unit_value": {}, "single_block": False, "_evidence": [], "_rejected": []}


def safe(name, errors, default, fn):
    try:
        return fn()
    except Exception as e:  # a failed model step must not wipe out the deterministic plan
        errors[name] = f"{type(e).__name__}: {str(e)[:120]}"
        return default


def primary_metric(req, p, terms):
    obj, status = req["objective"], p["outcome_status"]
    if obj == "net_value":
        v = alloc.unit_value(req, terms, p["ad_id"])
        val = None if v is None or p["outcomes"] is None else r2(p["outcomes"] * v - p["spend"])
        return {"name": obj, "value": val, "unit": "USD", "status": status if val is not None else "unavailable"}
    if obj == "max_confirmed_outcomes":
        return {"name": obj, "value": p["outcomes"], "unit": "count", "status": status}
    return {"name": obj, "value": r2(p["cost_per_outcome"]), "unit": "USD", "status": status}


def build_row(req, use_model):
    case = facts.build_case(req)
    soft = {}
    terms, tinfo = safe("terms", soft, (empty_terms(), {}), lambda: extract_terms(case, use_model))
    result = alloc.allocate(case, terms)
    allocations = alloc.public_allocations(result)
    comps, comp_refs, cinfo = safe("comparisons", soft, ([], [], {}), lambda: compare.build_comparisons(case, use_model))
    proposal, pinfo = safe("proposal", soft, (None, {}), lambda: proposals.build_proposal(case, result, bool(comps), use_model))
    if proposal:
        comps = comps + [proposal]
    refs, seen, metrics = [], set(), []

    def ref(source_id, detail):
        if source_id and source_id not in seen:
            seen.add(source_id)
            refs.append({"source_id": source_id, "detail": detail})

    ref(req["case_id"], f"Request: {req['objective']}, ${req['budget_usd']} budget, evidence cutoff {req['as_of']}, "
                        f"{req['secondary_metric']} {req['secondary_operator']} {req['secondary_limit_pct']}")
    for e in terms.get("_evidence", []):
        ref(e["source_id"], e["detail"])
    for key in sorted(case["pairs"], key=lambda k: (k[1], k[0])):
        p = case["pairs"][key]
        if p["ad_source"] != "campaign" or not p["scope_eligible"]:
            continue
        metrics.append({
            "ad_variant_id": p["ad_id"], "scope": {"scope_id": p["scope_id"]},
            "spend_usd": r2(p["spend"]), "qualifying_outcomes": p["outcomes"],
            "primary": primary_metric(req, p, terms),
            "secondary": {"name": req["secondary_metric"], "value": r2(p["sec_rate_pct"]), "unit": "percent",
                          "status": p["sec_status"], "operator": req["secondary_operator"],
                          "limit": alloc.num(float(req["secondary_limit_pct"])), "meets_limit": p["meets_limit"]}})
        for o in p["outcome_detail"]:
            ref(o["report_id"], f"{p['ad_id']} in {p['scope_id']}: qualifying outcome report dated {o['reported_on']}")
        for s in p["sec_detail"]:
            ref(s["report_id"], f"{p['ad_id']} in {p['scope_id']}: {req['secondary_metric']} report dated {s['reported_on']}")
        if p["ad_limit_row"]:
            ref(p["ad_limit_row"]["limit_id"], f"Spend cap {p['ad_cap']} for {p['ad_id']} in {p['scope_id']}")
    for a in allocations:
        sid = a["scope"]["scope_id"]
        ref(sid, f"Eligible placement, scope cap {case['scopes'][sid]['max_spend_usd']}")
    for r in comp_refs:
        ref(r["source_id"], r["detail"])

    unalloc = result["unallocated_budget_usd"]
    extra = ""
    if terms.get("single_block"):
        extra += " The request allows one complete block at its signed amount, so no partial block was booked."
    if terms.get("unit_value"):
        extra += " Value per qualifying unit was taken from the terms stated in the request or its limit notes."
    if any(c.get("status") == "analyzed" for c in comps):
        extra += " The completed comparison is reported in the comparison field."
    if proposal:
        extra += " A proposed follow-up test is described in the comparison field."
        if proposal.get("fits_budget") is False:
            extra += " It does not fit in the balance left after the rollout."
        elif proposal.get("fits_budget") is True:
            extra += " It fits in the balance left after the rollout."
    if allocations:
        funded = "; ".join(f"{a['ad_variant_id']} in {a['scope']['scope_id']} (${a['allocation_usd']})" for a in allocations)
        rationale = (f"Funded {funded}. Only ads with a confirmed outcome count and a confirmed secondary result inside "
                     f"the limit were funded, best {req['objective'].replace('_', ' ')} first, within each placement's spend cap."
                     f"{extra} ${unalloc} stays unallocated because no further supported placement has room.")
    else:
        rationale = ("Nothing is funded. No eligible placement has both a confirmed outcome count and a confirmed "
                     f"secondary result inside the limit, so the full ${unalloc} stays unallocated.{extra}")
    row = {"case_id": req["case_id"], "allocations_json": dumps(allocations), "unallocated_budget_usd": unalloc,
           "decision_metrics_json": dumps(metrics), "creative_recommendations_json": "[]",
           "comparisons_json": dumps(comps), "evidence_refs_json": dumps(refs), "rationale": rationale}
    trace = {"case_id": req["case_id"], "terms": {k: v for k, v in terms.items()}, "terms_info": tinfo,
             "allocation": result, "comparisons_info": cinfo, "proposal_info": pinfo, "soft_errors": soft}
    return row, trace


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--requests", default="marketing_requests.csv")
    ap.add_argument("--out", default="output.csv")
    ap.add_argument("--no-model", action="store_true")
    ap.add_argument("--run-id", default="dev")
    args = ap.parse_args()
    os.environ["RUN_ID"] = args.run_id
    use_model = not args.no_model

    requests = [dict(r) for r in facts.load_requests(args.requests)]
    config.TRACE_DIR.mkdir(parents=True, exist_ok=True)
    rows, errors, soft_cases, start = [], [], [], time.time()
    for i, req in enumerate(requests, 1):
        try:
            row, trace = build_row(req, use_model)
            if trace["soft_errors"]:
                soft_cases.append((req["case_id"], trace["soft_errors"]))
        except Exception as e:  # keep going; a failed case gets a safe empty plan and is reported
            errors.append((req["case_id"], f"{type(e).__name__}: {str(e)[:120]}"))
            row = {"case_id": req["case_id"], "allocations_json": "[]", "unallocated_budget_usd": req["budget_usd"],
                   "decision_metrics_json": "[]", "creative_recommendations_json": "[]", "comparisons_json": "[]",
                   "evidence_refs_json": "[]", "rationale": "Processing failed for this case, so nothing is funded."}
            trace = {"case_id": req["case_id"], "error": errors[-1][1]}
        rows.append(row)
        (config.TRACE_DIR / f"{req['case_id']}.json").write_text(
            json.dumps(trace, ensure_ascii=False, default=str), encoding="utf-8")
        if use_model and i % 25 == 0:
            print(f"  {i}/{len(requests)} cases, {time.time() - start:.0f}s")

    with open(args.out, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(COLUMNS)
        for r in rows:
            w.writerow([r[c] for c in COLUMNS])
    print(f"{len(rows)} rows written to {args.out} in {time.time() - start:.1f}s; "
          f"{len(errors)} case errors; {len(soft_cases)} cases with a failed model step")
    for cid, msg in errors[:10]:
        print("  case error:", cid, msg)
    for cid, msg in soft_cases[:10]:
        print("  model step failed:", cid, msg)
    if use_model:
        print("ledger:", json.dumps(llm.ledger_summary(args.run_id)))


if __name__ == "__main__":
    main()