# Persist an authorized turn

Use the configured tenant headers and application/json. Here is a fictional sequence for an isolated test session. Generate fresh IDs per real event.

1. POST /session/start with `{"sessionId":"orchid-01"}`. An existing session may be reused when authorized.
2. POST /message with `{"sessionId":"orchid-01","type":"user","content":"Ship Friday","sourceId":"orchid-event-01","idempotencyKey":"orchid-write-01"}`. Keep content a string. Save the full returned entryHash, session and timestamp.
3. If requested, POST /checkpoint with `{"sessionId":"orchid-01","content":"Release agreed"}`.
4. POST /session/end with `{"sessionId":"orchid-01","content":"Decision recorded"}` only when finished.

On a timeout check the receipt before retrying the same payload. HTTP 200 with dedupByKey or duplicate can refer to an older record. A 409 means stop and compare IDs and content. Never evade a conflict by generating another ID for the same event. A correction is a new event. For 400 check required fields, for 404 check session state and route. Never write secrets.
