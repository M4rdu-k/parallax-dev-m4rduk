# Parallax Dev — M4.rduk edition

Canonical skill: `SKILL.md`. Cross-tool summary: `AGENTS.md`. References: `references/`.

## Non-negotiables

- One motion engine. Two libraries writing `transform` on the same element is the classic judder bug.
- Depth values: back 4–20 px, mid 20–50 px, front 60–140 px, per-letter 15–50 px; scene tilt ≤ 3°, cards ≤ 12°.
- Pointer eased with lerp 0.06–0.10 per frame; never assigned directly.
- Scroll: blocks 0.02–0.08 × distance from viewport centre; hero planes 0.3–0.8.
- Only `transform` and `opacity` animate; compose them from CSS custom properties.
- One `requestAnimationFrame` loop; cached geometry; no measurement inside the loop.
- `prefers-reduced-motion: reduce` removes motion and keeps the layout identical.
- Full-height heroes use `100svh`; fixed navs need `scroll-margin-top`.

## Delivery

Report six gates with evidence — CI/CD, unit, end-to-end, UI, performance, security proof — and state plainly anything that did not run. Budgets: page ≤ 500 KB, JS ≤ 100 KB gzip, LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1.

Free, openly licensed dependencies only.
