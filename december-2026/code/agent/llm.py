"""Thin Gemini client used by every model call in the agent.

- JSON output (response_mime_type), parsed and returned as Python objects
- a rate-limited model goes on cooldown and the next model in the chain is tried immediately
- non-HTTP errors are recorded with their text and a model is abandoned for the call after 3 of them
- disk cache keyed on the full request, so a rerun resumes instead of paying again
- usage ledger (one JSON line per attempt) that feeds the usage report
The key is read from GEMINI_API_KEY and is never logged or written anywhere (error text is redacted).
The final scored run must start with an empty cache (delete the cache folder) so every call is live and counted.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import threading
import time
from collections import Counter
from datetime import datetime, timezone

from google import genai
from google.genai import types

from . import config

# Model chains, best first. Chosen from tools/probe_gemini.py results on 2026-12-12.
CHAINS = {
    "fast": ["gemini-3.5-flash-lite", "gemini-3.1-flash-lite", "gemini-3.6-flash"],
    "strong": ["gemini-3.6-flash", "gemini-3.5-flash-lite", "gemini-3.1-flash-lite"],
}
LIMIT_CODES = {429, 503}
SERVER_CODES = {500, 502, 504}
MAX_WAIT_SECONDS = 600
MAX_ATTEMPTS = 30
MAX_BAD_JSON_PER_MODEL = 2
MAX_OTHER_ERRORS_PER_MODEL = 3

_client = None
_state_lock = threading.Lock()
_ledger_lock = threading.Lock()
_dead_models = set()
_cooldown = {}   # model -> epoch seconds until which it is skipped
_strikes = Counter()


class LLMError(RuntimeError):
    pass


def redact(text):
    text = re.sub(r"AQ\.[\w\-]+|AIza[\w\-]+", "[redacted-key]", str(text))
    key = os.environ.get("GEMINI_API_KEY")
    return text.replace(key, "[redacted-key]") if key else text


def client():
    global _client
    with _state_lock:
        if _client is None:
            key = os.environ.get("GEMINI_API_KEY")
            if not key:
                raise LLMError("Set GEMINI_API_KEY in this terminal first.")
            try:
                _client = genai.Client(api_key=key, http_options=types.HttpOptions(timeout=120000))
            except Exception:
                _client = genai.Client(api_key=key)
        return _client


def run_id():
    return os.environ.get("RUN_ID", "dev")


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def write_ledger(entry):
    config.LEDGER_DIR.mkdir(parents=True, exist_ok=True)
    line = json.dumps(entry, ensure_ascii=False)
    with _ledger_lock:
        with open(config.LEDGER_DIR / f"{run_id()}.jsonl", "a", encoding="utf-8") as f:
            f.write(line + "\n")


def cache_key(tier, system, prompt, images):
    h = hashlib.sha256()
    for piece in (tier, system or "", prompt):
        h.update(piece.encode("utf-8"))
        h.update(b"\x00")
    for data, mime in images:
        h.update(mime.encode("utf-8"))
        h.update(hashlib.sha256(data).digest())
    return h.hexdigest()


def parse_json(text):
    t = (text or "").strip()
    if t.startswith("```"):
        t = t.strip("`")
        if t.lower().startswith("json"):
            t = t[4:]
    return json.loads(t.strip())


def retry_delay(error_text):
    """Seconds the API asks us to wait, if the error says so."""
    m = re.search(r"retry(?:Delay|[ _]in)?\D{0,12}(\d+(?:\.\d+)?)\s*s", error_text, re.I)
    return min(float(m.group(1)) + 1.0, 90.0) if m else None


def put_on_cooldown(model, code, error_text):
    with _state_lock:
        _strikes[model] += 1
        delay = retry_delay(error_text)
        if delay is None:
            base = 15.0 if code == 429 else 8.0
            delay = min(60.0, base * (2 ** (_strikes[model] - 1)))
        _cooldown[model] = time.time() + delay
    return delay


def ask_json(prompt, *, tier="fast", system=None, images=(), purpose="", case_id=None,
             use_cache=True, temperature=0.0):
    """Send one prompt, return the parsed JSON answer.

    temperature 0 does not make answers reproducible; the disk cache does.
    images: iterable of (bytes, mime_type).
    """
    images = list(images)
    key = cache_key(tier, system, prompt, images)
    path = config.CACHE_DIR / f"{key}.json"

    if use_cache and path.exists():
        try:
            hit = json.loads(path.read_text(encoding="utf-8"))
            write_ledger({**hit["usage_entry"], "cache_hit": True, "ts": now(), "run_id": run_id(),
                          "case_id": case_id, "purpose": purpose})
            return hit["result"]
        except Exception:
            pass  # unreadable cache entry: fall through to a live call

    client()  # fail immediately and loudly if the key is missing
    contents = [types.Part.from_bytes(data=d, mime_type=m) for d, m in images] + [prompt]
    gen_config = types.GenerateContentConfig(response_mime_type="application/json",
                                             temperature=temperature, system_instruction=system)
    deadline = time.time() + MAX_WAIT_SECONDS
    bad_json, other_errors, skip = Counter(), Counter(), set()
    last_error = "no model tried"
    attempts = 0

    def log_failure(model, code, start, **extra):
        write_ledger({"ts": now(), "run_id": run_id(), "ok": False, "model": model, "error_code": code,
                      "purpose": purpose, "case_id": case_id, "seconds": round(time.time() - start, 2), **extra})

    while time.time() < deadline and attempts < MAX_ATTEMPTS:
        now_t = time.time()
        live = [m for m in CHAINS[tier] if m not in _dead_models and m not in skip
                and bad_json[m] < MAX_BAD_JSON_PER_MODEL]
        if not live:
            break
        ready = [m for m in live if _cooldown.get(m, 0) <= now_t]
        if not ready:
            wait = min(_cooldown.get(m, 0) for m in live) - now_t
            time.sleep(max(0.5, min(wait, 60)))
            continue

        model = ready[0]
        attempts += 1
        start = time.time()
        try:
            resp = client().models.generate_content(model=model, contents=contents, config=gen_config)
            result = parse_json(resp.text)
        except json.JSONDecodeError as e:
            bad_json[model] += 1
            last_error = f"bad JSON from {model}: {str(e)[:80]}"
            log_failure(model, "bad_json", start)
            continue
        except Exception as e:
            code = getattr(e, "code", None)
            text = redact(str(e))
            last_error = f"{type(e).__name__} from {model}: {text[:160]}"
            if code == 404:
                _dead_models.add(model)
                log_failure(model, code, start, error_text=text[:300])
            elif code in LIMIT_CODES or code in SERVER_CODES:
                delay = put_on_cooldown(model, code, text)
                log_failure(model, code, start, cooldown_seconds=round(delay, 1), error_text=text[:300])
            elif code is None:
                other_errors[model] += 1
                log_failure(model, "network_or_other", start, error_type=type(e).__name__, error_text=text[:300])
                if other_errors[model] >= MAX_OTHER_ERRORS_PER_MODEL:
                    skip.add(model)
                else:
                    time.sleep(2.0)
            else:
                log_failure(model, code, start, error_text=text[:300])
                raise LLMError(f"request rejected ({code}) for {purpose or 'call'}: {text[:200]}")
            continue

        with _state_lock:
            _strikes[model] = 0
        u = resp.usage_metadata
        entry = {"ts": now(), "run_id": run_id(), "ok": True, "cache_hit": False,
                 "case_id": case_id, "purpose": purpose, "tier": tier, "model": model,
                 "input_tokens": getattr(u, "prompt_token_count", None) or 0,
                 "output_tokens": getattr(u, "candidates_token_count", None) or 0,
                 "thought_tokens": getattr(u, "thoughts_token_count", None) or 0,
                 "seconds": round(time.time() - start, 2), "attempt": attempts, "images": len(images)}
        write_ledger(entry)
        if use_cache:
            config.CACHE_DIR.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps({"result": result, "usage_entry": entry}, ensure_ascii=False),
                            encoding="utf-8")
        return result

    raise LLMError(f"all models failed for {purpose or 'call'}: {last_error}")


def ledger_summary(run=None):
    path = config.LEDGER_DIR / f"{run or run_id()}.jsonl"
    rows = []
    if path.exists():
        rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    models, codes = {}, Counter()
    for r in rows:
        if r.get("ok", True) is False:
            codes[str(r.get("error_code"))] += 1
            continue
        m = models.setdefault(r["model"], {"calls": 0, "cache_hits": 0, "input_tokens": 0,
                                           "output_tokens": 0, "thought_tokens": 0, "seconds": 0.0})
        if r.get("cache_hit"):
            m["cache_hits"] += 1
        else:
            m["calls"] += 1
            m["input_tokens"] += r.get("input_tokens", 0)
            m["output_tokens"] += r.get("output_tokens", 0)
            m["thought_tokens"] += r.get("thought_tokens", 0)
            m["seconds"] = round(m["seconds"] + r.get("seconds", 0), 1)
    return {"models": models, "failed_attempts_by_code": dict(codes)}