"""Sustained throughput test for the model client. Tiny prompts, so it costs almost nothing.
Run:  python code/tools/test_llm.py      (GEMINI_API_KEY must be set in this terminal)
"""
import concurrent.futures as cf
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
os.environ["RUN_ID"] = "llm_test"
from agent import llm  # noqa: E402


def one(i, tag):
    start = time.time()
    try:
        r = llm.ask_json(f'Return JSON with keys "n" and "double". n is {i} and double is n times 2. Tag {tag}.',
                         tier="fast", purpose="llm_test", use_cache=False)
        ok = isinstance(r, dict) and r.get("double") == i * 2
        return ok, time.time() - start, None
    except Exception as e:
        return False, time.time() - start, f"{type(e).__name__}: {str(e)[:150]}"


def report(label, results, wall):
    oks = sum(1 for ok, _, _ in results if ok)
    times = sorted(t for _, t, _ in results)
    errors = [e for _, _, e in results if e]
    print(f"{label}: {oks}/{len(results)} correct, wall {wall:.1f}s, "
          f"median call {times[len(times) // 2]:.1f}s, slowest {times[-1]:.1f}s")
    if errors:
        print("   errors:", errors[:3])


def main():
    start = time.time()
    seq = [one(i, "seq") for i in range(20)]
    report("sequential x20", seq, time.time() - start)

    start = time.time()
    with cf.ThreadPoolExecutor(max_workers=4) as pool:
        par = list(pool.map(lambda i: one(i, "par"), range(40)))
    report("4 threads x40", par, time.time() - start)

    prompt = 'Return JSON {"hello": "world"}'
    t = time.time()
    llm.ask_json(prompt, tier="fast", purpose="cache_test")
    first = time.time() - t
    t = time.time()
    llm.ask_json(prompt, tier="fast", purpose="cache_test")
    print(f"cache: first call {first:.1f}s, repeat {time.time() - t:.3f}s")

    print("ledger:", llm.ledger_summary())


if __name__ == "__main__":
    main()