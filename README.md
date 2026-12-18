# HackerRank Orchestrate

My solutions for the HackerRank Orchestrate hackathons. Each edition has its own folder with the code, the README for that challenge and the submitted output.

| Edition | Problem | Folder | Result |
|---|---|---|---|
| October 2026 | Ghost Data Still Exists (deletion audit agent) | [october-2026](october-2026) | Rank 1873 among 4,094 valid submissions |
| December 2026 (Holiday Edition) | Are the Campaigns Working? (budget allocation agent + evaluator) | [december-2026](december-2026) | Rank 2682 out of 4,459 |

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

**Final rank: 1873 among 4,094 valid submissions.**

### Tools and notes

I used Gemini CLI on a free API key as my coding agent, and everything else was free as well. The README inside the folder discloses how I used AI.

---

## December 2026: Are the Campaigns Working?

### The problem

This was the 24-hour Holiday Edition, and I took part solo. I was given performance data for 30 client campaigns and had to do two things:

1. **Allocation agent**: split a limited marketing budget across the campaigns, with a reason for each decision.
2. **Evaluator**: measure whether those allocations are actually good, instead of just trusting the agent's output.

### How I built it

The pipeline runs in this order: load and validate the data, compute metrics per campaign, run the allocation agent, write `output.csv`, then run the evaluator and produce a report.

**Allocation agent**
- Reads each campaign's metrics (spend, conversions, ROI-style measures, trends).
- Computes the per-campaign signals in plain Python, so the numbers are deterministic and easy to check.
- Uses an LLM (`[model name]`) only for reasoning and the written justification, never for arithmetic.
- Outputs a budget share and a short rationale for every campaign.

**Evaluator**
- **Hard checks:** the total budget is respected, no allocation is negative, every campaign is present, and the schema matches the problem statement.
- **Quality check:** `[your metric, for example expected return against an equal-split baseline and a performance-proportional baseline]`.
- **Consistency check:** the written rationale has to agree with the numeric decision, so a campaign described as underperforming never gets the biggest increase.

Nothing in the code depends on test labels or specific campaign IDs, so it runs on whatever campaign file it is given.

### Results

| Check | Result |
|---|---|
| Budget constraint satisfied | `[pass/fail]` |
| Schema valid | `[pass/fail]` |
| Score vs equal-split baseline | `[value]` |
| Score vs performance-proportional baseline | `[value]` |

**Final rank: 2682 out of 4,459.**

### Design decisions

- **Math in code, language from the model.** Budget arithmetic is done in Python so it can be verified, and the model explains decisions rather than inventing numbers.
- **Evaluator kept separate from the agent.** The logic that produces an allocation should not be the only thing judging it.
- **Baselines.** An allocation only means something when compared with simple alternatives.
- **Reproducibility.** Fixed settings and logged runs, so results can be regenerated.

### What I'd build next

- Diminishing returns per campaign.
- Uncertainty estimates on each allocation.
- Back-testing over multiple time windows.

### Tools and notes

Everything runs on free tools and a free API key. The README inside the folder covers setup and how I used AI.

---

## Notes

- The challenge datasets belong to HackerRank, so I haven't included them. Each edition's README says where to get the data.
- I use free tools only for these hackathons.