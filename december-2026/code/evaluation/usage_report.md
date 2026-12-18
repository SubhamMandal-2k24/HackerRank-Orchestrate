# Token usage and cost

Run: `final` (the run that produced the submitted output.csv). Requests in the run: 500.
Provider: Google (Gemini API, free-tier key).

| Model | Live calls | Input tokens | Output tokens | Thinking tokens | Est. cost (USD) |
|---|---|---|---|---|---|
| gemini-3.1-flash-lite | 310 | 164380 | 22888 | 0 | not computed |
| gemini-3.5-flash-lite | 268 | 139503 | 16033 | 0 | not computed |
| gemini-3.6-flash | 42 | 20834 | 2331 | 30054 | not computed |
| **Total** | 620 | 324717 | 41252 | 30054 | not computed |

- Total model calls (live): 620; answered from the disk cache: 200.
- Total tokens: 396023; average per request: 792.
- Estimated total cost: not computed (prices not filled in code/pricing.json); per request: not computed.
- Actual amount billed: 0 (free-tier key).
- Failed attempts retried (rate limits and server errors): {'429': 91, '503': 2}.
- Note: 200 answers came from the cache, so the live token counts above are lower than a fully fresh run would use. The final run should start with an empty cache.
- Price source: Prices not filled in. The run used a free-tier Gemini API key, so nothing was billed.
