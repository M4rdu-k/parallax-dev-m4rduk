# The improvement loop (Harness², free path)

Based on Google Research's Harness² — *Recursive Agent Harnessing for an Open World* (arXiv:2610.14224, Apache-2.0). The method is free; the research benchmarks cost money and are out of scope here.

A **harness** is everything around the model that lets it act: instructions, guardrails, memory, tools, skills, subagents. **Harnessing** is improving that harness with the model fixed.

## Propose → Probe → Compose

1. **Propose** one *invariant* edit (helps any task) and one *domain* edit (specific to this job). Never bundle two changes in one candidate.
2. **Probe** the baseline and each candidate on the same task, same check, saving the output of each.
3. **Compose** from the behavioural contrast: what did the baseline do that the candidate did not, and the reverse? Keep only edits whose effect explains the difference. Re-run once to confirm.
4. **Record** the lesson plus its evidence in a persistent notes file. The library, not the single result, is the asset.

## Applying it to a page

- Baseline: run `tools/audit.py`, Lighthouse, axe, and record the numbers.
- One candidate per round: e.g. add `:focus-visible`, or drop a layer depth from 96 to 62.
- Probe: re-run the same checks; note both the metric change and any regression.
- Keep only if the target metric improves and nothing else regresses. Otherwise revert and try the next candidate.

## The eight slots (a checklist worth running even without tooling)

Context: system prompt · guardrails · memory · skills. Tool interface: tool guidance · scripts. Orchestration: subagents. Middleware: plugins. Empty slots are usually the finding.

## Free signal, always

Unit tests, the audit script, Lighthouse, axe, gzip byte counts, diffs against a known-good render, or the user's own pass/fail judgement. Never sign up for a paid tier to make a loop run.

## Traps

- Bundled edits teach nothing.
- No baseline means no attribution.
- Judge drift: scores from different judges are not comparable — prefer deterministic checks.
- A one-off dressed up as an experiment: if the check could not be stated first, just do the task.
