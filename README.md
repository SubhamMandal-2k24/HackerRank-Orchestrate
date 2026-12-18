# HackerRank Orchestrate

My solutions for the HackerRank Orchestrate hackathons. Each edition has its own folder with the code, the README for that challenge and the submitted output.

| Edition | Problem | Folder | Result |
|---|---|---|---|
| October 2026 | Ghost Data Still Exists (deletion audit agent) | [october-2026](october-2026) | Rank 1873 of 4,094 |
| December 2026 (Holiday Edition) | Are the Campaigns Working? (budget allocation agent + evaluator) | [december-2026](december-2026) | Rank 2682 of 4,459 |

I'll add new editions here as I take part in them.

---

## October 2026: Ghost Data Still Exists

### The problem

A fictional shop, Northstar Shop, gets deletion requests from customers. For each request, the agent has to decide:

- **COMPLETE**: the person's data is really gone.
- **INCOMPLETE**: some records still expose the person, or a sync, import or restore path can bring the data back.
- **NOT_APPLICABLE**: the person never asked for deletion (for example, they only wanted to keep the account).

For INCOMPLETE cases it also has to list the records that still expose the user, the active paths that can recreate the data, and an ordered set of steps to fix or verify it. Records that the retention rules say must be kept have to stay.

The dataset had 518 requests, and 32 sample cases came with expected outputs.

### How I built it

I wrote it as plain Python with no LLM calls at run time, so every decision can be traced and the run costs nothing. The flow for each case is:

1. **Intent**: check for cues that the person wants to keep the account (NOT_APPLICABLE).
2. **Identity**: work out which records belong to the requester.
3. **Evidence**: read the JSON, SQL, log and text files, and the PDFs (text via pypdf, plus cached OCR text for scans).
4. **Linking**: connect records that have no identifier by following deletion-worker activity.
5. **State**: decide the state of each data copy (primary and replica) at the time of the audit, using later-exported evidence only as a fallback.
6. **Plan**: build the ordered steps and apply the retention rules.

A record is only treated as absent when a full SQL table dump shows it is missing.

### Results

| Check | Result |
|---|---|
| Status accuracy on samples | 100% |
| Step precision / recall / F1 | 97.4% / 95.3% / 96.3% |
| My own edge cases | 7 of 7 passed |
| Output | 518 rows (364 INCOMPLETE, 144 COMPLETE, 10 NOT_APPLICABLE) |

**Final rank: 1873 of 4,094.**

![October 2026 certificate](october-2026/certificate/orchestrate-october-2026.gif)

### Tools and notes

I planned the approach and drafted the modules in a chat with Claude, and used Gemini CLI on a free API key as my coding agent. I ran and checked every module myself, and everything here runs on free tools. The README inside the folder has the details.

---

## December 2026: Are the Campaigns Working?

### The problem

This was the 24-hour Holiday Edition, and I took part solo. For 500 requests across 30 client campaigns, the agent decides which ads to fund, where to run them and how much to spend. It has to respect each client's goal, the metric they need to protect, and only the evidence available at the decision date. It also needs to explain what the A/B evidence supports, or propose a future test when the evidence isn't enough.

### How I built it

It is a hybrid. Plain Python loads the records and does every calculation: metrics, caps and the allocation. The model reads the request, extracts terms the data doesn't hold (per-ad values, block mode, limit changes), describes completed A/B tests and proposed tests, and writes the explanation. It doesn't look at images or video, so the creative recommendations field is empty in every row. That way the numbers stay checkable and reproducible, and the model can't invent a figure.

The rules that matter most:

- **Decision-date cutoff.** Only rows reported on or before the decision date are used, and ad limits also need to be in effect by then. The model never sees later rows, because they would leak the answer.
- **Funding rule.** Only confirmed outcomes with a confirmed, passing secondary metric are funded. Pending or unavailable results are not funded, and the plan says what would change that.
- **Caps.** A placement's cap is the smaller of the ad limit and the scope limit, with the scope limit shared across its ads. A cap of 0 means closed.

### How I checked it

I wrote a separate evaluator so the output isn't judged only by the logic that produced it. It runs hard checks on the budget rules, caps and schema, and checks the plans against the evidence. Every case has a trace and every run has a ledger, so any decision can be followed back to the evidence it used.

| Check | Result |
|---|---|
| My evaluator's verdicts on the 500 plans | 476 pass, 24 pass with gaps, 0 failures |
| Worked samples matched | 37 of 37 |
| Live model calls in the final run | 620 (another 200 answers came from the cache) |
| Tokens in the final run | 324,717 input, 41,252 output, 30,054 thinking |
| Billed | 0 (free-tier API key) |

The 24 "pass with gaps" cases are ones my evaluator flagged: 22 where the request seems to ask for a test or creative idea, and 2 where the request lists fixed booking options with their own projected counts. I tuned the rules on the 37 samples, so matching them is a regression check. The 500 scored cases have no labels, so the verdicts above come from my own evaluator.

The final run used three Gemini models: gemini-3.1-flash-lite, gemini-3.5-flash-lite and gemini-3.6-flash.

**Final rank: 2682 of 4,459.**

![December 2026 certificate](december-2026/certificate/orchestrate-december-2026.gif)

### Tools and notes

I planned and wrote most of the code in a chat with Claude, then ran it and checked the results myself. At run time the agent calls Gemini models on a free API key. The README inside the folder covers setup and how I used AI.

---

## Notes

- The challenge datasets belong to HackerRank, so I haven't included them. Each edition's README links to the challenge repo where you can get the data.
- API keys are read from environment variables, and none are stored in this repo.



