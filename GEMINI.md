# Parallax Dev — M4.rduk edition (Gemini CLI)

Canonical instructions: `SKILL.md`. Cross-tool summary: `AGENTS.md`. References: `references/`.

## Rules for depth-driven work

1. Write the one-sentence promise the hero must communicate; motion serves it or gets cut.
2. Semantic HTML first — the page must read fully with all motion off.
3. Exactly one motion engine. Hand-rolled by default; never two writing `transform` on the same element.
4. 5–8 planes with `data-depth`; `data-scroll` only where a layer should drift.
5. Use these numbers: back 4–20 px, mid 20–50 px, front 60–140 px, per-letter 15–50 px, lerp 0.06–0.10, scene tilt ≤ 3°, cards ≤ 12°, scroll blocks 0.02–0.08, hero planes 0.3–0.8.
6. Animate only `transform` and `opacity`; compose them from CSS custom properties.
7. Honour `prefers-reduced-motion` by removing motion entirely, not by shortening it.
8. Stay inside the budget: page ≤ 500 KB, JS ≤ 100 KB gzip, LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1.
9. Finish with the six delivery gates — CI/CD, unit, end-to-end, UI, performance, security proof — and report honestly what did not run.
10. Every change is one edit, one measurement, keep only what the evidence supports.

Everything recommended is free and openly licensed. Anything with an unconfirmed licence stays out.
