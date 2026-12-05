# Conventions — Parallax Dev (M4.rduk edition)

Use with Aider: `aider --read CONVENTIONS.md`.

## Depth-driven pages

- One motion engine. Two libraries writing `transform` on one element causes judder.
- Depth values: back 4–20 px, mid 20–50 px, front 60–140 px, per-letter 15–50 px; scene tilt ≤ 3°, cards ≤ 12°.
- Pointer values eased with lerp 0.06–0.10 per frame — never assigned directly.
- Scroll: content blocks 0.02–0.08 × distance from viewport centre; hero planes 0.3–0.8; never more than ~10% of viewport height per screen.
- Animate only `transform` and `opacity`, driven by CSS variables.
- Cache geometry once; one `requestAnimationFrame` loop; no `getBoundingClientRect()` in the loop.
- `prefers-reduced-motion: reduce` removes all motion and keeps the layout identical.
- Full-height heroes use `100svh`; fixed navs need `scroll-margin-top`.

## Before calling it done

Run and report six gates: CI/CD, unit tests, end-to-end tests, UI tests (axe + keyboard + reduced motion + 360/768/1440), performance budgets (LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1), and a security proof (dependency audit, secret scan, headers, input handling). Anything not run is reported as "not run, because …".

## Dependencies

Free and openly licensed only: MIT or Apache-2.0, verified. No paid plugins, trials or subscriptions.
