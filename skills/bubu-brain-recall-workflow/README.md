# BITE-to-ReBITE

Reconstruct a decision from dated records. Use a configured BUBU Brain connection with permission to read the relevant core. The workflow is read-only.

Use this public profile for the documented Microstack API. Bounded archive reads require explicit deployment support.

## Why did we decide against Redis?

Consider a fictional project. At 09:47 someone proposes Redis. At 10:03 another engineer objects to running another service. At 10:21 the team proposes PostgreSQL. At 10:26 the owner replies “Approved.”

A search for Redis may only find the proposal. The first 30 minutes end at 10:17. Even a raw time window of that size misses the outcome. If permitted, inspect a separate follow-up interval from 10:17 to 10:47 when the decision remains unresolved. Check that the reply refers to the same thread. Without that evidence leave approval open.

Start with [the workflow](references/bite-to-rebite.md). Check [archive coverage](references/archive-anchor-rule.md) before relying on old results and [time routes](references/time-arm-neighborhood.md) for recent neighbors. Report sources, inferences and gaps separately.

## Installation

```sh
npx skills add bubu-brain-com/skills --skill bubu-brain-recall-workflow
```

Version `2.3.1-mrna`. Inspect [the instructions](SKILL.md) before use. Pin a trusted Git commit for reproducible installs.
