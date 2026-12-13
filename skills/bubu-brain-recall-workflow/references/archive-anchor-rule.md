# Archive coverage

Mark whether the anchor came from the recent index or full search. A full-search hit can predate the current window. Retain the hit even if the bounded search cannot retrieve it.

The public Microstack contract excludes full=true with bounds. Use the same q and omit full for recent arms. If a separately documented deployment explicitly supports bounded archive search, confirm it first using a permitted old fixture with a known timestamp and a control outside the range. Only on that profile use full=true on archive-side arms with both bounds. Verify the anchor, bounds and scope in the response. Stop on an ignored filter or missing anchor. Avoid repeated archive scans.

Recent time routes cannot establish archive completeness. If older neighbors are unavailable, cite the dated evidence and identify the gap. Never present recent keyword matches as the historical discussion.
