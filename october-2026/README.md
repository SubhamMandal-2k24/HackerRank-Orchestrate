# HackerRank Orchestrate - October 2026

**Problem:** Ghost Data Still Exists (deletion audit agent)

This is my entry for the HackerRank Orchestrate hackathon. For every deletion request it decides whether the
person's data is really gone (`COMPLETE`), still there (`INCOMPLETE`), or whether they never asked for deletion
(`NOT_APPLICABLE`), and it writes the ordered steps that either fix the problem or prove it is fixed.

The audit itself is plain Python with no model calls. I kept the language model out of the decision on purpose:
the order of steps, the policy lookup and the evidence rules are exact, and I wanted every answer to be
reproducible and explainable line by line.

The challenge dataset belongs to HackerRank, so it isn't included here. The task description and the dataset are in
the challenge repo: https://github.com/interviewstreet/hackerrank-orchestrate-october26

## Run it

Python 3.11 or newer. The only dependency is `pypdf` (reads the PDF evidence).

Get the dataset from the challenge repo and put it in a `dataset/` folder inside this folder
(`october-2026/dataset/`). Then, from inside `october-2026/`:

```bash
pip install -r code/requirements.txt
python code/main.py              # all 518 requests -> output.csv in this folder
python code/main.py --samples    # the 32 sample requests, scored against sample_output.csv
python code/evaluation/main.py   # full evaluation + regenerates the two reports in code/evaluation/
```

Nothing is downloaded and no API key is needed.

## How it works

1. **Identity** (`identity.py`). The email in the request is looked up among current emails, then in the audit
   history, so someone writing from an old address is still found. I collect every email, phone and email hash
   the person has ever had. The hash in the data is the SHA-256 of the lower-cased email, which I verified for
   all 850 users.
2. **Evidence** (`evidence.py`, `vision.py`). JSON exports, SQL snapshots, text handovers, six styles of log, PDFs
   and screenshots all turn into the same thing: "at time T, resource R of type X was in state S and mentions
   these identifiers". Screenshots go through OCR with fuzzy matching of emails to known people. The OCR text is
   cached in `code/cache/ocr_cache.json`, so the run does not need Tesseract.
3. **Linking** (`audit.py`, `linking.py`). A record belongs to a person if any observation of it mentions one of
   their identifiers. Deleted accounts and anonymised analytics profiles mention nobody, so for those I use the
   deletion worker's activity log (time pattern, result matching the reported status) and only accept a match
   when it is unambiguous, with an ordered tie-break when several requests fit equally well.
4. **State at `audit_at`** (`audit.py`). Each copy of a record (primary, replica) is judged on its own latest
   evidence, and the record counts as present if any copy still holds it. A file exported after `audit_at` is only
   a fallback. Reported workflow statuses are treated as claims, never as facts. A record is only treated as
   absent when a full SQL table dump shows it missing.
5. **Policy** (`audit.py`). The observed state decides what is wrong (still present, still identifiable, already
   gone); `deletion_rules.csv` decides the action (delete, redact, anonymise, retain). Required records, such as
   security audit logs, are verified present and never touched.
6. **Steps.** Findings, then remediation, then verification, each in the fixed operation order, then by system and
   resource id. Only `COMPLETE` answers cite evidence on their verification steps.
7. **Intent** (`intent.py`). A request that says the account stays ("do not close", "I still use it", "this is not a
   request to erase") is `NOT_APPLICABLE` with no steps. The default is "deletion requested", because a wrong
   `NOT_APPLICABLE` throws away a whole audit.

## Evaluation

`code/evaluation/main.py` scores the agent on the 32 sample requests and runs seven extra cases I wrote
(`custom_cases.py`). The reports are in `code/evaluation/`:

- `evaluation_report.md` - case, row, field and sequence accuracy, my extra cases, the failures I found and what I changed
- `usage_report.md` - model usage for the final run (none at run time) and how AI was used while building it

| Check | Result |
|---|---|
| Status accuracy on the 32 samples | 100% |
| Step precision | 97.4% |
| Step recall | 95.3% |
| Step F1 | 96.3% |
| Exact step sequences | 65.6% |
| My own extra cases | 7 of 7 passed |
| Full run output | 518 rows: 364 INCOMPLETE, 144 COMPLETE, 10 NOT_APPLICABLE |

The hidden requests have no labels, so these scores come from the samples and my extra cases.

## Scope and next steps

- Linking records that carry no identifier is a heuristic tuned on the samples. More varied test cases are the
  next thing I would add there.
- `NOT_APPLICABLE` is detected from English wording. Requests in other languages default to deletion, so
  multilingual cues are the natural extension.
- Screenshot reading depends on OCR quality.
- No case id or label is used anywhere in the logic.

## How I used AI

I treated AI as a collaborator and kept the decisions and the checking for myself. I planned the approach with
Claude, used it to read the dataset structure, draft the modules and write the seven extra evaluation cases, and
worked in Gemini CLI (`gemini-3.5-flash-lite`) as my coding agent. That session is in `log.txt`. I ran every module
and the evaluation myself and kept the version that scored best on the samples.

The most important call was mine: I kept the language model out of the audit at run time, so every decision follows
from exact rules and evidence and can be reproduced line by line. `code/evaluation/usage_report.md` has the usage
details. Everything here runs on free tools.

## What's in this folder

```
README.md             this file
output.csv            the 518-row file I submitted
output_samples.csv    my output on the 32 sample requests
log.txt               chat transcript from my coding tool
code.zip              the exact code archive I uploaded
show_case.py          small helper for inspecting a single case
code/main.py          entry point
code/data.py          loading and normalising the CSVs
code/identity.py      identity resolution
code/evidence.py      evidence readers (JSON, SQL, logs, text)
code/vision.py        PDFs and screenshots
code/linking.py       records with no identifiers
code/audit.py         state, policy, step generation
code/intent.py        NOT_APPLICABLE detection
code/evaluate.py      scoring
code/evaluation/      evaluation workflow, extra cases, reports
code/cache/           cached OCR text
```