"""Survey how outcome rows for the success event look at the cutoff.  Writes snapshot_check.txt."""
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from agent import facts  # noqa: E402


def short(text, n=70):
    return (text or "none")[:n]


def main():
    by_key = defaultdict(list)
    for r in facts.query("outcome_reports.sqlite", "SELECT * FROM outcome_reports"):
        by_key[(r["delivery_id"], r["event"])].append(r)

    buckets, examples = Counter(), defaultdict(list)
    for req in facts.load_requests("marketing_requests.csv"):
        case = facts.build_case(dict(req))
        as_of = req["as_of"]
        for p in case["pairs"].values():
            if p["ad_source"] != "campaign":
                continue
            for did in p["delivery_ids"]:
                rows = sorted(by_key.get((did, req["success_event"]), []),
                              key=lambda r: (r["reported_on"], facts.num_id(r["report_id"])))
                vis = [r for r in rows if r["reported_on"] <= as_of]
                hid = [r for r in rows if r["reported_on"] > as_of]
                last = vis[-1] if vis else None
                if not hid and len(vis) <= 1 and not (last and last["measurement_definition"]):
                    continue
                key = (f"visible n={len(vis)} def={short(last['measurement_definition']) if last else 'NO ROW'} "
                       f"count={'None' if not last or last['count'] is None else 'set'}",
                       f"hidden: {short(hid[-1]['measurement_definition']) if hid else 'none'}")
                buckets[key] += 1
                if len(examples[key]) < 2:
                    examples[key].append((req["case_id"], did, as_of))

    with open("snapshot_check.txt", "w", encoding="utf-8") as out:
        for key, n in buckets.most_common():
            out.write(f"{n:4d}  {key[0]}  |  {key[1]}\n       e.g. {examples[key]}\n")
    print(f"Wrote snapshot_check.txt ({len(buckets)} buckets)")


if __name__ == "__main__":
    main()