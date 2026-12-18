"""Self-test: the evaluator must pass a clean sample row and catch six injected faults."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import evaluate  # noqa: E402
import run  # noqa: E402
from agent import facts  # noqa: E402


def row_for(cid):
    req = facts.get_request(cid, "sample_marketing_requests.csv")
    row, _ = run.build_row(req, use_model=False)
    return req, row


def fails(req, row):
    findings, _ = evaluate.evaluate_case(req, row)
    return [x for x in findings if x["level"] == "fail"]


def mutate(row, col, fn):
    data = json.loads(row[col])
    fn(data)
    return {**row, col: json.dumps(data, separators=(",", ":"))}


req1, row1 = row_for("case_01")
assert not fails(req1, row1), fails(req1, row1)

caught = 0
bad = mutate(row1, "allocations_json", lambda d: d[0].update(allocation_usd=9999))
caught += bool(fails(req1, bad))
bad = mutate(row1, "evidence_refs_json", lambda d: d.append({"source_id": "secondary-report_05", "detail": "x"}))
caught += bool(fails(req1, bad))
bad = mutate(row1, "decision_metrics_json", lambda d: d[0]["primary"].update(value=d[0]["primary"]["value"] + 1)
             if d[0]["primary"]["value"] is not None else None)
caught += bool(fails(req1, bad))
bad = mutate(row1, "decision_metrics_json", lambda d: [m["secondary"].update(meets_limit=False) for m in d])
caught += bool(fails(req1, bad))

req2, row2 = row_for("case_02")
assert not fails(req2, row2), fails(req2, row2)
bad = mutate(row2, "allocations_json", lambda d: d[0].update(scope={"scope_id": "scope_35"}))
caught += bool(fails(req2, bad))
bad = {**row2, "unallocated_budget_usd": 0}
caught += bool(fails(req2, bad))

print(f"evaluator self-test: clean rows pass; {caught} of 6 injected faults caught")
assert caught == 6