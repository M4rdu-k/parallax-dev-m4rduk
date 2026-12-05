# Contributing

Fork it, improve it, open a pull request. Two rules:

1. **Free only.** Anything added must be MIT/Apache-2.0 (or equally open) and verified against the repository. Unconfirmed licences stay out.
2. **Evidence only.** A practice change needs a reason and, where possible, a number: a source link, a measurement, or a browser-support fact from a primary source.

## Before you open a PR

```bash
python3 tools/check-skill.py                     # required files, frontmatter, dead links
python3 tools/audit.py examples/               # sanity-check the example
```

CI runs both. Keep edits surgical — one concern per pull request.

## What belongs here

- New platform adapters (a rules file for a tool that isn't covered yet).
- Corrections to browser support, thresholds or licences, with the source.
- Better free checks in `tools/`, or improved copy in the references.
- Real-world examples in `examples/` that stay dependency-free.

## What does not

- Paid tools, trials or "freemium" dependencies.
- Benchmarks or claims without a source.
- SEO/marketing padding in the skill text: it is read by agents, so signal beats prose.

MIT © M4RDUK.
