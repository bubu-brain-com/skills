# Read chronological neighbors

Use only time routes explicitly exposed by the selected server and authorized for the same scope. REST paths do not imply matching MCP tools. Verify parameter names against that deployment. If the route cannot enforce a required session filter, skip it. Never request a wider scope to work around a denial.

For recent context use `GET /time/window` with RFC 3339 UTC from and to values, a small limit and sessionId where supported. For example, from `2026-01-02T09:00:00Z` to `2026-01-02T09:30:00Z`. Keep precision and offsets consistent with stored timestamps. Some implementations compare timestamp strings. Reject reversed or malformed bounds before sending. Validate returned times and session IDs. Empty results may indicate limited retention or bad formatting. Correct a known format mistake once.

For `GET /time/around`, verify whether the deployed schema uses ts and limit or timestamp with before and after record counts. Never guess or combine these shapes. This is a recent neighborhood, with no guaranteed archival coverage. A record count is not a time interval. Prefer a scoped window when unsure.

Merge by full entryHash and sort by instant. Keep the rendering source for quotations. Report clipping, absent capabilities and gaps explicitly. A keyword-only result cannot establish that no later decision exists.
