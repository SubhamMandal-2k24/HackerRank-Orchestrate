# HackerRank Orchestrate - December 2026 (Holiday Edition)

**Problem:** Are the Campaigns Working?

This was the 24-hour Holiday Edition, and I took part solo. For 500 requests across 30 client campaigns, the agent
decides which ad to fund in which scope and how much to spend. It has to respect each client's goal, the metric
they need to protect, and only the evidence reported on or before the request's decision date (`as_of`). Budget
that the evidence doesn't support is left unallocated, and the plan says what would change that.

The challenge dataset belongs to HackerRank, so it isn't included here. The task description and the dataset are in
the challenge repo: https://github.com/interviewstreet/hackerrank-orchestrate-december26

## How it works

It is a hybrid of plain code and a language model.

- **Facts and allocation are plain code** (`agent/facts.py`, `agent/allocate.py`, `agent/calc.py`). They apply the
  decision-date cutoff, join each delivery to its own reports, skip dashboard and placeholder outcome rows, compute
  cost per outcome and secondary rates, apply the spend caps in force at the cutoff, and rank placements. Every
  number in the output comes from here.
- **The model reads the text that code can't**, through the Gemini API. It extracts terms that a question or a limit
  note states (per-ad contribution values, "one complete block" booking rules), describes completed A/B tests in short
  phrases, and describes proposed tests. Each extracted term has to carry an exact quote, and the code checks the
  quote against the source text and the number against the quote. Findings and cost estimates are computed by code,
  and any number in the model's wording must appear in the computed facts or the case text.
- **If a model step fails, the deterministic plan is kept** and the failure is written to the case trace in
  `code/evaluation/traces/`.

## Run it

Get the dataset from the challenge repo and put it in a `dataset/` folder inside this folder
(`december-2026/dataset/`), or set `DATASET_DIR` to the folder that holds the `.sqlite` files. Set your key as an
environment variable (`code/.env.example` shows the name; the code reads the environment, not the file). From inside
`december-2026/`:

```bash
pip install -r code/requirements.txt
python code/run.py --requests marketing_requests.csv --out output.csv --run-id final
python code/evaluate.py --requests marketing_requests.csv --output output.csv
python code/tools/make_usage_report.py --run-id final --requests 500
```

`code/tools/validate_output.py` checks the header, case coverage, JSON cells and the budget and cap rules of a
generated file. More detail is in [`code/README.md`](code/README.md).

## How I checked my work

I wrote a separate evaluator (`code/evaluate.py`) that re-reads `output.csv` and checks every case against the raw
tables rather than through the allocator. It checks the evidence (cited records exist in the case and none was
reported after the cutoff), the reasoning (each metric is recomputed from the cited reports only) and the decision
(eligibility, client ads only, caps in force at the cutoff, the secondary limit and the budget identity). It writes
one verdict per case to `code/evaluation/evaluation.md`. `code/tests/test_evaluator.py` injects six faults into
sample rows and checks that all of them are caught.

| Check | Result |
|---|---|
| My evaluator's verdicts on the 500 plans | 476 pass, 24 pass with gaps, 0 failures |
| Worked samples matched | 37 of 37 |
| Live model calls in the final run | 620 (another 200 answers came from the cache) |
| Billed | 0 (free-tier API key) |

The rules came from the 37 sample plans, which the allocator reproduces exactly. The 500 scored requests have no
labels, so the verdicts above come from my own evaluator. They show the output is consistent with the raw data,
not that every decision is right.

## Scope

- `creative_recommendations_json` is empty in every row. The model never looks at images or video; it only sees the
  played-window timestamps from the segment table.
- Two requests that list fixed booking options (`case_293` and `case_442`) aren't handled by the code. My
  evaluator flags them as "pass with gaps".
- A few rules are assumptions: an eligible scope with no stated cap is limited only by the budget,
  `remaining_capacity` is ignored, and the request's per-order incentive is subtracted from any unit value.

## Cost and reproducibility

I used a free Gemini API key. The client tries `gemini-3.5-flash-lite` first and falls back to
`gemini-3.1-flash-lite` and then `gemini-3.6-flash` when a model is rate limited. Model answers aren't guaranteed to
repeat even at temperature 0, so the client caches every answer on disk and a rerun with the cache gives the same
file. The submitted run started with an empty cache. After a daily quota stop I restarted it with the same cache,
which is why 200 of its answers came from that run's own earlier calls. `code/evaluation/usage_report.md` lists the
calls and tokens, and the dollar estimate says "not computed" because I didn't fill in prices in `code/pricing.json`.

## How I used AI

I planned and wrote most of this code in a chat with Claude, and I worked with it the way you would with a pair programmer. I ran every file and checked the results against the raw data, and a separate evaluator re-checks every case so the results don't rest on trusting the model or the allocator. At run time the agent also calls Gemini models, but only for reading text, and code verifies their answers against the source text and the computed facts.

`code/DECISIONS.md` has my notes on why I chose each approach, and `code/evaluation/usage_report.md` lists the calls and tokens of the final run. The chat export went in with my submission as `chat_transcript.zip`, and `log.txt` is my own log.

## What's in this folder

```
README.md             this file
SUBMISSION.md         notes on what I submitted
output.csv            the plans for the 500 requests
sample_run.csv        output of a run on the sample requests
log.txt               my own log
code.zip              the exact code archive I uploaded
code/                 the agent, the evaluator, tools, tests and evaluation results
```

