# uMem REST API

Use this skill to connect an authorized client, persist an event or inspect the ledger. Start with [connection requirements](references/contracts.md) and the [public REST contract](https://github.com/bubu-brain-com/bubu-brain/blob/main/REST_API.md).

This release integrates the 3.0.4-mrna draft. The new time-routes guide increments the public minor version.

## First read

Ask your agent to find the most recent Orchid decision in an authorized test session and report the timestamp and complete entry hash. A missing match is a valid result. No write is needed.

[Keyword search](references/read.md) finds anchors. [Time routes](references/time-routes.md) can provide additional recent messages where the server exposes them. For a multi-step investigation use [BITE-to-ReBITE](https://github.com/bubu-brain-com/skills/tree/main/skills/bubu-brain-recall-workflow).

## Installation

```sh
npx skills add bubu-brain-com/skills --skill umem-rust-core-rest-api
```

Version `3.1.0-mrna`. Inspect [the instructions](SKILL.md) before use. Pin a trusted Git commit for reproducible installs.
