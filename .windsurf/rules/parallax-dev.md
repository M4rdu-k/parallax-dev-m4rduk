---
trigger: model_decision
description: Depth-driven parallax pages and app screens — layer depths, performance budgets, accessibility, six delivery gates
globs: ["**/*.html", "**/*.css", "**/*.js", "**/*.ts", "**/*.jsx", "**/*.tsx", "**/*.vue", "**/*.svelte"]
---

# Parallax Dev (M4.rduk edition)

Canonical skill: `SKILL.md` · cross-tool summary: `AGENTS.md` · detail: `references/`.

- One motion engine per element; never two writing `transform`.
- Depth: back 4–20 px · mid 20–50 px · front 60–140 px · per-letter 15–50 px · lerp 0.06–0.10 · tilt ≤ 3° scene, ≤ 12° cards.
- Scroll: blocks 0.02–0.08 · hero 0.3–0.8 · ≤ ~10% viewport height per screen.
- Animate only `transform`/`opacity`, composed from CSS variables; never inline `style.transform`.
- One rAF loop, cached geometry, no measurement inside the loop.
- `prefers-reduced-motion: reduce` disables motion and reveals everything.
- Budgets: page ≤ 500 KB · JS ≤ 100 KB gzip · LCP ≤ 2.5 s · INP ≤ 200 ms · CLS ≤ 0.1.
- Before done: CI/CD, unit, end-to-end, UI, performance, security proof — with evidence, or "not run, because …".
- Free and openly licensed dependencies only.
