# Usage report

Final full-dataset run: `python code/main.py` over all 518 requests in `dataset/deletion_requests.csv`.

## Models used at run time

None. The pipeline is deterministic Python (standard library only); it makes **no LLM, VLM or API calls**
when producing `output.csv`.

| Model / provider | Calls | Input tokens | Output tokens | Estimated cost (USD) |
|---|---|---|---|---|
| none | 0 | 0 | 0 | 0.00 |
| **Total** | **0** | **0** | **0** | **0.00** |

| Per request | Value |
|---|---|
| Requests processed | 518 |
| Average tokens per request | 0 |
| Estimated cost per request (USD) | 0.00 |

## AI assistance during development (not part of the run)

The code was written with AI help, which is not metered here because it did not run inside the pipeline:

- Claude (Anthropic chat app): planning, reading the dataset, drafting and revising the modules, and
  writing the evaluation cases.
- Gemini CLI with `gemini-3.5-flash-lite` (free API key): the coding-agent session that produces `log.txt`.

Token counts for those sessions are not available to me, so I am not estimating them.
