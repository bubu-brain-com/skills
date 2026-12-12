# Contributing to BUBU Brain Agent Skills

For a skill already listed as **In Use**, [vote or request packaging](CATALOG.md#vote-for-the-next-release). For a defect, [open an issue](https://github.com/bubu-brain-com/skills/issues/new) with the skill name, active version, agent, operating system, minimal sanitized example and expected versus observed behavior. Report security issues [privately](SECURITY.md).

## Build a package

1. Create a branch from main. Under skills/ create a lowercase kebab-case directory of at most 64 characters. Use [PIA-mRNA](skills/pia-mrna-skill-system/) as a working example.
2. Write SKILL.md with YAML frontmatter. Match name to the directory. In description, explain what the skill does and when to activate it in at most 1,024 characters. Include version and transcripts. License and compatibility are optional.
3. State one goal, trigger conditions, core rules, failure modes, boundaries and a verification checklist. Aim for about 400 core tokens. Stay within 500 lines and the approximate 4,000-token guard.
4. Put each task in a self-contained references/ guide of roughly 100–300 tokens. Include setup, one failure example and the desired behavior. Register each guide in the transcripts list and the intent table. Route each turn to at most one guide.
5. For hashing or schema checks, provide deterministic scripts without third-party dependencies. Never rely on a model to calculate a digest.

## Version and lock

Add new knowledge in a new guide and increment the minor version. Increment the major version for changed behavior or meaning. Retain prior versions in Git history. When replacing a guide, update routing and preserve existing lock history.

Maintain one &lt;name&gt;.lock.json per skill. Set activeVersion to the exact SKILL.md version. In the corresponding versions entry, record coreHash and every transcript path with SHA-256 digests of the original bytes. Include coreSha3_512 for consistency with the released packages. Follow the [verification guide](skills/pia-mrna-skill-system/references/verify.md) for anchors and integrity checks.

## Review before opening a pull request

- [ ] Include the applicable [security rules](SECURITY.md) in the skill. Remove secrets, local absolute paths, private hostnames and customer data.
- [ ] Test a normal request, a missing prerequisite and a request outside the permitted scope.
- [ ] Run the [validator](README.md#manual-installation-and-verification) from the repository root and check the diff for generated files.
- [ ] Update README package links and versions. Keep dated catalog snapshots identifiable and document any differences from current availability.
- [ ] Describe the behavior change, version decision, validation results and limitations in the pull request. Confirm that the GitHub Actions check passes.
