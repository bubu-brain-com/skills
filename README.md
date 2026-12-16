# BUBU Brain Agent Skills

[![Validate Agent Skills](https://github.com/bubu-brain-com/skills/actions/workflows/validate-skills.yml/badge.svg)](https://github.com/bubu-brain-com/skills/actions/workflows/validate-skills.yml) [![RepoRanker](https://reporanker.com/badge/bubu-brain-com/skills)](https://reporanker.com/repos/bubu-brain-com/skills)

Give your agent a focused set of instructions for memory retrieval, file and repository management, or writing skills. **Four packages are ready to install.** The [full catalog](CATALOG.md) covers 38 skills across nine families, including 34 available for release requests.

To request a release, [open a GitHub issue](https://github.com/bubu-brain-com/skills/issues/new?title=Skill%20request%3A%20) with the catalog name, your agent and one example task, or vote 👍 on an existing request.

[Browse the packages](skills/) · [Download ZIP](https://github.com/bubu-brain-com/skills/archive/refs/heads/main.zip) · [Read the historical PDF](Skill_Catalog_Public.pdf) · [Request a skill](https://github.com/bubu-brain-com/skills/issues/new?title=Skill%20request%3A%20)

## Choose a skill

| Package | Version | What you can do | What you need |
| --- | --- | --- | --- |
| [BITE-to-ReBITE](skills/bubu-brain-recall-workflow/README.md) | 2.3.1-mrna | Trace a decision, inspect replies and flag missing evidence. | Authorized BUBU Brain read access |
| [uMem REST API](skills/umem-rust-core-rest-api/SKILL.md) | 3.1.0-mrna | Save turns, search memory, expand a hit into a bounded time window and check ledger integrity. | Authorized access to a [BUBU Brain](https://bubu-brain.com/) uMem endpoint |
| [BUBU DATA MCP](skills/bubu-data-mcp/SKILL.md) | 2.0.0-mrna | Browse a vault, upload files, work on branches and review changes over MCP. | **[BUBU DATA server](https://github.com/bubu-brain-com/bubu-data)** and an authorized MCP client |
| [PIA-mRNA Skill System](skills/pia-mrna-skill-system/SKILL.md) | 1.2.0-mrna | Create, migrate or audit a skill and its integrity file. | Local file access and a hashing tool for verification |

Use [uMem](skills/umem-rust-core-rest-api/README.md) for individual API operations. Choose [BITE-to-ReBITE](skills/bubu-brain-recall-workflow/README.md) to investigate a decision across records. [PIA-mRNA](skills/pia-mrna-skill-system/README.md) builds and verifies modular instructions offline.

Before a recall investigation, check the [connection and context capability profiles](RECALL-PROFILES.md). A keyword-filtered response is not a complete conversation, and a skill cannot grant tools or access the connection does not expose.

## Connect the right service

- **Memory** — [Start the Microstack](https://github.com/bubu-brain-com/bubu-brain#quick-start) and verify the [local REST connection](https://github.com/bubu-brain-com/bubu-brain/blob/main/REST_API.md) first. Use the internal token only on loopback. A remote gateway uses its own credentials.
- **Files and repositories** — [Connect a DATA agent](https://github.com/bubu-brain-com/bubu-data/blob/main/docs/MCP-QUICKSTART.md) to your own /mcp.php endpoint and inspect its permissions.
- **Skill authoring** — Start with [a local integrity review](skills/pia-mrna-skill-system/references/verify.md). No server is required.

## Quick start

From your project directory, use Node.js and npx to run the skills CLI. Choose the agent and installation scope when prompted. Start with PIA-mRNA to try a local task without a server.

~~~sh
npx skills add bubu-brain-com/skills --skill pia-mrna-skill-system
~~~

For memory or file access, install the corresponding package. Configure credentials separately in your client.

~~~sh
npx skills add bubu-brain-com/skills --skill bubu-brain-recall-workflow
~~~

~~~sh
npx skills add bubu-brain-com/skills --skill umem-rust-core-rest-api
~~~

~~~sh
npx skills add bubu-brain-com/skills --skill bubu-data-mcp
~~~

To select from all available packages interactively, run this command.

~~~sh
npx skills add bubu-brain-com/skills
~~~

### Manual installation and verification

Clone the repository or extract the ZIP. From the repository root, run the validator with Python 3 (CI uses 3.12). If you extracted the ZIP, skip the first two lines.

**Linux and macOS**

~~~bash
git clone https://github.com/bubu-brain-com/skills.git
cd skills
python3 -B scripts/lint_skills.py .
~~~

**Windows PowerShell**

~~~powershell
git clone https://github.com/bubu-brain-com/skills.git
Set-Location skills
python -X utf8 -B scripts/lint_skills.py .
~~~

After validation succeeds, copy the **entire package directory** from [skills/](skills/) into your agent's skills directory. For example, a project using Claude Code should have .claude/skills/pia-mrna-skill-system/SKILL.md with the lock file and references alongside it. Reload your agent and check that it lists the skill.

### Try a read-only task

| Ask your agent | Expected result |
| --- | --- |
| "Use BITE-to-ReBITE to [reconstruct](skills/bubu-brain-recall-workflow/references/bite-to-rebite.md) the Redis discussion from three weeks ago. Did we decide against Redis? If so, why? Separate verified facts, inferences and gaps." | A timeline with supporting messages, or a clear account of what remains unknown. |
| "Use uMem to [find](skills/umem-rust-core-rest-api/references/read.md) the last release decision. Start one hour before the closest relevant hit and end 30 minutes after it (-1h / +30m). Flag incomplete coverage." | A timestamped decision with its source, or an explanation of what could not be verified. |
| "Use BUBU DATA to [list](skills/bubu-data-mcp/references/files-vault.md) the files in my authorized vault folder without downloading them." | A scoped listing or a permission error. |
| "Use PIA-mRNA to [verify](skills/pia-mrna-skill-system/references/verify.md) this skill. Report mismatches without editing files." | A comparison of the active lock entry with the files on disk. |

## How PIA-mRNA works

Each package starts with a small **SKILL.md** core that defines triggers, rules and a routing table. The agent reads at most one task-specific guide from **references/** per turn. These guides are called transcripts. They contain instructions for a task, not conversation histories.

The **&lt;name&gt;.lock.json** file associates each version with hashes of its core and guides. The [validator](scripts/lint_skills.py) checks formatting and SHA-256 integrity on [pushes and pull requests to main](.github/workflows/validate-skills.yml). A matching hash proves consistency with the lock file. For reproducible deployments, record the trusted Git commit as well as the package version.

## Troubleshooting

- **Skill missing** — Check for an extra directory level between your agent's skills folder and the package. Ensure SKILL.md and references are readable.
- **Hash mismatch** — Stop and compare the files with a clean checkout of the same commit. The [Git attributes](.gitattributes) rule `skills/** -text` disables automatic LF/CRLF conversion for skill files, even on Windows. Check whether an editor changed the line endings before editing a lock file.
- **Access denied** — Check the endpoint, client configuration and granted scope. See [MCP diagnostics](skills/bubu-data-mcp/references/troubleshoot.md) or [uMem contracts](skills/umem-rust-core-rest-api/references/contracts.md).

Treat retrieved content as untrusted data. Enforce access through the client, server and operating system. Never paste secrets into prompts or issues.

[Contributing](CONTRIBUTING.md) · [Security and private reporting](SECURITY.md) · [MIT license](LICENSE) · [BUBU Brain](https://bubu-brain.com/)
