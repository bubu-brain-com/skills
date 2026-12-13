# Handle errors

Validate the application result even on HTTP 200. For bad time syntax, correct once and recheck all timestamps. On denied access stop. For a transient read timeout retry once with backoff, respecting Retry-After. If the server caps a window, split the interval into halves, merge by hash and report any residual clipping. Stop after one split per capped arm to bound work. Never use a partial response to assert absence.
