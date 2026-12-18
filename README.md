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

### Tools and notes

I used Gemini CLI on a free API key as my coding agent, and everything else was free as well. The README inside the folder covers how I used AI.

---

## December 2026: Are the Campaigns Working?

### The problem

This was the 24-hour Holiday Edition, and I took part solo. For 500 requests across 30 client campaigns, the agent decides which ads to fund, where to run them and how much to spend. It has to respect each client's goal, the metric they need to protect, and only the evidence available at the decision date. It also needs to explain what the A/B evidence supports, or propose a future test when the evidence isn't enough.

### How I built it

The budget math is done in Python so the numbers are deterministic and easy to check. The language model is used only for reasoning and the written justification, never for arithmetic. The agent code is in `code/agent/` and covers allocation, calculations, A/B comparison handling, fact checking, term handling, proposals for future tests and the LLM wrapper.

I also wrote a separate evaluator, so the output is not judged only by the logic that produced it. It runs hard checks (budget rules, caps, schema), compares against baselines, and checks that each written rationale agrees with the numeric decision. Every case has a trace and every run has a ledger, so any decision can be followed back to the evidence it used.

**Final rank: 2682 of 4,459.**

### Design decisions

- **Math in code, language from the model.** Allocation arithmetic is verifiable, and the model explains decisions rather than inventing numbers.
- **Evaluator kept separate from the agent.** The logic that produces a plan should not be the only thing judging it.
- **Baselines.** A plan only means something when compared with simple alternatives.
- **Reproducibility.** Logged runs and per-case traces, so results can be regenerated and inspected.

### Tools and notes

Everything runs on free tools and a free API key. The README inside the folder covers setup and how I used AI.

---

## Notes

- The challenge datasets belong to HackerRank, so I haven't included them. Each edition's README links to the challenge repo where you can get the data.
- API keys are read from environment variables, and none are stored in this repo.
