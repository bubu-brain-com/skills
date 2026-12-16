# Recall capabilities across agent clients

The published skills provide workflow instructions, not connection credentials, access rights or new server routes. A successful connection alone is not evidence that the whole conversation or archive can be retrieved. Use the actual installed versions and discovered schemas for operations.

## Choose one connection profile

| Profile | Candidate search and identity | Context limits |
|---|---|---|
| Native Microstack REST | Use the current kernel REST contract with its authorized loopback identity, tenant and session. Retain the full entry hash and use exact lookup with the same scope. | Use a keyword-free time route only if the deployed release supports it and a synthetic fixture verifies strict bounds, session filtering and completeness indicators. Position neighbors are not necessarily chronological after imports. |
| Application REST gateway | Verify the actual configured gateway route, credential and schema before calling it. | Do not assume native loopback routes or token names are exposed. Observe the gateway's permissions and filtering. |
| MCP with scoped key or OAuth (ChatGPT, Claude, compatible local agents) | Initialize and inspect the actual `tools/list` catalogue; use discovered search/recall and exact lookup operations. | A lexical date-range search can omit differently worded replies. If a distinct authorized time-neighbor tool is not exposed, report partial context. Do not invent tools or parameters. |
| Local stdio bridge (e.g. desktop coding assistants) | The bridge forwards an existing gateway's advertised operations using a scoped credential. | Its transport adds no native context route or archive privilege. |
| BUBU DATA | Discover the separate authorized DATA tools for versioned objects, Vault files, workspaces and reviews. | DATA is not a memory search or conversation-neighbor interface. Link only authorized artifacts and known memory entry identifiers through documented integration. |

Client labels are examples, not guarantees that a given product version, plan or installation provides the connection. In particular, installing a skill does not automatically connect or register tools in a fresh chat.

## Evidence-first BITE-to-ReBITE

1. Begin in the authorized tenant/session and time scope. A small lexical search returns candidates, not an automatically selected anchor. Evaluate them against the question.
2. Record the selected complete entry hash, actual timestamp, session and role. Use exact lookup when offered; unavailable, masked or mismatched records cannot establish evidence.
3. Use a single explicitly requested archive fallback only after a successful recent-window miss and only if the request has no explicit bounds preventing that fallback. A transport error, denial, clipped page or unknown counts is not a miss.
4. Request bounded context on both sides of that anchor using the verified profile. Preserve all explicit restrictions. If only keyword-based retrieval is available, mark the result partial. A limit is a record cap, not a token budget or evidence of complete coverage.
5. Deduplicate by full entry hash; order by actual timestamps. Check permissions, truncation, missing or masked records, and conflicting representations. Never widen a restricted scope to obtain a result.
6. Report recorded facts, reasonable interpretation and gaps separately. A proposal is not an approval. Exact lookup is separate from cryptographic integrity verification; a verified prefix is not a whole-core attestation.

## Read-only acceptance checklist

Use a disposable test identity and synthetic records before adopting a new capability profile. Check explicit anchor selection, differently worded replies, recent versus historical fallback, scope and timestamp boundaries, clipping, denied/masked records, missing counters, timeouts, hash lookup and deduplication. Reconnect in a fresh client session and verify its actual tool list. Native time routes and bounded archive semantics require release-specific fixture evidence; mocked tests alone are insufficient.

Existing versioned skill packages and their integrity files retain their published snapshot. Changes to package instructions or references require a new version, the documented PIA-mRNA integrity workflow, and validation; this profile guide is a separate documentation reference, not a newly installed skill release.

See [BITE-to-ReBITE](skills/bubu-brain-recall-workflow/README.md), [uMem REST](skills/umem-rust-core-rest-api/README.md), [BUBU DATA](skills/bubu-data-mcp/SKILL.md) and [the native REST reference](https://github.com/bubu-brain-com/bubu-brain/blob/main/REST_API.md).


## Offline MCP schema preflight

For MCP-connected agents, use the repository-level [schema preflight](scripts/check_recall_profile.py) before selecting a capability profile. It is not part of an installed skill package. Collect every `tools/list` page from the **authorized fresh client**, then save a sanitized merged `tools` array (or JSON-RPC `result.tools`) with no remaining `nextCursor`. Do not export credentials, user records, or tool-call results.

Create a private JSON mapping from the actual versioned schema. The following illustrates the mapping format with synthetic names; replace them with exact discovered operation and property names.

```json
{
  "search": {"tool": "synthetic_search", "fields": {"query": "query", "session": "session_id", "from": "from", "to": "to", "limit": "limit"}},
  "lookup": {"tool": "synthetic_lookup", "fields": {"hash": "entryHash", "session": "session_id"}}
}
```

Run from the repository root with Python 3.10 or later:

```sh
python scripts/check_recall_profile.py catalog.json mapping.json
python scripts/check_recall_profile.py --self-test
```

The optional `context` and `archive` mappings are described in the script. It accepts a deliberately conservative subset of direct primitive MCP input schemas and fails closed on unsupported or missing properties. Complete native coverage, semantic behavior and authorization are not established by a schema match: `production_ready` stays false until separate native, release-specific fixture checks and fresh-client acceptance have been completed. Do not treat lexical search as a complete time neighborhood or enable archive access based on schema shape alone.
