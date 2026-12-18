"""Read the terms a question or a visible limit note states, then verify every one in code.

The model only extracts. Each extracted term must carry an exact quote; the code checks that
  - the quote really appears in the question or in a limit note visible at the cutoff,
  - the stated number appears in the quote,
  - the ad id appears in the quote (question) or is the note's own ad (limit note).
A term that fails any check is dropped and recorded in _rejected. Nothing is calculated by the model.
"""
from __future__ import annotations

import re

from . import llm

SYSTEM = ("You read marketing budget requests and extract only terms that the text states explicitly. "
          "You never calculate, never choose ads and never guess. If something is not stated, leave it out. "
          "Return JSON only.")

NUM = re.compile(r"\d+(?:,\d{3})*(?:\.\d+)?")
BLOCK_WORDS = ("partial", "complete block", "full-budget", "full budget", "at most one block",
               "one reservation", "one booking")


def norm(s):
    s = (s or "").replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')
    return re.sub(r"\s+", " ", s).strip().lower()


def numbers_in(text):
    return [float(x.replace(",", "")) for x in NUM.findall(text or "")]


def sources_for(case):
    sources = {"question": case["request"]["question"]}
    note_ad = {}
    for p in case["pairs"].values():
        for r in p["visible_limit_rows"]:
            sources[r["limit_id"]] = r["reason"]
            note_ad[r["limit_id"]] = r["ad_id"]
    return sources, note_ad


def build_prompt(case, sources, note_ad):
    req = case["request"]
    ads = sorted({p["ad_id"] for p in case["pairs"].values() if p["ad_source"] == "campaign"})
    notes = []
    for p in case["pairs"].values():
        for r in p["visible_limit_rows"]:
            notes.append({"id": r["limit_id"], "ad_id": r["ad_id"], "effective_on": r["effective_on"], "text": r["reason"]})
    notes = sorted({n["id"]: n for n in notes}.values(), key=lambda n: n["id"])[:30]
    note_lines = "\n".join(f'- {n["id"]} (ad {n["ad_id"]}, effective {n["effective_on"]}): {n["text"]}' for n in notes) or "(none)"
    return f"""Request question:
\"\"\"{req['question']}\"\"\"

Request fields: objective={req['objective']}; success_event={req['success_event']}; budget_usd={req['budget_usd']}; evidence cutoff={req['as_of']}
Client ads in this case: {', '.join(ads)}
Limit notes visible at the cutoff:
{note_lines}

Extract two things.
1. unit_values: a list of objects {{"ad_id": ..., "value": number, "quote": "...", "source": "question" or a note id}}.
   Add an entry only when the question or a limit note states the contribution or value, in dollars per qualifying unit or order, for that ad.
   "value" is the dollar amount exactly as written, before any per-order incentive. "quote" must be copied word for word from that source and contain the number. Do not include prices of blocks or reservations, and do not include budget caps.
2. single_block: {{"value": true or false, "quote": "..."}}. True only when the question says the client may book at most one complete block or reservation at its signed amount, with no partial blocks, or that reservations are full-budget alternatives. Copy the quote word for word. Otherwise value is false and quote is "".

Return JSON: {{"unit_values": [...], "single_block": {{"value": false, "quote": ""}}}}"""


def verify(case, raw, sources, note_ad):
    ads = {p["ad_id"] for p in case["pairs"].values() if p["ad_source"] == "campaign"}
    cid = case["request"]["case_id"]
    terms = {"unit_value": {}, "single_block": False}
    evidence, rejected, seen = [], [], {}

    for u in (raw or {}).get("unit_values") or []:
        try:
            ad, val, quote = u["ad_id"], float(u["value"]), str(u["quote"])
            src = u.get("source") or "question"
        except Exception:
            rejected.append({"item": str(u)[:120], "why": "malformed"})
            continue
        text = sources.get(src)
        if ad not in ads:
            why = "ad not in this case"
        elif text is None:
            why = "unknown source"
        elif norm(quote) not in norm(text):
            why = "quote not found in source"
        elif not any(abs(n - val) < 1e-9 for n in numbers_in(quote)):
            why = "number not in quote"
        elif src == "question" and ad not in quote:
            why = "ad id not in quote"
        elif src != "question" and note_ad.get(src) != ad:
            why = "note belongs to another ad"
        else:
            why = None
        if why:
            rejected.append({"ad_id": ad, "value": val, "why": why})
            continue
        if ad in seen and abs(seen[ad] - val) > 1e-9:
            terms["unit_value"].pop(ad, None)
            rejected.append({"ad_id": ad, "value": val, "why": "conflicting values, dropped"})
            continue
        seen[ad] = val
        terms["unit_value"][ad] = val
        evidence.append({"source_id": cid if src == "question" else src, "ad_id": ad, "value": val,
                         "detail": f"Contribution per qualifying unit for {ad} stated as ${val:g}: \"{quote[:160]}\""})

    sb = (raw or {}).get("single_block") or {}
    if sb.get("value") is True:
        quote = str(sb.get("quote") or "")
        q = norm(quote)
        if quote and q in norm(sources["question"]) and any(w in q for w in BLOCK_WORDS):
            terms["single_block"] = True
            evidence.append({"source_id": cid, "ad_id": None, "value": True,
                             "detail": f"Booking rule stated in the request: \"{quote[:160]}\""})
        else:
            rejected.append({"item": "single_block", "why": "quote missing or not about complete blocks"})

    terms["_evidence"] = evidence
    terms["_rejected"] = rejected
    return terms


def extract_terms(case, use_model=True):
    """Returns (terms, info). On any model failure the terms are empty and the failure is recorded."""
    empty = {"unit_value": {}, "single_block": False, "_evidence": [], "_rejected": []}
    if not use_model:
        return empty, {"mode": "none"}
    sources, note_ad = sources_for(case)
    prompt = build_prompt(case, sources, note_ad)
    try:
        raw = llm.ask_json(prompt, tier="fast", system=SYSTEM, purpose="terms",
                           case_id=case["request"]["case_id"])
    except llm.LLMError as e:
        return empty, {"error": str(e)[:200]}
    return verify(case, raw if isinstance(raw, dict) else {}, sources, note_ad), {"mode": "model", "raw": raw}