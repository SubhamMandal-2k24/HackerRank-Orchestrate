# HackerRank Orchestrate - December 2026 (Holiday Edition)

**Problem:** Are the Campaigns Working?

**Result:** rank 2682 among 4,459 valid submissions.

This was the 24-hour Holiday Edition, and I took part solo. The task was to build an agent that tells a marketing
agency where to spend its clients' remaining campaign budgets. For 500 requests across 30 client campaigns, the
agent decides which ads to fund, where to run them and how much to spend. It has to respect each client's goal,
the metric they need to protect, and only the evidence available at the decision date.

The full task description is in the challenge repo: https://github.com/interviewstreet/hackerrank-orchestrate-december26

The challenge dataset belongs to HackerRank, so it isn't included here. You can get it from the challenge repo above.

## What's in this folder

- `code/` - the agent, the evaluator and the tools I used to check my own work
- `output.csv` - the plans my agent generated for the 500 requests
- `sample_run.csv` - the output of a run on the sample requests
- `log.txt` - the chat transcript from my AI coding tool
- `SUBMISSION.md` - notes on what I submitted

## Running it

The exact setup steps are in [`code/README.md`](code/README.md). In short, from the project root:

```bash
pip install -r code/requirements.txt
python code/run.py --requests dataset/marketing_requests.csv --out output.csv --run-id final
python code/evaluate.py --requests dataset/marketing_requests.csv --output output.csv
```

The LLM part reads its API key from an environment variable. `code/.env.example` shows the name. No keys are
stored in this repo.

## How it's organised

- `code/agent/` - the core logic: budget allocation, the calculations, A/B comparison handling, fact checking,
  term handling, proposals for future tests, and the LLM wrapper
- `code/evaluation/` - my evaluation write-up, the usage report, per-case traces and run ledgers
- `code/tools/` - helper scripts for validating the output file, profiling requests and building the usage report
- `code/tests/` - unit tests for the calculator and the evaluator
- `code/DECISIONS.md` - the main design decisions and why I made them

## How I checked my work

I wrote an evaluator instead of trusting the agent's output. It scores the plans in `output.csv` against the
requests, and every case has a trace and every run has a ledger, so any decision can be followed back to the
evidence it used. The unit tests cover the calculator and the evaluator, and the helper scripts in `code/tools/`
validate the output file before submission.

## AI use

I built this with an AI coding tool, and the conversation is in `log.txt`. The design choices and the checks on
the output were mine. `code/DECISIONS.md` and `code/evaluation/usage_report.md` describe where the model is used
and what it costs. Everything here runs on free tools and a free API key.