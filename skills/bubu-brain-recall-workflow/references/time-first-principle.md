# Resolve dates

Translate relative time using the user's timezone and reference date. Ask if a daylight-saving transition makes the instant ambiguous. Convert both boundaries to UTC RFC 3339, preserve original timestamps and compare instants. Clip every expansion to the permitted range. Do not silently relax a time restriction to find an anchor. A stored timestamp may describe ingestion rather than the original event. Label backfills and separate event time from recording time.
