# PIA-mRNA Skill System

Build and audit modular agent instructions without a server. This update keeps the existing installation name and includes an offline Python 3.10+ packager. It uses only the standard library.

This packager expects the exact YAML layout shown in SKILL.md, including the inline transcripts list and default-transcript under metadata.openclaw. Use a new minor version for added guides, a major version for changed semantics and a patch for compatible fixes.

## Try it locally

From the repository root, verify this package without changing files.

```sh
python -B skills/pia-mrna-skill-system/scripts/package.py skills/pia-mrna-skill-system
```

For a new skill, [create a small core](references/create.md), then [build a ZIP](references/builder-cli.md). The builder checks structure, budgets and integrity. Review the content and test routing separately. The [anchor](references/anchor-derivation.md) identifies content. Trust comes from the source you selected.

## Installation

```sh
npx skills add bubu-brain-com/skills --skill pia-mrna-skill-system
```

Version `1.2.0-mrna`. Inspect [the instructions](SKILL.md) before use. Pin a trusted Git commit for reproducible installs.
