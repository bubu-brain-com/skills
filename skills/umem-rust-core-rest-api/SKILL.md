---
name: umem-rust-core-rest-api
version: 3.0.2-mrna
π-anchor: e99b1c24c308cb1a
description: |
  Operate and query the uMem kernel (umem-rust-core 2.5.x) REST API.
  Activate for: persisting turns, session history, event-context
  reconstruction (BITE-TO-REBITE), recall, integrity checks. Needs HTTP/curl.
  **Transcripts:** contracts, write, read, operations (lazy via intent table).
metadata:
  openclaw:
    emoji: "🦀"
    transcripts: [contracts, write, read, operations]
    default-transcript: contracts
    immutable-core: true
---

# uMem REST API — Core DNA

## Core Rule
**Never load a transcript until the intent table points there.**

## Intent Table (Promoter → Transcription)
| Intent / Keywords | Transcript |
|--------|-----------|
| setup, base URL, tenant, search paths, window, FSI, full | `references/contracts.md` |
| write, persist, message, session, dedup, checkpoint | `references/write.md` |
| recall, search, BITE, REBITE, bounded context, window read | `references/read.md` |
| integrity, verify, stats, operations, failures, import | `references/operations.md` |

## Immutable Rules (DNA)
1. **Two search paths:** `q` (no `full`) = window (~5,000 docs, fast); `q` + `full=true` = full search index. **Never** `full=true` + `from/to`.
2. **`from/to` are only effective together with `q`;** timestamps as UTC `Z` or URL-encoded (`%2B`).
3. **BITE-TO-REBITE:** BITE = one call (`q`, no `full`) → REBITE = `q` + `from/to`, no `full`, stepped +30min/−1h/−2h/−5h. Fallback (historical `count: 0`): BITE once with `full=true`, then strictly without.
4. **Write:** session first (404); `content` a string (400); clean `idempotencyKey`/`sourceId` (409 on reuse with new content).
5. **Append-only ledger:** corrections are new entries; never edit state files directly.
6. **One transcript per turn:** transcripts are self-contained; never load a second transcript unless the intent changes.

## Verification
`<name>.lock.json`: sha256 (+ sha3-512) core and transcript hashes, π-anchor, per-version history.
