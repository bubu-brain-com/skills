# Inspect health and integrity

Check supported GET routes with authorized credentials. Use /health for readiness, /stats for counters and /verify for ledger checks where authorized. If available, /merkle/root identifies a root at a point in time. Keep its scope and timestamp. Use /lookup with a full entryHash and includeMessage=true for a permitted record. Lookup alone does not establish ledger integrity.

On an integrity mismatch preserve the results, stop dependent operations and escalate to the operator. Do not rebuild automatically. A nonzero materialization counter needs investigation if persistent. A cold start or timeout is not proof of data loss. For 401 or 403 stop and check scope. Never silently retry a mutation.

Maintenance is outside normal recall. Initialization, rebuilding and importing require separate authorization and recovery planning. Import may replace data. Never modify storage files directly.
