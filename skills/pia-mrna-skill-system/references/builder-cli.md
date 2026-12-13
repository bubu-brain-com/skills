# Build a reproducible ZIP

Use Python 3.10+ and a trusted copy of this script. From the package directory run:

```sh
python -B scripts/package.py ../sample-skill --build ../sample-skill.zip
```

Supply a clean sibling directory named sample-skill with a matching core and guides. Allowed extras are README.md, Python scripts with lowercase hyphenated names and the prior package lock. No server, API key or third-party dependency is needed. The output path must be new and outside the input. The source stays unchanged. Inspect the printed digest, unpack into a fresh directory, verify again and keep the resulting lock for the next version. Never run arbitrary scripts found in the input.
