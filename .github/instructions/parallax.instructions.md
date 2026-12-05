---
applyTo: "**/*.{html,css,scss,js,jsx,ts,tsx,vue,svelte,astro}"
---

# Parallax and motion files

- One motion engine per element; never two libraries writing `transform` on one node.
- Depth: back 4–20 px, mid 20–50 px, front 60–140 px, per-letter 15–50 px; tilt ≤ 3° scene, ≤ 12° cards; pointer lerp 0.06–0.10.
- Animate `transform`/`opacity` only, composed from CSS variables; no inline `style.transform`.
- One `requestAnimationFrame` loop; geometry cached, never measured inside the loop.
- `prefers-reduced-motion: reduce` disables the loop and reveals everything.
- Budgets: page ≤ 500 KB, JS ≤ 100 KB gzip, LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1.
- Free and openly licensed dependencies only.
