"""Evaluator.  python code/evaluate.py --requests marketing_requests.csv --output output.csv

Reads the generated output file and checks every case against the raw tables, independent of the allocator.
  Evidence : the brief exists; every cited id exists in this case; nothing cited was reported after as_of;
             each funded pair cites an outcome report and a secondary report for each of its deliveries.
  Reasoning: each metric entry is recomputed from the cited reports only (spend from the delivery table).
  Decision : budget identity, eligibility, client ads only, caps from the limit rows visible at the cutoff,
             funded pairs are confirmed and inside the secondary limit, scope totals inside the scope cap.
  Gaps     : the request asks for a test or creative idea (keyword based) and the output has none, or it lists
             fixed booking options this version does not handle. Gaps are reported, not counted as failures.
Writes evaluation/evaluation.md (one verdict per case) and evaluation/evaluation_summary.json.
Not yet checked: quality of creative recommendations and of proposed or analysed A/B comparisons.
"""
import argparse
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from agent import config, facts  # noqa: E402

ASK_WORDS = ("propose", "follow-up", "follow up", "next test", "a/b", "new creative", "creative brief",
             "isolate", "test that")
OPTION_WORDS = ("booking options", "each option", "fixed booking")
TOL = 0.011


def raw_case(req):
    marks = facts.marks
    cid = req["case_id"]
    scopes = {s["scope_id"]: s for s in
              facts.query("case_scopes.sqlite", "SELECT * FROM case_scopes WHERE case_id=?", (cid,))}
    sids = list(scopes)
    deliveries = facts.query("delivery_report.sqlite",
                             f"SELECT * FROM delivery_report WHERE scope_id IN ({marks(sids)})", sids) if sids else []
    dids = [d["delivery_id"] for d in deliveries]

    def by_delivery(db, table):
        return facts.query(db, f"SELECT * FROM {table} WHERE delivery_id IN ({marks(dids)})", dids) if dids else []

    ad_ids = sorted({d["ad_id"] for d in deliveries})
    ads = {a["ad_id"]: a for a in facts.query("ads.sqlite", f"SELECT * FROM ads WHERE ad_id IN ({marks(ad_ids)})",
                                              ad_ids)} if ad_ids else {}
    limits = facts.query("ad_limits.sqlite", f"SELECT * FROM ad_limits WHERE scope_id IN ({marks(sids)})",
                         sids) if sids else []
    return {"scopes": scopes, "deliveries": deliveries, "delivery_ids": set(dids), "ads": ads, "limits": limits,
            "outcomes": by_delivery("outcome_reports.sqlite", "outcome_reports"),
            "secondary": by_delivery("secondary_reports.sqlite", "secondary_reports"),
            "ab": by_delivery("ab_tests.sqlite", "ab_tests"),
            "video": by_delivery("video_segment_metrics.sqlite", "video_segment_metrics")}


def effective_cap(raw, as_of, ad, scope_id):
    caps = []
    scope_cap = raw["scopes"][scope_id]["max_spend_usd"]
    if scope_cap is not None:
        caps.append(scope_cap)
    vis = [l for l in raw["limits"] if l["ad_id"] == ad and l["scope_id"] == scope_id
           and l["effective_on"] <= as_of and l["reported_on"] <= as_of]
    if vis:
        best = max(vis, key=lambda l: (l["effective_on"], l["reported_on"], facts.num_id(l["limit_id"])))
        if best["max_spend_usd"] is not None:
            caps.append(best["max_spend_usd"])
    return min(caps) if caps else None


