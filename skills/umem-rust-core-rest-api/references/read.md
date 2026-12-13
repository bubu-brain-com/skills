# Recall and expand a hit

Choose the authorized tenant and optional session first. Keep that scope throughout. Use specific lexical terms and URL-encode parameters.

1. BITE with `GET /recall?q=Orchid&limit=5`. Omit full. Select a relevant record and retain its exact timestamp, complete entryHash, sessionId and source. If a historical topic yields zero matches, retry once with the same q and full=true without time bounds. Stop on zero. Honor any user restrictions on search range. Never treat a request failure as a miss.
2. RE-BITE with the same q and filters, inclusive from and to, limit 50. Omit full under the public REST contract. Read forward 30 minutes and backward one hour. Below eight relevant unique hits widen the lookback to two hours and then five hours. Stop there. A historical anchor can fall outside this recent window. Report missing context instead of substituting unrelated recent material.
3. For recent context, use an authorized time window if available to catch replies without the search terms. Reject out-of-range records. Deduplicate by full entryHash and sort by timestamp, then hash. Report incomplete coverage if count is below totalMatches or a cap is reached.

For a 12:00 UTC anchor the initial retrospective request is:

```http
GET /recall?q=Orchid&from=2026-01-02T11:00:00Z&to=2026-01-02T12:00:00Z&limit=50
```

With MCP, use the exposed recall schema, typically query and session_id instead of q and sessionId. Do not send unsupported arguments. Report facts, inferences and gaps separately.
