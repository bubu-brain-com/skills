# Review release evidence

Before publishing, validate YAML, routing, link targets and exact file inventory. Scan every file for secrets, internal identifiers, absolute paths and personal data. Inspect executable files manually. Check word budgets, the anchor and all digests. Test a clean install in an isolated directory and require a modified guide to fail verification. Record the version, commit, file counts and actual results outside the package. Mark untested integrations explicitly. Stop on any failure. A successful build alone cannot validate behavior or permissions.