def evaluate_case(req, row, raw=None):
    """Returns (findings, stats). A finding is {layer, level, msg}; level is fail, gap or note."""
    raw = raw or raw_case(req)
    f, stats = [], {"refs": 0, "metrics": 0, "allocations": 0}

    def add(layer, level, msg):
        f.append({"layer": layer, "level": level, "msg": msg})

    as_of = req["as_of"]
    try:
        alloc = json.loads(row["allocations_json"])
        metrics = json.loads(row["decision_metrics_json"])
        refs = json.loads(row["evidence_refs_json"])
        creative = json.loads(row["creative_recommendations_json"])
        comps = json.loads(row["comparisons_json"])
        unalloc = float(row["unallocated_budget_usd"])
    except Exception as e:
        add("contract", "fail", f"unparseable output cell: {type(e).__name__}")
        return f, stats

    # ---- evidence
    if facts.get_brief(req["campaign_id"]) is None:
        add("evidence", "fail", "no campaign brief found for this campaign id")
    out_by_id = {o["report_id"]: o for o in raw["outcomes"]}
    sec_by_id = {s["report_id"]: s for s in raw["secondary"]}
    lim_by_id = {l["limit_id"]: l for l in raw["limits"]}
    ab_ids = {a["comparison_id"] for a in raw["ab"]} | {a["delivery_id"] for a in raw["ab"]}
    vid_by_id = {v["segment_report_id"]: v for v in raw["video"]}
    cited_out, cited_sec = defaultdict(list), defaultdict(list)
    stats["refs"] = len(refs)
    for r in refs:
        sid = r.get("source_id")
        if sid == req["case_id"] or sid in raw["scopes"] or sid in raw["delivery_ids"] or sid in ab_ids:
            continue
        if sid in out_by_id:
            o = out_by_id[sid]
            if o["reported_on"] > as_of:
                add("evidence", "fail", f"cites {sid} reported {o['reported_on']}, after the cutoff {as_of}")
            if facts.definition_role(o["measurement_definition"]) == "dashboard":
                add("evidence", "fail", f"cites dashboard or placeholder outcome row {sid}")
            cited_out[o["delivery_id"]].append(o)
        elif sid in sec_by_id:
            s = sec_by_id[sid]
            if s["reported_on"] > as_of:
                add("evidence", "fail", f"cites {sid} reported {s['reported_on']}, after the cutoff {as_of}")
            cited_sec[s["delivery_id"]].append(s)
        elif sid in lim_by_id:
            l = lim_by_id[sid]
            if l["effective_on"] > as_of or l["reported_on"] > as_of:
                add("evidence", "fail", f"cites limit {sid} not yet in force at {as_of}")
        elif sid in vid_by_id:
            if vid_by_id[sid]["reported_on"] > as_of:
                add("evidence", "fail", f"cites video segment {sid} reported after the cutoff")
        else:
            add("evidence", "fail", f"cited source {sid} is not a record of this case")

    def deliveries_of(ad, sid):
        return [d for d in raw["deliveries"] if d["ad_id"] == ad and d["scope_id"] == sid]

    # ---- reasoning: recompute every metric entry from the cited reports
    for m in metrics:
        stats["metrics"] += 1
        ad, sid = m.get("ad_variant_id"), (m.get("scope") or {}).get("scope_id")
        ds = deliveries_of(ad, sid)
        if not ds:
            add("reasoning", "fail", f"metric entry for {ad}/{sid} has no deliveries in this case")
            continue
        pr, se = m.get("primary") or {}, m.get("secondary") or {}
        spend = round(sum(d["spend_usd"] or 0 for d in ds), 2)
        out_rows = []
        for d in ds:
            rows = [o for o in cited_out[d["delivery_id"]] if o["event"] == req["success_event"]]
            out_rows.append(rows[-1] if rows else None)
        if any(r is None for r in out_rows):
            if pr.get("status") == "confirmed":
                add("reasoning", "fail", f"{ad}/{sid}: primary marked confirmed but no outcome report is cited")
        elif any(r["count"] is None for r in out_rows):
            if pr.get("status") == "confirmed":
                add("reasoning", "fail", f"{ad}/{sid}: primary marked confirmed but a cited outcome count is null")
        else:
            total = sum(r["count"] for r in out_rows)
            if m.get("qualifying_outcomes") is not None and m["qualifying_outcomes"] != total:
                add("reasoning", "fail", f"{ad}/{sid}: outcomes {m['qualifying_outcomes']} != cited total {total}")
            if m.get("spend_usd") is not None and abs(m["spend_usd"] - spend) > TOL:
                add("reasoning", "fail", f"{ad}/{sid}: spend {m['spend_usd']} != delivery total {spend}")
            exp, obj = None, req["objective"]
            if obj == "cost_per_outcome":
                exp = round(spend / total, 2) if total else None
            elif obj == "max_confirmed_outcomes":
                exp = total
            elif obj == "net_value" and req.get("outcome_value_usd"):
                inc = float(req["incentive_cost_usd"]) if req.get("incentive_cost_usd") else 0.0
                exp = round(total * (float(req["outcome_value_usd"]) - inc) - spend, 2)
            if exp is not None and pr.get("value") is not None and abs(exp - pr["value"]) > TOL:
                add("reasoning", "fail", f"{ad}/{sid}: primary value {pr['value']} but cited reports give {exp}")
        sec_rows = []
        for d in ds:
            rows = [s for s in cited_sec[d["delivery_id"]] if s["metric"] == req["secondary_metric"]]
            sec_rows.append(rows[-1] if rows else None)
        if any(r is None for r in sec_rows):
            if se.get("status") == "confirmed":
                add("reasoning", "fail", f"{ad}/{sid}: secondary marked confirmed but no secondary report is cited")
        elif any(r["numerator"] is None for r in sec_rows):
            if se.get("value") is not None or se.get("meets_limit") is not None or se.get("status") == "confirmed":
                add("reasoning", "fail", f"{ad}/{sid}: secondary is pending in the cited report but a result is claimed")
        elif all(r["denominator"] for r in sec_rows):
            rate = sum(r["numerator"] for r in sec_rows) / sum(r["denominator"] for r in sec_rows) * 100
            if se.get("value") is None or abs(se["value"] - rate) > TOL:
                add("reasoning", "fail", f"{ad}/{sid}: secondary value {se.get('value')} but cited reports give {rate:.2f}")
            meets = facts.check_limit(rate, req["secondary_operator"], req["secondary_limit_pct"])
            if se.get("meets_limit") != meets:
                add("reasoning", "fail", f"{ad}/{sid}: meets_limit {se.get('meets_limit')} but recomputed {meets}")

    # ---- decision
    metric_by_pair = {(m.get("ad_variant_id"), (m.get("scope") or {}).get("scope_id")): m for m in metrics}
    total_alloc, by_scope = 0.0, Counter()
    for a in alloc:
        stats["allocations"] += 1
        ad, sid, amt = a.get("ad_variant_id"), (a.get("scope") or {}).get("scope_id"), float(a.get("allocation_usd") or 0)
        total_alloc += amt
        by_scope[sid] += amt
        if sid not in raw["scopes"]:
            add("decision", "fail", f"{ad}/{sid}: scope does not belong to this case")
            continue
        if not raw["scopes"][sid]["eligible"]:
            add("decision", "fail", f"{ad}/{sid}: funded a scope marked not eligible")
        if raw["ads"].get(ad, {}).get("ad_source") != "campaign":
            add("decision", "fail", f"{ad}/{sid}: funded an ad that is not a client campaign ad")
        if not deliveries_of(ad, sid):
            add("decision", "fail", f"{ad}/{sid}: no delivery evidence for this placement")
            continue
        if amt <= 0:
            add("decision", "fail", f"{ad}/{sid}: non-positive allocation {amt}")
        cap = effective_cap(raw, as_of, ad, sid)
        if cap is not None and amt > cap + 1e-6:
            add("decision", "fail", f"{ad}/{sid}: allocation {amt} exceeds the cap {cap} in force at {as_of}")
        m = metric_by_pair.get((ad, sid))
        if m is None:
            add("decision", "fail", f"{ad}/{sid}: funded but has no decision metric entry")
        else:
            if (m.get("secondary") or {}).get("meets_limit") is not True:
                add("decision", "fail", f"{ad}/{sid}: funded without a confirmed pass on the secondary limit")
            if (m.get("primary") or {}).get("status") != "confirmed":
                add("decision", "fail", f"{ad}/{sid}: funded on a primary result that is not confirmed")
        for d in deliveries_of(ad, sid):
            if not any(o["event"] == req["success_event"] for o in cited_out[d["delivery_id"]]):
                add("evidence", "fail", f"{ad}/{sid}: {d['delivery_id']} has no cited outcome report")
            if not any(s["metric"] == req["secondary_metric"] for s in cited_sec[d["delivery_id"]]):
                add("evidence", "fail", f"{ad}/{sid}: {d['delivery_id']} has no cited secondary report")
    for sid, amt in by_scope.items():
        cap = raw["scopes"].get(sid, {}).get("max_spend_usd")
        if cap is not None and amt > cap + 1e-6:
            add("decision", "fail", f"{sid}: total funded {amt} exceeds the scope cap {cap}")
    budget = float(req["budget_usd"])
    if total_alloc > budget + 1e-6:
        add("decision", "fail", f"allocations {total_alloc} exceed the budget {budget}")
    if abs(total_alloc + unalloc - budget) > 0.01:
        add("decision", "fail", f"allocations {total_alloc} + unallocated {unalloc} != budget {budget}")

    if unalloc > 0.005:
        for (ad, sid), m in metric_by_pair.items():
            ok = ((m.get("secondary") or {}).get("meets_limit") is True and (m.get("primary") or {}).get("status") == "confirmed"
                  and sid in raw["scopes"] and raw["scopes"][sid]["eligible"])
            cap = effective_cap(raw, as_of, ad, sid) if ok else None
            if ok and cap is not None:
                room = min(cap - sum(float(a["allocation_usd"]) for a in alloc if a["ad_variant_id"] == ad
                                     and a["scope"]["scope_id"] == sid), unalloc)
                if room > 0.5:
                    add("decision", "note", f"${unalloc:g} unallocated while {ad}/{sid} passes with ${room:g} of room "
                                            "(may be intended, for example a complete-block rule)")
                    break

    # ---- gaps
    q = req["question"].lower()
    if any(w in q for w in OPTION_WORDS):
        add("gap", "gap", "request lists fixed booking options with their own projected counts; not handled in this version")
    if any(w in q for w in ASK_WORDS) and not creative and not comps:
        add("gap", "gap", "request appears to ask for a test or creative idea (keyword match); output has none")
    return f, stats


