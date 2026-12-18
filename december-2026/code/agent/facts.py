"""Facts layer: load the records for one case and compute metrics as of the cutoff.

No model calls here. Every number the agent states should come from this module.
Rules below are hypotheses checked against the worked sample plans (see tools/check_facts.py).
"""
from __future__ import annotations

import csv
import re
import sqlite3
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

from . import config

DATASET = config.dataset_dir()

REQUEST_FILES = ["sample_marketing_requests.csv", "marketing_requests.csv"]
STATUS_WORST_FIRST = ["unavailable", "pending", "partial_window", "confirmed"]

# Stopgap: outcome rows whose definition marks them as dashboards or placeholders never count as the
# signed outcome. To be replaced by a cached model classification of the distinct definition texts.
DASHBOARD_MARKERS = ("dashboard", "placeholder", "operational")


def query(db, sql, args=()):
    conn = sqlite3.connect(str(DATASET / db))
    conn.row_factory = sqlite3.Row
    try:
        return [dict(r) for r in conn.execute(sql, args)]
    finally:
        conn.close()


def marks(values):
    return ",".join("?" * len(values))


def num_id(text):
    m = re.search(r"(\d+)$", text or "")
    return int(m.group(1)) if m else 0


@lru_cache(maxsize=None)
def load_requests(filename):
    with open(DATASET / filename, encoding="utf-8", newline="") as f:
        return tuple(csv.DictReader(f))


def get_request(case_id, filename=None):
    for name in ([filename] if filename else REQUEST_FILES):
        for row in load_requests(name):
            if row["case_id"] == case_id:
                return dict(row)
    raise KeyError(f"{case_id} not found")


def get_brief(campaign_id):
    pattern = re.compile(r"Campaign ID\*\*\s*`" + re.escape(campaign_id) + r"`")
    for path in sorted((DATASET / "campaign_briefs").glob("*.md")):
        text = path.read_text(encoding="utf-8")
        if pattern.search(text):
            return {"file": path.name, "text": text}
    return None


def definition_role(text):
    """'dashboard' for operational exports and placeholders, otherwise 'other'."""
    low = (text or "").lower()
    return "dashboard" if any(m in low for m in DASHBOARD_MARKERS) else "other"


def latest_visible(rows, as_of):
    """Newest row reported on or before the cutoff, plus how many rows are hidden by the cutoff."""
    visible = [r for r in rows if r.get("reported_on") and r["reported_on"] <= as_of]
    hidden = len(rows) - len(visible)
    if not visible:
        return None, hidden
    best = max(visible, key=lambda r: (r["reported_on"], num_id(r.get("report_id", ""))))
    return best, hidden


def value_status(value, settles_on, definition, as_of):
    if value is None:
        return "pending"
    if definition and "still open" in definition.lower():
        return "pending"
    if settles_on and settles_on > as_of:
        return "partial_window"
    return "confirmed"


def worst_status(statuses):
    for s in STATUS_WORST_FIRST:
        if s in statuses:
            return s
    return "unavailable"


def check_limit(rate, operator, limit):
    if rate is None or limit in (None, ""):
        return None
    limit = float(limit)
    rate = round(rate, 9)
    if operator == "<=":
        return rate <= limit
    if operator == ">=":
        return rate >= limit
    if operator == "<":
        return rate < limit
    if operator == ">":
        return rate > limit
    return None


def delivery_outcome(rows, event, as_of):
    """Latest visible signed/plain row for the event. Dashboard rows are skipped, never counted."""
    event_rows = [r for r in rows if r["event"] == event]
    usable = [r for r in event_rows if definition_role(r["measurement_definition"]) != "dashboard"]
    dashboards = [r for r in event_rows if definition_role(r["measurement_definition"]) == "dashboard"]
    skipped = sum(1 for r in dashboards if r["reported_on"] <= as_of)
    row, hidden = latest_visible(usable, as_of)
    if row is None:
        return {"count": None, "status": "pending" if skipped else "unavailable", "reported_on": None,
                "report_id": None, "settles_on": None, "definition": None, "hidden": hidden,
                "skipped_dashboard": skipped}
    return {"count": row["count"],
            "status": value_status(row["count"], row["settles_on"], row["measurement_definition"], as_of),
            "reported_on": row["reported_on"], "report_id": row["report_id"],
            "settles_on": row["settles_on"], "definition": row["measurement_definition"],
            "hidden": hidden, "skipped_dashboard": skipped}


def delivery_secondary(rows, metric, as_of):
    row, hidden = latest_visible([r for r in rows if r["metric"] == metric], as_of)
    if row is None:
        return {"num": None, "den": None, "status": "unavailable", "reported_on": None,
                "report_id": None, "window": None, "hidden": hidden}
    return {"num": row["numerator"], "den": row["denominator"],
            "status": value_status(row["numerator"], row["settles_on"], None, as_of),
            "reported_on": row["reported_on"], "report_id": row["report_id"],
            "window": row["window_days"], "hidden": hidden}


