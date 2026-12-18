"""Run facts + allocator over the scored requests and report risk categories.  Writes survey.txt.

No labels exist for these cases, so this finds places where the rules are likely to be wrong
(unseen data shapes, caps that don't bind, text that asks for its own arithmetic).
"""
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from agent import facts  # noqa: E402
from agent.allocate import allocate  # noqa: E402

TEXT_FLAGS = {
    "block/booking terms": ["block", "signed", "quote", "booking"],
    "no partial": ["no partial", "complete block", "at most one"],
    "round": ["round"],
    "per-unit terms in text": ["per qualifying unit", "contribution per", "per unit"],
    "stress/one more": ["one additional", "one more", "one fewer", "if one of"],
    "peer/benchmark": ["peer", "benchmark", "reference extract"],
    "test pricing/deadline": ["price the test", "both arms", "report by", "one-time", "fee"],
    "forecast": ["forecast", "project", "projected"],
    "new creative brief": ["new creative", "creative brief", "send the client a brief"],
    "named delivery id": ["delivery_"],
}


def clip(t, n=170):
    t = str(t or "")
    return t if len(t) <= n else t[:n] + "..."


def main():
    reqs = [dict(r) for r in facts.load_requests("marketing_requests.csv")]
    cats, examples = Counter(), defaultdict(list)
    unalloc_share, n_alloc = [], Counter()
    excl = Counter()
    status_counts = Counter()

    def tag(name, cid):
        cats[name] += 1
        if len(examples[name]) < 8:
            examples[name].append(cid)

    for req in reqs:
        cid = req["case_id"]
        case = facts.build_case(req)
        res = allocate(case)
        budget = float(req["budget_usd"])
        unalloc_share.append(res["unallocated_budget_usd"] / budget if budget else 0)
        n_alloc[len(res["allocations"])] += 1
        if not res["allocations"]:
            tag("ZERO allocations", cid)
        if res["unallocated_budget_usd"] > 0.5 * budget:
            tag("more than half unallocated", cid)
        pairs = case["pairs"]
        for e in res["excluded"]:
            for r in e["reasons"]:
                excl[r] += 1
        for p in pairs.values():
            if p["ad_source"] == "campaign":
                status_counts[("outcome", p["outcome_status"])] += 1
                status_counts[("secondary", p["sec_status"])] += 1
        funded = {(a["ad_variant_id"], a["scope"]["scope_id"]) for a in res["allocations"]}
        if any(pairs[k]["cap"] is None and pairs[k]["scope_cap"] is None for k in funded):
            tag("funded pair with NO cap at all", cid)
        if any(pairs[k]["ad_limit_row"] and pairs[k]["ad_limit_row"]["remaining_capacity"] is not None for k in pairs):
            tag("remaining_capacity present", cid)
        if any(p["hidden_limit_rows"] for p in pairs.values()):
            tag("ad limit dated after as_of (hidden)", cid)
        if any(p["hidden_outcome_rows"] for p in pairs.values()):
            tag("outcome row hidden by cutoff", cid)
        if any(p["ad_source"] == "campaign" and p["outcome_status"] != "confirmed" for p in pairs.values()):
            tag("a client pair has non-confirmed outcome", cid)
        if any(len(p["delivery_ids"]) > 1 for p in pairs.values()):
            tag("a pair pools several deliveries", cid)
        if any(p["ad_source"] == "peer" for p in pairs.values()):
            tag("peer ads in scope", cid)
        if case["ab"]:
            tag("has completed A/B rows", cid)
        if len({p["sec_window"] for p in pairs.values() if p["sec_window"]}) > 1:
            tag("mixed secondary windows in one case", cid)
        text = req["question"].lower()
        for name, words in TEXT_FLAGS.items():
            if any(w in text for w in words):
                tag("TEXT: " + name, cid)
        for d in re.findall(r"delivery_\d+", text):
            if not any(d in p["delivery_ids"] for p in pairs.values()):
                tag("TEXT: named delivery not in case pairs", cid)
                break

    with open("survey.txt", "w", encoding="utf-8") as out:
        w = lambda s="": out.write(s + "\n")
        w(f"scored cases: {len(reqs)}")
        w(f"allocations per case: {dict(sorted(n_alloc.items()))}")
        mean = sum(unalloc_share) / len(unalloc_share)
        w(f"mean unallocated share: {mean:.2f}; cases with 100% unallocated: {sum(1 for s in unalloc_share if s > 0.999)}")
        w(f"exclusion reasons (pairs): {dict(excl.most_common())}")
        w(f"client pair statuses: {dict(sorted(status_counts.items()))}")
        w("\n== CATEGORIES (count, example case ids) ==")
        for name, n in sorted(cats.items(), key=lambda kv: -kv[1]):
            w(f"{n:4d}  {name}   e.g. {examples[name]}")

        w("\n== outcome_reports: several rows for the same delivery+event ==")
        rows = facts.query("outcome_reports.sqlite", "SELECT * FROM outcome_reports")
        grp = defaultdict(list)
        for r in rows:
            grp[(r["delivery_id"], r["event"])].append(r)
        multi = {k: v for k, v in grp.items() if len(v) > 1}
        w(f"groups with >1 row: {len(multi)} of {len(grp)}")
        for k, v in list(multi.items())[:6]:
            w(f"-- {k}")
            for r in sorted(v, key=lambda r: r["reported_on"]):
                w(f"   {r['report_id']} count={r['count']} reported={r['reported_on']} settles={r['settles_on']} "
                  f"def={clip(r['measurement_definition'])}")

        w("\n== measurement_definition texts (count) ==")
        for text, n in Counter(r["measurement_definition"] for r in rows if r["measurement_definition"]).most_common(60):
            w(f"{n:4d}  {clip(text, 220)}")

        w("\n== ad_limits: several rows for the same ad+scope ==")
        lim = facts.query("ad_limits.sqlite", "SELECT * FROM ad_limits")
        g2 = defaultdict(list)
        for r in lim:
            g2[(r["ad_id"], r["scope_id"])].append(r)
        m2 = {k: v for k, v in g2.items() if len(v) > 1}
        w(f"pairs with >1 limit row: {len(m2)} of {len(g2)}")
        for k, v in list(m2.items())[:6]:
            w(f"-- {k}")
            for r in sorted(v, key=lambda r: r["effective_on"]):
                w(f"   {r['limit_id']} max={r['max_spend_usd']} cap_units={r['remaining_capacity']} "
                  f"effective={r['effective_on']} reported={r['reported_on']} reason={clip(r['reason'], 90)}")

    print(f"Wrote survey.txt")
    print(f"cases with zero allocations: {cats['ZERO allocations']}; mean unallocated share: {mean:.2f}")


if __name__ == "__main__":
    main()