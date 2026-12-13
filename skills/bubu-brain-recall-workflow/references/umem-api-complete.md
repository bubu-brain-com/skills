# Inspect REST fields

GET /recall takes a nonempty URL-encoded q. Supply a sessionId or type filter when needed. Use limit=5 for discovery and limit=50 for expansion. Validate both inclusive UTC bounds. Compare count, totalMatches and the returned records. Treat absent totals as unknown. Do not combine full=true with bounds on the public profile. GET /lookup requires the full entryHash. Request includeMessage=true only where authorized. Confirm the deployment contract before using any additional route.
