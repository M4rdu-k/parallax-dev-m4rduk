# Parallax Dev — M4.rduk edition (Claude Code)

Read and follow `SKILL.md` in this repository (or `.claude/skills/parallax-dev/SKILL.md` when installed as a skill). Deeper detail lives in `references/`.

When building or auditing anything that should feel deep, cinematic or scroll-reactive:

- **One motion engine per element.** Two things writing `transform` on the same node is the classic judder bug.
- **Depth:** back 4–20 px · mid 20–50 px · front 60–140 px · per-letter 15–50 px · lerp pointer 0.06–0.10 per frame · scene tilt ≤ 3° · cards ≤ 12°.
- **Animate only `transform` and `opacity`**, composed from CSS variables (`--tx/--ty/--rx/--ry/--dy`). Never overwrite `style.transform` inline.
- **One rAF loop**, geometry cached in `measure()`, `will-change` only where a measurement demands it.
- **`prefers-reduced-motion: reduce`** ⇒ no loop, everything visible, layout unchanged. Non-negotiable.
- **Budget:** page ≤ 500 KB · JS ≤ 100 KB gzip · LCP ≤ 2.5 s · INP ≤ 200 ms · CLS ≤ 0.1.
- **Six delivery gates** before calling anything done: CI/CD, unit, end-to-end, UI, performance, security proof. Say "not run, because …" rather than implying green.
- **Improvements** go through Propose → Probe → Compose: one edit, same check, keep only what the measurement confirms.
- **Free-only:** MIT/Apache-2.0 libraries and free tooling. No paid plugins, trials or subscriptions.

Report what ran, what passed, and what could not run. Never weaken a test to make a report look tidy.
