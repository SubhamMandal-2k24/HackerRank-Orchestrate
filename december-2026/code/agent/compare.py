"""Completed A/B comparisons.

Numbers and the per-arm finding are written by code from the facts layer, one delivery at a time.
The model only (a) shortens what differs and what is held fixed into short phrases and (b) picks one credit
conclusion from a fixed list. Its phrases are rejected if they are long, mention media files, or contain a number
that is not in the facts; a plain fallback is used then.
Pooling: deliveries of one arm are pooled only when they share the same ad and the same scope. A delivery in another
scope, including a scope that is not eligible, is reported separately and never added to the main figure.
"""
from __future__ import annotations

import json
import math
import re
from collections import defaultdict

from . import facts, llm

SYSTEM = ("You summarise completed A/B comparisons for a marketing budget review. Use only the facts provided. "
          "Never calculate a number and never write a number that is not in the facts. Return JSON only.")

ID_TOKEN = re.compile(r"\b[A-Za-z][A-Za-z\-]*[-_]\d+\b")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
NUM = re.compile(r"\d+(?:\.\d+)?")

CREDIT = {
    "single_edit": ("The only change between the arms is the edit described above, with the audience, placement, offer "
                    "and spend held fixed, so the difference can be credited to that edit in this market."),
    "whole_ad": ("More than one thing differs between the arms, so the difference is credited to the whole ad "
                 "presentation, not to a single element."),
    "unclear": ("The test records do not isolate a single element, so the result is reported without crediting "
                "one."),
}


def nums_in_text(text):
    t = DATE.sub(" ", ID_TOKEN.sub(" ", str(text or "")))
    return [float(n) for n in NUM.findall(t)]


def num_variants(x):
    try:
        v = float(x)
    except (TypeError, ValueError):
        return set()
    return {v, round(v, 0), round(v, 1), round(v, 2), float(math.floor(v))}


