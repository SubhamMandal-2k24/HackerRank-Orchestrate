# Are the Campaigns Working? - my solution

I'm Subham Mandal, a third-year B.Tech student, and this is my solo entry for the December Orchestrate challenge.

## What it does
For each marketing request, the agent reads the client's brief and the delivery, outcome, secondary-metric, ad-limit and A/B records, using only what was reported on or before the request's `as_of` date. It then decides which ad to fund in which scope and how much, leaves unsupported budget unallocated, and writes one row of `output.csv`.

## How it works
- **Facts and allocation (`agent/facts.py`, `agent/allocate.py`, `agent/calc.py`) are plain code.** They apply the cutoff, join each delivery to its own reports, skip dashboard and placeholder outcome rows, compute cost per outcome and secondary rates, apply the spend caps in force at the cutoff, and rank placements. Every number in the output comes from here.
- **The model reads text that code can't.** Through the Gemini API it (1) extracts terms the question or a limit note states, such as per-ad contribution values and "one complete block" booking rules, (2) describes completed A/B tests in short phrases and picks a credit conclusion from a fixed list, and (3) describes proposed tests. Each extracted term has to carry an exact quote, and the code checks the quote against the source text and the number against the quote. Findings and cost estimates (two arms plus any one-time fee, compared with the balance left after the rollout) are computed by code, and any number in the model's wording must appear in the computed facts or the case text.
- **If a model step fails, the deterministic plan is kept** and the failure is written to the case trace in `evaluation/traces/`.
- **Evaluator (`evaluate.py`)** re-reads `output.csv` and checks every case against the raw tables, not through the allocator: evidence (cited records exist in the case and none was reported after the cutoff), reasoning (each metric is recomputed from the cited reports only) and decision (eligibility, client ads only, caps in force at the cutoff, secondary limit, budget identity). It writes one verdict per case to `evaluation/evaluation.md`. `tests/test_evaluator.py` injects six faults into sample rows and checks that all are caught.

## Run it
1. `pip install -r requirements.txt`
2. Set `GEMINI_API_KEY` in your terminal (see `.env.example`; the code reads environment variables, not the file). The dataset folder is found automatically if it is `./dataset` next to where you run the command, or set `DATASET_DIR` to the folder that holds the `.sqlite` files.
3. `python run.py --requests marketing_requests.csv --out output.csv --run-id final`
4. `python evaluate.py --requests marketing_requests.csv --output output.csv`
5. `python tools/make_usage_report.py --run-id final --requests 500`

(From the repository checkout, use `python code/run.py ...` instead.) `tools/validate_output.py` checks the header, case coverage, JSON cells and the budget and cap rules of a generated file.

## Cost and reproducibility
I used a free Gemini API key, so the amount billed was zero. The client tries `gemini-3.5-flash-lite` first and falls back to `gemini-3.1-flash-lite` and then `gemini-3.6-flash` when a model is rate limited. `evaluation/usage_report.md` lists the calls and tokens of the run that produced the submitted file; the dollar estimate says "not computed" because I did not fill in prices (`pricing.json`).

Model answers are not guaranteed to repeat from run to run, even at temperature 0, so the client caches every answer on disk and a rerun with the cache gives the same file. The submitted run started with an empty cache; after a daily quota stop I restarted it with the same cache, so 200 of its answers came from that run's own earlier calls. The free tier allowed 500 requests per day per model, which I had mostly used on development runs earlier the same day.

## What is not done, and where I'm unsure
- **No creative recommendations.** `creative_recommendations_json` is empty in every row. The model never looked at images or video; it only sees the played-window timestamps from the segment table. About 30 requests ask what can go live today, and I only handled those through the allocation and the played-window text.
- **Two requests with fixed booking options (case_293 and case_442) are handled wrongly.** I found them late and did not build support; by hand I worked out the answers for them, but the output does not contain them.
- Dashboard and placeholder outcome rows are recognised with a small keyword list on the definition text. It works on the cases I checked, but it is a stopgap.
- Some rules are assumptions: an eligible scope with no stated cap is limited only by the budget, `remaining_capacity` is ignored, and the request's per-order incentive is subtracted from any unit value.
- My rules came from the 37 sample plans, which the allocator reproduces exactly, but there are no labels for the 500 scored requests. The evaluator shows the outputs are consistent with the raw data, not that every decision is right, and it reimplements the same cap and cutoff rules. It also would not flag a case where processing failed and a safe empty plan was written (the final run had none).
- In some completed-comparison findings (for example case_52) the credit sentence can read as stronger than the evidence, even though the figures and the "not pooled, not eligible" label are correct.

## How I used AI
I planned and wrote most of the code in a chat with Claude (claude.ai), and I pasted its files into the repository, ran them and checked the results myself. The chat export and my own log are in `chat_transcript.zip`. At run time the agent calls Gemini models as described above. `DECISIONS.md` has my short notes on why I chose each approach.