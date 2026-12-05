---
name: Parallax Dev
alwaysApply: false
description: Depth-driven parallax pages and app screens — depths, budgets, accessibility, delivery gates
---

# Parallax Dev (M4.rduk edition)

Canonical skill: `SKILL.md` · cross-tool summary: `AGENTS.md` · detail: `references/`.

- Exactly one motion engine; two writing `transform` on one element causes judder.
- Depth numbers: back 4–20 px, mid 20–50 px, front 60–140 px, per-letter 15–50 px; pointer lerp 0.06–0.10; scene tilt ≤ 3°, cards ≤ 12°.
- Scroll parallax: blocks 0.02–0.08, hero planes 0.3–0.8, at most ~10% of viewport height per screen.
- Animate only `transform` and `opacity`, from CSS custom properties (`--tx/--ty/--rx/--ry/--dy`).
- One `requestAnimationFrame` loop; measure once, never inside the loop; `will-change` sparingly.
- `prefers-reduced-motion: reduce` ⇒ no loop, everything visible, identical layout.
- Full-height heroes use `100svh`; fixed nav needs `scroll-margin-top`.
- Budgets: page ≤ 500 KB, JS ≤ 100 KB gzip, LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1.
- Six gates before done: CI/CD, unit, end-to-end, UI, performance, security proof — evidence or "not run, because …".
- Free, openly licensed dependencies only.
