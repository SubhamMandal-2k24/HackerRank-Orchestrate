"""Profile the request files and the linked data to see which situations the agent must handle."""
import csv
import os
import sqlite3
from collections import Counter, defaultdict

D = "dataset"
OUT = "request_profile.txt"
FILES = ["sample_marketing_requests.csv", "marketing_requests.csv"]

KEYWORDS = {
    "test_cost": ["per arm", "one-time", "fee", "setup", "price"],
    "forecast": ["forecast", "project", "expect"],
    "peer": ["peer", "benchmark", "competitor"],
    "new_creative": ["new creative", "brief", "make a new", "new video", "new image"],
    "timestamp_video": ["timestamp", "segment", "opening", "second"],
    "language": ["language", "translated", "bilingual"],
    "pending": ["pending", "settle", "still coming"],
    "contribution": ["contribution", "retained", "incentive", "refund"],
    "ab_test": ["a/b", "comparison", "test"],
}


def q(db, sql):
    conn = sqlite3.connect(os.path.join(D, db))
    conn.row_factory = sqlite3.Row
    rows = [dict(r) for r in conn.execute(sql)]
    conn.close()
    return rows


def read_csv(name):
    with open(os.path.join(D, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def clip(value, n=300):
    text = str(value)
    return text if len(text) <= n else text[:n] + "..."


def main():
    scopes = q("case_scopes.sqlite", "SELECT * FROM case_scopes")
    deliveries = q("delivery_report.sqlite", "SELECT * FROM delivery_report")
    outcomes = q("outcome_reports.sqlite", "SELECT * FROM outcome_reports")
    secondary = q("secondary_reports.sqlite", "SELECT * FROM secondary_reports")
    limits = q("ad_limits.sqlite", "SELECT * FROM ad_limits")
    ads = {a["ad_id"]: a for a in q("ads.sqlite", "SELECT * FROM ads")}
    abt = q("ab_tests.sqlite", "SELECT * FROM ab_tests")
    vids = q("video_segment_metrics.sqlite", "SELECT * FROM video_segment_metrics")

    scope_case = {s["scope_id"]: s["case_id"] for s in scopes}
    deliv_case = {d["delivery_id"]: scope_case.get(d["scope_id"]) for d in deliveries}

    by_case = defaultdict(lambda: defaultdict(list))
    for s in scopes:
        by_case[s["case_id"]]["scopes"].append(s)
    for d in deliveries:
        by_case[scope_case.get(d["scope_id"])]["deliveries"].append(d)
    for o in outcomes:
        by_case[deliv_case.get(o["delivery_id"])]["outcomes"].append(o)
    for s in secondary:
        by_case[deliv_case.get(s["delivery_id"])]["secondary"].append(s)
    for a in abt:
        by_case[deliv_case.get(a["delivery_id"])]["ab"].append(a)
    for v in vids:
        by_case[deliv_case.get(v["delivery_id"])]["video"].append(v)
    for l in limits:
        by_case[scope_case.get(l["scope_id"])]["limits"].append(l)

    with open(OUT, "w", encoding="utf-8") as out:
        w = lambda s="": out.write(s + "\n")

        w("===== GLOBAL DATA =====")
        w(f"ad_source: {Counter(a['ad_source'] for a in ads.values())}")
        w(f"media ext: {Counter(os.path.splitext(a['media_path'] or '')[1] for a in ads.values())}")
        w(f"outcome stage: {Counter(o['stage'] for o in outcomes)}")
        w(f"outcome events (top 25): {Counter(o['event'] for o in outcomes).most_common(25)}")
        w(f"outcome rows with settles_on: {sum(1 for o in outcomes if o['settles_on'])}")
        defs = Counter(o['measurement_definition'] for o in outcomes if o['measurement_definition'])
        w(f"outcome measurement definitions: {len(defs)} distinct; examples:")
        for text, n in defs.most_common(4):
            w(f"   [{n}] {clip(text, 400)}")
        w(f"secondary metrics: {Counter(s['metric'] for s in secondary)}")
        w(f"secondary window_days: {Counter(s['window_days'] for s in secondary)}")
        w(f"secondary null numerators: {sum(1 for s in secondary if s['numerator'] is None)}")
        w(f"secondary zero denominators: {sum(1 for s in secondary if s['denominator'] == 0)}")
        w(f"ad_limits max_spend==0: {sum(1 for l in limits if l['max_spend_usd'] == 0)} of {len(limits)}")
        w(f"ad_limits distinct reasons (top 8): {Counter(l['reason'] for l in limits).most_common(8)}")
        w(f"ad_limits with remaining_capacity: {sum(1 for l in limits if l['remaining_capacity'] is not None)}")
        w(f"scopes eligible: {Counter(s['eligible'] for s in scopes)}; language None: {sum(1 for s in scopes if not s['language'])}")
        arms = Counter(a["comparison_id"] for a in abt)
        w(f"ab comparisons: {len(arms)}; arms per comparison: {Counter(arms.values())}")
        w(f"deliveries with no case: {sum(1 for c in deliv_case.values() if c is None)}")

        for name in FILES:
            if not os.path.exists(os.path.join(D, name)):
                continue
            reqs = read_csv(name)
            w(f"\n\n===== {name}: {len(reqs)} requests =====")
            w(f"columns: {list(reqs[0].keys())}")
            for col in ["objective", "success_event", "secondary_metric", "secondary_operator", "secondary_limit_pct"]:
                w(f"{col}: {Counter(r.get(col) for r in reqs).most_common(12)}")
            w(f"outcome_value_usd set: {sum(1 for r in reqs if r.get('outcome_value_usd'))}")
            w(f"incentive_cost_usd set: {sum(1 for r in reqs if r.get('incentive_cost_usd'))}")
            w(f"decision_deadline set: {sum(1 for r in reqs if r.get('decision_deadline'))}")

            kw = Counter()
            for r in reqs:
                text = r["question"].lower()
                for group, words in KEYWORDS.items():
                    if any(word in text for word in words):
                        kw[group] += 1
            w(f"question keyword groups: {dict(kw)}")

            flags = Counter()
            for r in reqs:
                c = by_case[r["case_id"]]
                as_of = r["as_of"]
                if any(o["reported_on"] > as_of for o in c["outcomes"]):
                    flags["outcome_reported_after_as_of"] += 1
                if any(s["reported_on"] > as_of for s in c["secondary"]):
                    flags["secondary_reported_after_as_of"] += 1
                if any(s["numerator"] is None for s in c["secondary"]):
                    flags["secondary_null_numerator"] += 1
                if any(o["settles_on"] for o in c["outcomes"]):
                    flags["outcome_has_settles_on"] += 1
                if any(o["measurement_definition"] for o in c["outcomes"]):
                    flags["outcome_has_definition"] += 1
                if any(l["effective_on"] > as_of or l["reported_on"] > as_of for l in c["limits"]):
                    flags["limit_dated_after_as_of"] += 1
                if c["limits"]:
                    flags["has_ad_limits"] += 1
                if c["ab"]:
                    flags["has_ab_test"] += 1
                if c["video"]:
                    flags["has_video_segments"] += 1
                if any(ads.get(d["ad_id"], {}).get("ad_source") != "campaign" for d in c["deliveries"]):
                    flags["has_non_campaign_ads"] += 1
                if any(not s["eligible"] for s in c["scopes"]):
                    flags["has_ineligible_scope"] += 1
                if any(d["ad_id"] not in ads for d in c["deliveries"]):
                    flags["delivery_ad_missing_in_ads"] += 1
                stages = {o["event"] for o in c["outcomes"]}
                if r["success_event"] and r["success_event"] not in stages:
                    flags["success_event_not_in_outcomes"] += 1
            w(f"data flags (cases): {dict(flags)}")
            w(f"scopes per case: {Counter(len(by_case[r['case_id']]['scopes']) for r in reqs)}")

            w("\n-- example questions: one per objective (full row) --")
            seen = set()
            for r in reqs:
                key = (r["objective"], bool(r.get("outcome_value_usd")))
                if key in seen:
                    continue
                seen.add(key)
                w(f"[{r['case_id']}] " + " | ".join(f"{k}={clip(v, 700)}" for k, v in r.items()))

            w("\n-- example questions: one per keyword group --")
            shown = set()
            for group, words in KEYWORDS.items():
                for r in reqs:
                    if r["case_id"] in shown:
                        continue
                    if any(word in r["question"].lower() for word in words):
                        shown.add(r["case_id"])
                        w(f"({group}) [{r['case_id']}] {clip(r['question'], 700)}")
                        break

    print(f"Wrote {OUT} ({os.path.getsize(OUT)} bytes)")


if __name__ == "__main__":
    main()