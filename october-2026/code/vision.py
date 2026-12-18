"""Evidence that is not plain text: PDF documents and screenshots.

* PDFs have a text layer, read with `pypdf` (pure Python).
* Screenshots are read with OCR (Tesseract).  OCR output is noisy ("outiook.com", "data_flow.1121"),
  so resource ids are matched loosely and emails are matched to the known identity emails by
  similarity before being trusted.  The OCR text of every screenshot is kept in
  `code/cache/ocr_cache.json`, so the run does not need Tesseract installed.  Rebuild the cache with
  `python code/vision.py --build` (needs the `tesseract` program).

Both produce ordinary Obs records, so everything downstream treats them like any other evidence.
Nothing here knows about a particular file: ids and people are found in whatever text comes out.
"""
from __future__ import annotations

import difflib
import json
import re
import shutil
import subprocess
from pathlib import Path

from data import norm_email
from evidence import Obs, classify, subjects_of

CACHE = Path(__file__).resolve().parent / "cache" / "ocr_cache.json"
RID = re.compile(r"\b(account|search|support|analytics|audit_record|backup|export|data_flow|tombstone|legal|marketing)[_.\- ]?(\d{3,5})\b", re.I)
EMAIL = re.compile(r"[A-Za-z0-9._%+\-]+[@©][A-Za-z0-9.\-]+\.[A-Za-z]{2,}")
USER = re.compile(r"\buser_\d+\b")


def _load_cache() -> dict:
    return json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}


def ocr(path: Path, key: str, cache: dict) -> str | None:
    if key in cache:
        return cache[key]
    if shutil.which("tesseract") is None:
        return None
    text = subprocess.run(["tesseract", str(path), "-", "--psm", "6"], capture_output=True, text=True).stdout
    cache[key] = text
    return text


def build_cache(ds) -> int:
    cache = _load_cache()
    n = 0
    for row in ds.evidence:
        if row["file_path"].lower().endswith(".png"):
            cache.pop(row["file_path"], None)
            if ocr(ds.dataset_dir / row["file_path"], row["file_path"], cache) is not None:
                n += 1
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    CACHE.write_text(json.dumps(cache, indent=1, ensure_ascii=False), encoding="utf-8")
    return n


def _people_in(line: str, known: dict) -> set:
    """User ids of the people a line mentions (by user id, or by a fuzzy-matched email)."""
    found = set(USER.findall(line))
    for raw in EMAIL.findall(line):
        e = norm_email(raw.replace("©", "@"))
        best = difflib.get_close_matches(e, list(known), n=1, cutoff=0.85)
        if best:
            found.add(known[best[0]]["user_id"])
    return found


def catalog_from_activity(activity: list) -> dict:
    """The data catalog writes LINK_RESOURCE_IDENTITY events that name a record's owner outright
    ("Data catalog linked X to <email> and <user id>").  Returns resource id -> identifiers."""
    out = {}
    for a in activity:
        if a["event_type"] == "LINK_RESOURCE_IDENTITY":
            subs = {norm_email(e) for e in re.findall(r"[\w.+\-]+@[\w.\-]+\.\w+", a["details"])} | set(USER.findall(a["details"]))
            if subs:
                out[a["resource_id"]] = frozenset(subs)
    return out


def _state(rtype: str, page: str) -> str:
    low = page.lower()
    if rtype == "DATA_FLOW":
        if any(w in low for w in ("paused", "disabled", "stopped")):
            return "DISABLED"
        return "ACTIVE"
    if rtype == "BACKUP_ARCHIVE":
        return "BLOCKED" if "blocked" in low else "ACTIVE"
    if rtype in ("ANALYTICS_PROFILE", "SUPPORT_MESSAGE"):
        return "IDENTIFIABLE"
    return "FOUND"


def _observations(text: str, file_id: str, captured_at: str, known: dict, by_user: dict, catalog: dict) -> list:
    lines = text.splitlines()
    page_people = _people_in(text, known)
    all_ids = {f"{a.lower()}_{b}" for a, b in RID.findall(text)}
    single_record_page = len(all_ids) == 1          # a detail view of one record, not a table of many
    out = {}
    for line in lines:
        ids = {f"{a.lower()}_{b}" for a, b in RID.findall(line)}
        if not ids:
            continue
        people = _people_in(line, known)
        if not people and single_record_page and len(page_people) == 1 and not EMAIL.search(line):
            people = page_people                    # table rows are only trusted when the row names the person
        if not people:
            continue
        for rid in ids:
            system, rtype = classify(rid)
            if rtype is None:
                continue
            subs = set()
            for uid in people:
                row = by_user.get(uid)
                if row:
                    subs |= {norm_email(row["email"]), uid}
            out[rid] = Obs(file_id, captured_at, system, rid, rtype, _state(rtype, text), frozenset(subs), {"ocr": line[:120]})
    for rid in all_ids:                              # the catalog is authoritative where OCR could not pair a row
        if rid in catalog:
            system, rtype = classify(rid)
            if rtype is not None:
                out[rid] = Obs(file_id, captured_at, system, rid, rtype, _state(rtype, text), catalog[rid], {"catalog": rid})
    return list(out.values())


def parse_image(path: Path, file_id: str, captured_at: str, rel_path: str, known: dict, by_user: dict, cache: dict,
                catalog: dict | None = None):
    text = ocr(path, rel_path, cache)
    return (_observations(text, file_id, captured_at, known, by_user, catalog or {}) if text else []), []


def parse_pdf(path: Path, file_id: str, captured_at: str):
    from pypdf import PdfReader                       # optional dependency: skipped if missing
    text = "\n".join((p.extract_text() or "") for p in PdfReader(str(path)).pages)
    subs = subjects_of(text)
    obs = []
    for a, b in sorted({(a.lower(), b) for a, b in RID.findall(text)}):
        rid = f"{a}_{b}"
        system, rtype = classify(rid)
        if rtype:
            obs.append(Obs(file_id, captured_at, system, rid, rtype, "FOUND", subs, {"pdf": path.name}))
    return obs, []


if __name__ == "__main__":
    import sys
    from data import load_dataset
    if "--build" in sys.argv:
        print("OCR cached for", build_cache(load_dataset()), "screenshots ->", CACHE)