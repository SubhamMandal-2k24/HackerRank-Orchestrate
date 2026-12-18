"""Build evaluation/usage_report.md from the model-call ledger of one run.
  python code/tools/make_usage_report.py --run-id final --requests 500
Prices come from code/pricing.json (filled in by hand from the provider's pricing page); none are assumed.
"""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from agent import config  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-id", default="final")
    ap.add_argument("--requests", type=int, default=500)
    ap.add_argument("--out", default=str(config.EVAL_DIR / "usage_report.md"))
    args = ap.parse_args()

    ledger = config.LEDGER_DIR / f"{args.run_id}.jsonl"
    rows = [json.loads(l) for l in ledger.read_text(encoding="utf-8").splitlines() if l.strip()] if ledger.exists() else []
    pricing = {}
    pfile = config.PACKAGE_ROOT / "pricing.json"
    if pfile.exists():
        pricing = json.loads(pfile.read_text(encoding="utf-8"))
    prices = pricing.get("usd_per_million_tokens", {})

    per, failed = {}, Counter()
    for r in rows:
        if r.get("ok", True) is False:
            failed[str(r.get("error_code"))] += 1
            continue
        m = per.setdefault(r["model"], {"calls": 0, "hits": 0, "in": 0, "out": 0, "thought": 0, "secs": 0.0})
        if r.get("cache_hit"):
            m["hits"] += 1
            continue
        m["calls"] += 1
        m["in"] += r.get("input_tokens", 0)
        m["out"] += r.get("output_tokens", 0)
        m["thought"] += r.get("thought_tokens", 0)
        m["secs"] += r.get("seconds", 0)

    def cost(model, m):
        p = prices.get(model) or {}
        if p.get("input") is None or p.get("output") is None:
            return None
        return m["in"] / 1e6 * p["input"] + (m["out"] + m["thought"]) / 1e6 * p["output"]

    tot = {k: sum(m[k] for m in per.values()) for k in ("calls", "hits", "in", "out", "thought")}
    all_tokens = tot["in"] + tot["out"] + tot["thought"]
    costs = [cost(k, m) for k, m in per.items()]
    est = sum(costs) if per and all(c is not None for c in costs) else None
    n = max(args.requests, 1)

    L = ["# Token usage and cost", "",
         f"Run: `{args.run_id}` (the run that produced the submitted output.csv). Requests in the run: {args.requests}.",
         "Provider: Google (Gemini API, free-tier key).", "",
         "| Model | Live calls | Input tokens | Output tokens | Thinking tokens | Est. cost (USD) |", "|---|---|---|---|---|---|"]
    for k, m in sorted(per.items()):
        c = cost(k, m)
        L.append(f"| {k} | {m['calls']} | {m['in']} | {m['out']} | {m['thought']} | {'not computed' if c is None else f'{c:.4f}'} |")
    L += [f"| **Total** | {tot['calls']} | {tot['in']} | {tot['out']} | {tot['thought']} | "
          f"{'not computed' if est is None else f'{est:.4f}'} |", "",
          f"- Total model calls (live): {tot['calls']}; answered from the disk cache: {tot['hits']}.",
          f"- Total tokens: {all_tokens}; average per request: {all_tokens / n:.0f}.",
          f"- Estimated total cost: {'not computed (prices not filled in code/pricing.json)' if est is None else f'${est:.4f}'}; "
          f"per request: {'not computed' if est is None else f'${est / n:.6f}'}.",
          f"- Actual amount billed: {pricing.get('actual_billed_usd', 'not recorded')} (free-tier key).",
          f"- Failed attempts retried (rate limits and server errors): {dict(failed) or 'none'}."]
    if tot["hits"]:
        L.append(f"- Note: {tot['hits']} answers came from the cache, so the live token counts above are lower than a "
                 "fully fresh run would use. The final run should start with an empty cache.")
    if pricing.get("source"):
        L.append(f"- Price source: {pricing['source']}")
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()