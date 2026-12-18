"""Compare predictions with the expected answers and print accuracy figures."""
from __future__ import annotations

import csv
import json
from collections import Counter

FIELDS = ["phase", "system_id", "resource_id", "operation", "state", "evidence_id"]


def load(path):
    return {r["case_id"]: (r["deletion_status"], json.loads(r["steps_json"])) for r in csv.DictReader(open(path, encoding="utf-8"))}


def key(s):
    return tuple(s[f] for f in FIELDS[:5])


def evaluate(pred_path, truth_path, verbose=True):
    pred, truth = load(pred_path), load(truth_path)
    n = len(truth)
    status_ok = exact = seq_ok = 0
    confusion = Counter()
    tp = fp = fn = 0
    field_ok = Counter(); field_tot = Counter()
    bad = []
    for cid, (tstatus, tsteps) in truth.items():
        pstatus, psteps = pred.get(cid, ("MISSING", []))
        status_ok += pstatus == tstatus
        confusion[(tstatus, pstatus)] += 1
        seq_ok += pstatus == tstatus and [key(s) for s in psteps] == [key(s) for s in tsteps]
        tk, pk = Counter(key(s) for s in tsteps), Counter(key(s) for s in psteps)
        inter = sum((tk & pk).values()); tp += inter; fp += sum(pk.values()) - inter; fn += sum(tk.values()) - inter
        by_key = {key(s): s for s in psteps}
        for s in tsteps:
            p = by_key.get(key(s))
            for f in FIELDS:
                field_tot[f] += 1
                field_ok[f] += bool(p) and p[f] == s[f]
        same = pstatus == tstatus and [{**s} for s in psteps] == [{**s} for s in tsteps]
        exact += same
        if not same:
            bad.append(cid)
    prec = tp / (tp + fp) if tp + fp else 0; rec = tp / (tp + fn) if tp + fn else 0
    res = {"cases": n, "status_accuracy": status_ok / n, "sequence_accuracy": seq_ok / n,
           "row_exact_accuracy": exact / n, "confusion": {f"{a} -> {b}": v for (a, b), v in sorted(confusion.items())},
           "step_precision": prec, "step_recall": rec, "step_f1": 2 * prec * rec / (prec + rec) if prec + rec else 0,
           "field_accuracy": {f: field_ok[f] / field_tot[f] for f in FIELDS}, "failed_cases": bad}
    if verbose:
        print(json.dumps(res, indent=2))
    return res