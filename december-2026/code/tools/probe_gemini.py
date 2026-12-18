"""Probe which Gemini models the free key can use, how fast they answer, and where rate limits start.
Writes probe_result.txt. Never prints the key."""
import glob
import os
import sys
import time

from google import genai
from google.genai import types

key = os.environ.get("GEMINI_API_KEY")
if not key:
    sys.exit("Set GEMINI_API_KEY in this terminal first.")
client = genai.Client(api_key=key)
out = open("probe_result.txt", "w", encoding="utf-8")


def log(text=""):
    print(text)
    out.write(text + "\n")


def call(model, contents, config=None):
    start = time.time()
    try:
        resp = client.models.generate_content(model=model, contents=contents, config=config)
        usage = resp.usage_metadata
        return {"ok": True, "secs": round(time.time() - start, 1),
                "in": getattr(usage, "prompt_token_count", None),
                "out": getattr(usage, "candidates_token_count", None),
                "text": (resp.text or "")[:80].replace("\n", " ")}
    except Exception as e:
        return {"ok": False, "secs": round(time.time() - start, 1), "err": f"{type(e).__name__}: {str(e)[:200]}"}


names = []
for m in client.models.list():
    actions = getattr(m, "supported_actions", None)
    if "gemini" in m.name and (not actions or "generateContent" in actions):
        names.append(m.name.replace("models/", ""))
log(f"{len(names)} gemini models listed:")
log(", ".join(sorted(names)))

candidates = [n for n in sorted(names) if "flash" in n and not any(x in n for x in ("image", "tts", "live", "audio", "embedding"))][:8]
log("\n== one tiny call per candidate ==")
good = []
for name in candidates:
    r = call(name, "Reply with the single word: ready")
    log(f"{name}: {r}")
    if r["ok"]:
        good.append(name)
    time.sleep(1)

if good:
    best = good[0]
    log(f"\n== JSON mode + 8 rapid calls on {best} ==")
    cfg = types.GenerateContentConfig(response_mime_type="application/json", temperature=0)
    t0, ok, fail = time.time(), 0, []
    for i in range(8):
        r = call(best, 'Return JSON {"n": %d}' % i, cfg)
        ok += r["ok"]
        if not r["ok"]:
            fail.append(r["err"])
    log(f"8 calls in {round(time.time() - t0, 1)}s: {ok} ok; failures: {fail[:2]}")

    imgs = glob.glob("dataset/media/**/*.jpg", recursive=True)[:1]
    if imgs:
        data = open(imgs[0], "rb").read()
        r = call(best, [types.Part.from_bytes(data=data, mime_type="image/jpeg"), "Describe this ad image in one sentence."])
        log(f"\n== image test ({os.path.basename(imgs[0])}, {len(data) // 1024} KB) ==\n{r}")

vids = glob.glob("dataset/media/**/*.mp4", recursive=True)
if vids:
    sizes = sorted(os.path.getsize(v) for v in vids)
    log(f"\n{len(vids)} mp4 files; sizes KB min/median/max: {sizes[0] // 1024}/{sizes[len(sizes) // 2] // 1024}/{sizes[-1] // 1024}")
out.close()