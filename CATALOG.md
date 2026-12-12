# BUBU Brain skill catalog

[Install a released skill](README.md) · [Original PDF with full descriptions](Skill_Catalog_Public.pdf) · [Search existing requests](https://github.com/bubu-brain-com/skills/issues?q=is%3Aissue%20skill%20request)

**Package update (12 December 2026)** - [uMem REST API](skills/umem-rust-core-rest-api/) is now 3.0.3-mrna. The snapshot below preserves the original PDF versions.

**11 December 2026** · 38 skills · 9 families · 3 released · 35 in use

**Released** names link to complete packages. **In use** means the skill is used internally and has no public package here. Versions describe skill lineages, independent of server and client versions.

## Vote for the next release

Add a 👍 reaction to an existing request or [open a release request](https://github.com/bubu-brain-com/skills/issues/new?title=Skill%20request%3A%20) with the exact catalog name, your agent and one example task. Use fictional data. Votes help prioritize packaging.


## Memory & Knowledge (BUBU Brain)

| Skill | Version | Status | Purpose |
| --- | --- | --- | --- |
| bubu_brain | 2.0.0-mrna | In Use | Long-term memory management |
| bubu-brain-recall-workflow | 2.2.0-mrna | In Use | Time-first recall with bounded context |
| [umem-rust-core-rest-api](skills/umem-rust-core-rest-api/) | 3.0.2-mrna | Released | Memory storage, retrieval and ledger checks via REST |
| [bubu-data-mcp](skills/bubu-data-mcp/) | 2.0.0-mrna | Released | File vault and repository operations over MCP |
| checkpoint | 1.0.0-mrna | In Use | Save a checkpoint for resuming work |

## Skill System & Meta (PIA-mRNA)

| Skill | Version | Status | Purpose |
| --- | --- | --- | --- |
| [pia-mrna-skill-system](skills/pia-mrna-skill-system/) | 1.1.0-mrna | Released | Build, migrate and audit modular skills |
| skill-creator | 2.0.0-mrna | In Use | Author skills using the PIA-mRNA pattern |
| test-mrna-skill | 2.0.0-mrna | In Use | Validate skills and test integrations |
| suggest | 2.0.0-mrna | In Use | Recommend skills based on recurring patterns |
| playbook_creator | 2.0.0-mrna | In Use | Write multi-step playbooks |

## Agent Efficiency

| Skill | Version | Status | Purpose |
| --- | --- | --- | --- |
| dna | 2.0.0-mrna | In Use | Plan tasks with a small token budget |
| token_optimization | 2.0.0-mrna | In Use | Optimize prompts and token usage |
| token-sparend | 2.0.0-mrna | In Use | Compress context for efficient execution |
| ollama_rate_limiter | 2.0.0-mrna | In Use | Manage Ollama API request rates |

## Communication

| Skill | Version | Status | Purpose |
| --- | --- | --- | --- |
| cambium | 2.0.0-mrna | In Use | Coordinate BUBU Brain communication |
| telegram-integration | 2.0.0-mrna | In Use | Connect Telegram bots and webhooks |

## Security & Compliance

| Skill | Version | Status | Purpose |
| --- | --- | --- | --- |
| security | 2.0.0-mrna | In Use | Review and harden system settings |
| security-audit | 2.0.0-mrna | In Use | Audit configurations and vulnerabilities |
| security-check | 2.0.0-mrna | In Use | Run recurring system security checks |
| security-konzept | 2.0.0-mrna | In Use | Design access controls for customer chats |
| legal_compliance_guardian | 2.0.0-mrna | In Use | Review GDPR compliance |

## Cloud, Deploy & Data

| Skill | Version | Status | Purpose |
| --- | --- | --- | --- |
| deployment | 2.0.0-mrna | In Use | Manage development-to-production deployments |
| hetzner_cloud_vm | 2.0.0-mrna | In Use | Provision Hetzner Cloud virtual machines |
| ssh-vm-connector | 2.0.0-mrna | In Use | Connect to virtual machines over SSH |
| database-migration | 2.0.0-mrna | In Use | Plan and verify database migrations |

## Diagnostics & Quality

| Skill | Version | Status | Purpose |
| --- | --- | --- | --- |
| analyse | 2.0.0-mrna | In Use | Identify gaps between actual and expected behavior |
| api-verifier | 2.0.0-mrna | In Use | Check API behavior and rate limits |
| design-audit | 2.0.0-mrna | In Use | Review architecture, code quality and performance |
| error_handling | 2.0.0-mrna | In Use | Plan retries, recovery and logging |
| login-debug | 2.0.0-mrna | In Use | Diagnose authentication and session issues |
| master_chief | 2.0.0-mrna | In Use | Explain and debug code step by step |

## Workflow & Governance

| Skill | Version | Status | Purpose |
| --- | --- | --- | --- |
| pipeline-kanban | 2.0.0-mrna | In Use | Track work on a Kanban board |
| version-discipline | 2.0.0-mrna | In Use | Apply semantic versioning and Git conventions |
| version_system_navigator | 2.0.0-mrna | In Use | Navigate version history and releases |
| transfer | 2.0.0-mrna | In Use | Plan FOOBSY legacy upgrades |
| acp_context_preparator | 2.0.0-mrna | In Use | Prepare context for agent execution |

## Research

| Skill | Version | Status | Purpose |
| --- | --- | --- | --- |
| brave_search | 2.0.0-mrna | In Use | Integrate privacy-focused web search |
| auto_research | 2.0.0-mrna | In Use | Automate research from query to results |