def time_variants(ms):
    s = ms / 1000
    return num_variants(s) | {float(ms), float(int(s) // 60), float(int(s) % 60), float(math.ceil(s))}


def collect_numbers(obj, out):
    if obj is None or isinstance(obj, bool):
        return
    if isinstance(obj, (int, float)):
        out |= num_variants(obj)
    elif isinstance(obj, str):
        for n in nums_in_text(obj):
            out |= num_variants(n)
    elif isinstance(obj, dict):
        for v in obj.values():
            collect_numbers(v, out)
    elif isinstance(obj, list):
        for v in obj:
            collect_numbers(v, out)


def numbers_ok(text, allowed):
    bad = [n for n in nums_in_text(text) if not any(abs(n - a) < 0.0051 for a in allowed)]
    return not bad, bad


def allowed_numbers(req, payload):
    allowed = {float(i) for i in range(0, 11)}
    collect_numbers(payload, allowed)
    collect_numbers(req["question"], allowed)
    collect_numbers(req.get("budget_usd"), allowed)
    collect_numbers(req.get("secondary_limit_pct"), allowed)
    for arm in payload["arms"]:
        for g in arm["groups"]:
            for t in g.get("played_window_ms") or []:
                allowed |= time_variants(t)
    return allowed


def per_delivery(case):
    pairs = case["pairs"]
    ids = [d for p in pairs.values() for d in p["delivery_ids"]]
    spend = {}
    if ids:
        for r in facts.query("delivery_report.sqlite",
                             f"SELECT delivery_id, spend_usd FROM delivery_report WHERE delivery_id IN ({facts.marks(ids)})", ids):
            spend[r["delivery_id"]] = r["spend_usd"] or 0
    rows = {}
    for p in pairs.values():
        for i, did in enumerate(p["delivery_ids"]):
            o, s = p["outcome_detail"][i], p["sec_detail"][i]
            rows[did] = {"delivery_id": did, "ad_id": p["ad_id"], "scope_id": p["scope_id"],
                         "eligible": p["scope_eligible"], "spend": round(spend.get(did, 0), 2),
                         "outcomes": o["count"], "outcome_status": o["status"], "outcome_report": o["report_id"],
                         "sec_num": s["num"], "sec_den": s["den"], "sec_status": s["status"], "sec_report": s["report_id"]}
    return rows


def group_stats(ds, req):
    spend = round(sum(d["spend"] for d in ds), 2)
    outs = [d["outcomes"] for d in ds]
    outcomes = sum(outs) if all(o is not None for o in outs) else None
    nums = [d["sec_num"] for d in ds]
    dens = [d["sec_den"] for d in ds]
    rate = sum(nums) / sum(dens) * 100 if all(n is not None for n in nums) and all(dens) else None
    return {"spend_usd": spend, "qualifying_outcomes": outcomes,
            "outcome_status": facts.worst_status([d["outcome_status"] for d in ds]),
            "cost_per_outcome": round(spend / outcomes, 2) if outcomes else None,
            "secondary_value_pct": None if rate is None else round(rate, 2),
            "secondary_status": facts.worst_status([d["sec_status"] for d in ds]),
            "meets_limit": facts.check_limit(rate, req["secondary_operator"], req["secondary_limit_pct"])}


def comp_payload(case, cid, arms, rows, windows):
    req = case["request"]
    out = {"comparison_id": cid, "arms": []}
    for arm_id in sorted(arms):
        arm_rows = arms[arm_id]

        def text(key):
            return " | ".join(dict.fromkeys(a[key] or "" for a in arm_rows))[:700]

        groups = defaultdict(list)
        for a in arm_rows:
            r = rows[a["delivery_id"]]
            groups[(r["ad_id"], r["scope_id"])].append(r)
        glist = []
        for (ad, sid), ds in sorted(groups.items()):
            g = group_stats(ds, req)
            segs = [s for d in ds for s in windows.get(d["delivery_id"], [])]
            g.update({"ad_id": ad, "scope_id": sid, "scope_eligible": ds[0]["eligible"],
                      "delivery_ids": [d["delivery_id"] for d in ds],
                      "ad_copy": (case["ads"].get(ad, {}).get("ad_copy") or "")[:200],
                      "played_window_ms": ([min(s["segment_start_ms"] for s in segs),
                                            max(s["segment_end_ms"] for s in segs)] if segs else None),
                      "segment_ids": [s["segment_report_id"] for s in segs],
                      "outcome_reports": [d["outcome_report"] for d in ds],
                      "secondary_reports": [d["sec_report"] for d in ds]})
            glist.append(g)
        out["arms"].append({"arm_id": arm_id, "assignment_text": text("assignment_method"),
                            "changed_text": text("changed_element"), "held_fixed_text": text("held_fixed"),
                            "groups": glist})
    return out


def build_prompt(req, payloads):
    slim = []
    for p in payloads.values():
        slim.append({"comparison_id": p["comparison_id"], "arms": [
            {"arm_id": a["arm_id"], "changed_text": a["changed_text"], "held_fixed_text": a["held_fixed_text"],
             "groups": [{"ad_id": g["ad_id"], "scope_id": g["scope_id"], "ad_copy": g["ad_copy"],
                         "played_window_ms": g["played_window_ms"]} for g in a["groups"]]} for a in p["arms"]]})
    return f"""Request question:
\"\"\"{req['question']}\"\"\"

Completed A/B comparisons (the results are reported separately by code; you only describe the design):
{json.dumps(slim, ensure_ascii=False)}

For each comparison return:
- varied: at most 2 short strings, each under 150 characters, saying only what differs between the arms. Use changed_text and, when the ad copy differs, the ad copy. Do not copy long text, do not mention file names, do not write numbers.
- held_fixed: at most 4 short strings, each under 150 characters, from held_fixed_text.
- credit_choice: one of "single_edit" (the arms differ in exactly one stated edit and everything else is stated as held fixed), "whole_ad" (more than one thing differs, or the played video window differs between arms), or "unclear".
Return JSON: {{"comparisons": [{{"comparison_id": "...", "varied": ["..."], "held_fixed": ["..."], "credit_choice": "..."}}]}}"""


def clean_items(items, allowed, max_items):
    if not isinstance(items, list):
        return None
    out = []
    for s in items[:max_items]:
        if not isinstance(s, str):
            return None
        s = s.strip()
        low = s.lower()
        if not s or len(s) > 170 or any(x in low for x in ("media/", ".mp4", ".jpg")):
            return None
        if not numbers_ok(s, allowed)[0]:
            return None
        out.append(s)
    return out or None


def fmt_window(w):
    return f"{w[0] / 1000:.1f}-{w[1] / 1000:.1f} s"


def group_sentence(arm_id, g, req):
    metric = req["secondary_metric"].replace("_", " ")
    s = f"{arm_id} ({g['ad_id']} in {g['scope_id']}, {', '.join(g['delivery_ids'])}): ${g['spend_usd']:.2f} spent"
    if g["qualifying_outcomes"] is None:
        s += ", qualifying outcomes pending"
    else:
        s += f", {g['qualifying_outcomes']} qualifying outcomes"
        if g["cost_per_outcome"] is not None:
            s += f", ${g['cost_per_outcome']:.2f} per outcome"
    if g["secondary_value_pct"] is None:
        s += f"; {metric} {g['secondary_status']}"
    else:
        verdict = "meets" if g["meets_limit"] else "misses"
        s += (f"; {metric} {g['secondary_value_pct']:.2f}% ({verdict} the {req['secondary_operator']} "
              f"{float(req['secondary_limit_pct']):g}% limit)")
    if not g["scope_eligible"]:
        s += ". This scope is not eligible, so it is reported separately and is not pooled with the other deliveries"
    return s + "."


def headline(payload, req):
    cands = [(a["arm_id"], g) for a in payload["arms"] for g in a["groups"]
             if g["scope_eligible"] and g["cost_per_outcome"] is not None]
    if len(cands) < 2:
        return "Fewer than two eligible results are available, so no arm is ranked."
    arm_id, g = min(cands, key=lambda t: t[1]["cost_per_outcome"])
    s = f"Among the eligible results, {arm_id} has the lowest cost per outcome (${g['cost_per_outcome']:.2f})"
    if g["meets_limit"] is True:
        return s + " and meets the secondary limit."
    if g["meets_limit"] is False:
        return s + ", but it misses the secondary limit."
    return s + ", but its secondary result is not confirmed."


def arm_windows(payload):
    w = {}
    for a in payload["arms"]:
        wins = [tuple(g["played_window_ms"]) for g in a["groups"] if g["played_window_ms"]]
        if wins:
            w[a["arm_id"]] = (min(x[0] for x in wins), max(x[1] for x in wins))
    return w


def build_comparisons(case, use_model=True):
    """Returns (comparisons, evidence_refs, info)."""
    req = case["request"]
    as_of = req["as_of"]
    info = {"skipped": [], "fallback_varied": [], "fallback_held": [], "credit_defaulted": []}
    if not case["ab"]:
        return [], [], info
    rows = per_delivery(case)
    windows = defaultdict(list)
    for v in case["video"]:
        if v["reported_on"] <= as_of:
            windows[v["delivery_id"]].append(v)
    by_comp = defaultdict(lambda: defaultdict(list))
    for a in case["ab"]:
        by_comp[a["comparison_id"]][a["arm_id"]].append(a)

    payloads = {}
    for cid, arms in sorted(by_comp.items()):
        all_rows = [a for rs in arms.values() for a in rs]
        if len(arms) < 2 or any(a["reported_on"] > as_of for a in all_rows):
            info["skipped"].append(cid)
            continue
        payloads[cid] = comp_payload(case, cid, arms, rows, windows)

    model_items = {}
    if use_model and payloads:
        try:
            raw = llm.ask_json(build_prompt(req, payloads), tier="fast", system=SYSTEM,
                               purpose="compare", case_id=req["case_id"])
            items = raw if isinstance(raw, list) else ((raw or {}).get("comparisons") if isinstance(raw, dict) else [])
            for it in items or []:
                if isinstance(it, dict) and it.get("comparison_id") in payloads:
                    model_items[it["comparison_id"]] = it
        except llm.LLMError as e:
            info["model_error"] = str(e)[:200]

    comps, refs = [], []
    for cid, payload in payloads.items():
        allowed = allowed_numbers(req, payload)
        item = model_items.get(cid, {})
        varied = clean_items(item.get("varied"), allowed, 2)
        if varied is None:
            info["fallback_varied"].append(cid)
            varied = [payload["arms"][-1]["changed_text"][:170] or "see the arm descriptions"]
        held = clean_items(item.get("held_fixed"), allowed, 4)
        if held is None:
            info["fallback_held"].append(cid)
            held = [payload["arms"][0]["held_fixed_text"][:170] or "see the arm descriptions"]

        wins = arm_windows(payload)
        windows_differ = len(set(wins.values())) > 1
        if windows_differ:
            varied.append("Which part of the same video played: " +
                          "; ".join(f"{arm} {fmt_window(w)}" for arm, w in sorted(wins.items())))
            credit = CREDIT["whole_ad"]
        else:
            choice = item.get("credit_choice")
            if choice not in CREDIT:
                info["credit_defaulted"].append(cid)
                choice = "unclear"
            credit = CREDIT[choice]

        sentences = [group_sentence(a["arm_id"], g, req) for a in payload["arms"] for g in a["groups"]]
        finding = " ".join(sentences + [headline(payload, req), credit])

        arm_results = []
        for arm in payload["arms"]:
            for g in arm["groups"]:
                arm_results.append({"arm_id": arm["arm_id"], "ad_variant_id": g["ad_id"], "scope_id": g["scope_id"],
                                    "scope_eligible": g["scope_eligible"], "delivery_ids": g["delivery_ids"],
                                    "spend_usd": g["spend_usd"], "qualifying_outcomes": g["qualifying_outcomes"],
                                    "qualifying_outcome_status": g["outcome_status"],
                                    "cost_per_outcome": g["cost_per_outcome"],
                                    "secondary_value": g["secondary_value_pct"],
                                    "secondary_status": g["secondary_status"], "meets_limit": g["meets_limit"]})
                for rid in g["outcome_reports"] + g["secondary_reports"]:
                    if rid:
                        refs.append({"source_id": rid, "detail": f"{cid} {arm['arm_id']}: report for {g['ad_id']} in {g['scope_id']} ({', '.join(g['delivery_ids'])})"})
                for sid in g["segment_ids"]:
                    refs.append({"source_id": sid, "detail": f"{cid} {arm['arm_id']}: playback segment of {g['ad_id']}; played window {fmt_window(g['played_window_ms'])}"})
        refs.append({"source_id": cid, "detail": f"Completed comparison {cid} with {len(payload['arms'])} arms"})
        comps.append({"status": "analyzed", "comparison_id": cid, "arms": [a["arm_id"] for a in payload["arms"]],
                      "varied": varied, "held_fixed": held, "finding": finding, "arm_results": arm_results})
    return comps, refs, info