def build_case(req):
    case_id, as_of = req["case_id"], req["as_of"]
    scopes = query("case_scopes.sqlite", "SELECT * FROM case_scopes WHERE case_id=?", (case_id,))
    scope_by_id = {s["scope_id"]: s for s in scopes}
    scope_ids = list(scope_by_id)

    deliveries, limit_rows = [], []
    if scope_ids:
        deliveries = query("delivery_report.sqlite",
                           f"SELECT * FROM delivery_report WHERE scope_id IN ({marks(scope_ids)})", scope_ids)
        limit_rows = query("ad_limits.sqlite",
                           f"SELECT * FROM ad_limits WHERE scope_id IN ({marks(scope_ids)})", scope_ids)
    delivery_ids = [d["delivery_id"] for d in deliveries]
    ad_ids = sorted({d["ad_id"] for d in deliveries})

    ads = {}
    if ad_ids:
        ads = {a["ad_id"]: a for a in query("ads.sqlite",
               f"SELECT * FROM ads WHERE ad_id IN ({marks(ad_ids)})", ad_ids)}

    outcomes_by_d, secondary_by_d = defaultdict(list), defaultdict(list)
    ab_rows, video_rows = [], []
    if delivery_ids:
        for r in query("outcome_reports.sqlite",
                       f"SELECT * FROM outcome_reports WHERE delivery_id IN ({marks(delivery_ids)})", delivery_ids):
            outcomes_by_d[r["delivery_id"]].append(r)
        for r in query("secondary_reports.sqlite",
                       f"SELECT * FROM secondary_reports WHERE delivery_id IN ({marks(delivery_ids)})", delivery_ids):
            secondary_by_d[r["delivery_id"]].append(r)
        ab_rows = query("ab_tests.sqlite",
                        f"SELECT * FROM ab_tests WHERE delivery_id IN ({marks(delivery_ids)})", delivery_ids)
        video_rows = query("video_segment_metrics.sqlite",
                           f"SELECT * FROM video_segment_metrics WHERE delivery_id IN ({marks(delivery_ids)})",
                           delivery_ids)

    limits_by_pair = defaultdict(list)
    for r in limit_rows:
        limits_by_pair[(r["ad_id"], r["scope_id"])].append(r)

    groups = defaultdict(list)
    for d in deliveries:
        groups[(d["ad_id"], d["scope_id"])].append(d)

    pairs = {}
    for (ad_id, scope_id), dels in groups.items():
        scope = scope_by_id[scope_id]
        outs = [delivery_outcome(outcomes_by_d[d["delivery_id"]], req["success_event"], as_of) for d in dels]
        secs = [delivery_secondary(secondary_by_d[d["delivery_id"]], req["secondary_metric"], as_of) for d in dels]

        spend = round(sum(d["spend_usd"] or 0 for d in dels), 2)
        out_counts = [o["count"] for o in outs]
        outcomes = sum(out_counts) if all(c is not None for c in out_counts) else None
        out_status = worst_status([o["status"] for o in outs])
        cost = round(spend / outcomes, 4) if outcomes else None

        nums = [s["num"] for s in secs]
        dens = [s["den"] for s in secs]
        sec_status = worst_status([s["status"] for s in secs])
        if all(n is not None for n in nums) and all(x for x in dens):
            sec_rate = sum(nums) / sum(dens) * 100
        else:
            sec_rate = None
        meets = check_limit(sec_rate, req["secondary_operator"], req["secondary_limit_pct"])

        lim_visible = [r for r in limits_by_pair.get((ad_id, scope_id), [])
                       if r["effective_on"] <= as_of and r["reported_on"] <= as_of]
        lim_hidden = len(limits_by_pair.get((ad_id, scope_id), [])) - len(lim_visible)
        ad_limit = max(lim_visible, key=lambda r: (r["effective_on"], r["reported_on"], num_id(r["limit_id"]))) \
            if lim_visible else None
        ad_cap = ad_limit["max_spend_usd"] if ad_limit else None
        caps = [c for c in (scope["max_spend_usd"], ad_cap) if c is not None]

        pairs[(ad_id, scope_id)] = {
            "ad_id": ad_id, "scope_id": scope_id,
            "ad_source": (ads.get(ad_id) or {}).get("ad_source"),
            "delivery_ids": [d["delivery_id"] for d in dels],
            "spend": spend,
            "impressions": sum(d["impressions"] or 0 for d in dels),
            "clicks": sum(d["clicks"] or 0 for d in dels),
            "outcomes": outcomes, "outcome_status": out_status,
            "outcome_detail": outs,
            "cost_per_outcome": cost,
            "sec_num": sum(nums) if all(n is not None for n in nums) else None,
            "sec_den": sum(x for x in dens if x) if any(dens) else None,
            "sec_rate_pct": round(sec_rate, 2) if sec_rate is not None else None,
            "sec_status": sec_status, "sec_detail": secs,
            "sec_window": secs[0]["window"] if secs else None,
            "meets_limit": meets,
            "scope_eligible": bool(scope["eligible"]),
            "scope_cap": scope["max_spend_usd"],
            "ad_cap": ad_cap, "ad_limit_row": ad_limit,
            "visible_limit_rows": lim_visible,
            "cap": min(caps) if caps else None,
            "hidden_outcome_rows": sum(o["hidden"] for o in outs),
            "hidden_secondary_rows": sum(s["hidden"] for s in secs),
            "hidden_limit_rows": lim_hidden,
            "dashboard_rows_skipped": sum(o["skipped_dashboard"] for o in outs),
        }

    return {"request": req, "brief": get_brief(req["campaign_id"]), "scopes": scope_by_id,
            "pairs": pairs, "ads": ads, "ab": ab_rows, "video": video_rows}