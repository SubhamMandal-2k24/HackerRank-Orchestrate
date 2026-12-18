"""Dump every record linked to one case into a text file, for inspection."""
import csv
import glob
import os
import sqlite3
import sys

D = "dataset"


def query(db, sql, args=()):
    conn = sqlite3.connect(os.path.join(D, db))
    conn.row_factory = sqlite3.Row
    rows = [dict(r) for r in conn.execute(sql, args)]
    conn.close()
    return rows


def in_clause(values):
    return ",".join("?" * len(values))


def csv_row(filename, case_id):
    path = os.path.join(D, filename)
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            if row["case_id"] == case_id:
                return row
    return None


def show_rows(out, title, rows):
    out.write(f"\n### {title} ({len(rows)})\n")
    for r in rows:
        out.write(" | ".join(f"{k}={v}" for k, v in r.items()) + "\n")


def show_row(out, title, row):
    out.write(f"\n### {title}\n")
    if row is None:
        out.write("(not found)\n")
        return
    for k, v in row.items():
        out.write(f"{k}: {v}\n")


def find_brief(campaign_id):
    for path in sorted(glob.glob(os.path.join(D, "campaign_briefs", "*.md"))):
        with open(path, encoding="utf-8") as f:
            text = f.read()
        if campaign_id in text:
            return path, text
    return None, None


def dump_case(case_id, requests_file, out):
    out.write(f"\n\n################ {case_id} ################\n")
    req = csv_row(requests_file, case_id)
    show_row(out, f"request ({requests_file})", req)
    if req is None:
        return
    campaign_id = req["campaign_id"]

    path, text = find_brief(campaign_id)
    out.write(f"\n### brief ({path})\n{text if text else '(no brief file mentions this campaign_id)'}\n")

    scopes = query("case_scopes.sqlite", "SELECT * FROM case_scopes WHERE case_id=?", (case_id,))
    show_rows(out, "scopes", scopes)
    scope_ids = [s["scope_id"] for s in scopes]
    if not scope_ids:
        return
    marks = in_clause(scope_ids)

    show_rows(out, "ad_limits", query("ad_limits.sqlite",
              f"SELECT * FROM ad_limits WHERE scope_id IN ({marks})", scope_ids))

    deliveries = query("delivery_report.sqlite",
                       f"SELECT * FROM delivery_report WHERE scope_id IN ({marks}) ORDER BY scope_id, ad_id, delivery_date",
                       scope_ids)
    show_rows(out, "deliveries", deliveries)
    delivery_ids = [d["delivery_id"] for d in deliveries]
    ad_ids = sorted({d["ad_id"] for d in deliveries})

    if ad_ids:
        show_rows(out, "ads", query("ads.sqlite",
                  f"SELECT * FROM ads WHERE ad_id IN ({in_clause(ad_ids)})", ad_ids))
    if delivery_ids:
        m = in_clause(delivery_ids)
        show_rows(out, "outcome_reports", query("outcome_reports.sqlite",
                  f"SELECT * FROM outcome_reports WHERE delivery_id IN ({m})", delivery_ids))
        show_rows(out, "secondary_reports", query("secondary_reports.sqlite",
                  f"SELECT * FROM secondary_reports WHERE delivery_id IN ({m})", delivery_ids))
        show_rows(out, "video_segments", query("video_segment_metrics.sqlite",
                  f"SELECT * FROM video_segment_metrics WHERE delivery_id IN ({m})", delivery_ids))
        show_rows(out, "ab_tests", query("ab_tests.sqlite",
                  f"SELECT * FROM ab_tests WHERE delivery_id IN ({m})", delivery_ids))

    show_row(out, "worked plan (sample_output.csv)", csv_row("sample_output.csv", case_id))


def main():
    if len(sys.argv) < 3:
        print("usage: python code/tools/case_dump.py <requests_file> <case_id> [<case_id> ...]")
        sys.exit(1)
    requests_file = sys.argv[1]
    case_ids = sys.argv[2:]
    target = "case_dump.txt"
    with open(target, "w", encoding="utf-8") as out:
        for case_id in case_ids:
            dump_case(case_id, requests_file, out)
    print(f"Wrote {target} ({os.path.getsize(target)} bytes)")


if __name__ == "__main__":
    main()