def verdict(findings):
    if any(x["level"] == "fail" for x in findings):
        return "FAIL"
    if any(x["level"] == "gap" for x in findings):
        return "PASS_WITH_GAPS"
    return "PASS"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--requests", default="marketing_requests.csv")
    ap.add_argument("--output", default="output.csv")
    ap.add_argument("--report", default=str(config.EVAL_DIR / "evaluation.md"))
    args = ap.parse_args()

    requests = [dict(r) for r in facts.load_requests(args.requests)]
    with open(args.output, encoding="utf-8", newline="") as fh:
        rows = {r["case_id"]: r for r in csv.DictReader(fh)}

    verdicts, fail_kinds, gap_kinds, body = Counter(), Counter(), Counter(), []
    for req in requests:
        cid = req["case_id"]
        if cid not in rows:
            findings, stats = [{"layer": "contract", "level": "fail", "msg": "no output row for this case"}], {}
        else:
            findings, stats = evaluate_case(req, rows[cid])
        v = verdict(findings)
        verdicts[v] += 1
        for x in findings:
            kind = x["msg"].split(":", 1)[-1].strip()[:70]
            if x["level"] == "fail":
                fail_kinds[x["layer"]] += 1
            if x["level"] == "gap":
                gap_kinds[x["msg"][:70]] += 1
        body.append(f"### {cid} - {v}")
        body.append(f"Checked evidence ({stats.get('refs', 0)} cited sources, none after {req['as_of']}), "
                    f"reasoning ({stats.get('metrics', 0)} metric entries recomputed from cited reports), "
                    f"decision ({stats.get('allocations', 0)} allocations against eligibility, caps, secondary limit, budget).")
        for x in findings:
            body.append(f"- {x['level'].upper()} [{x['layer']}] {x['msg']}")
        body.append("")

    head = ["# Evaluation", "",
            f"Cases evaluated: {len(requests)}. Verdicts: " + ", ".join(f"{k} {n}" for k, n in sorted(verdicts.items())) + ".",
            "", "Each verdict comes from `code/evaluate.py`, which re-reads the output file and checks it against the raw "
            "tables (not through the allocator). FAIL means a check on evidence, reasoning or the decision failed. "
            "PASS_WITH_GAPS means all checks passed but the request seems to ask for something the output does not contain. "
            "PASS means no failures and no gaps.", "",
            "Not yet checked: the quality of creative recommendations and of proposed or analysed A/B comparisons, "
            "and whether the model-extracted terms (values, block rules) mean what the question meant. "
            "The evaluator reimplements the cap and cutoff rules, so a wrong reading of the data would appear in both places.", ""]
    if fail_kinds:
        head += ["Failures by layer: " + ", ".join(f"{k} {n}" for k, n in fail_kinds.most_common()), ""]
    if gap_kinds:
        head += ["Gaps: " + "; ".join(f"{k} ({n})" for k, n in gap_kinds.most_common()), ""]
    Path(args.report).parent.mkdir(parents=True, exist_ok=True)
    Path(args.report).write_text("\n".join(head + body), encoding="utf-8", newline="\n")
    (Path(args.report).parent / "evaluation_summary.json").write_text(
        json.dumps({"verdicts": dict(verdicts), "failures_by_layer": dict(fail_kinds),
                    "gaps": dict(gap_kinds)}, indent=1), encoding="utf-8")
    print("verdicts:", dict(verdicts))
    print("failures by layer:", dict(fail_kinds))
    print("gaps:", dict(gap_kinds))
    print("wrote", args.report)


if __name__ == "__main__":
    main()