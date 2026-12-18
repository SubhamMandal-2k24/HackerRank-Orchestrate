"""One call per model with the raw error printed, plus a summary of the last test ledger.
Run:  python code/tools/diag_quota.py      (GEMINI_API_KEY must be set in this terminal)
"""
import json
import os
import sys
import time
from collections import Counter
from pathlib import Path

from google import genai

key = os.environ.get("GEMINI_API_KEY")
if not key:
    sys.exit("Set GEMINI_API_KEY in this terminal first.")
client = genai.Client(api_key=key)

for model in ["gemini-3.5-flash-lite", "gemini-3.1-flash-lite", "gemini-3.6-flash"]:
    start = time.time()
    try:
        r = client.models.generate_content(model=model, contents="Reply with the word: ready")
        print(f"{model}: OK in {time.time() - start:.1f}s -> {(r.text or '')[:30]!r}")
    except Exception as e:
        print(f"{model}: {type(e).__name__} code={getattr(e, 'code', None)} status={getattr(e, 'status', None)}")
        print("   message:", str(e)[:900].replace("\n", " "))

ledger = Path("code/evaluation/ledger/llm_test.jsonl")
if ledger.exists():
    rows = [json.loads(line) for line in ledger.read_text(encoding="utf-8").splitlines() if line.strip()]
    fails = [r for r in rows if r.get("ok") is False]
    print(f"\nledger: {len(rows)} rows, {len(fails)} failed attempts")
    print("failures by model and code:", dict(Counter((r.get("model"), r.get("error_code")) for r in fails)))
    cools = sorted(r["cooldown_seconds"] for r in fails if r.get("cooldown_seconds"))
    if cools:
        print("cooldown seconds: min", cools[0], "median", cools[len(cools) // 2], "max", cools[-1])