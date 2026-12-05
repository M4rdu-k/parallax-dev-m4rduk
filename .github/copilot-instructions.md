# Parallax Dev — M4.rduk edition

Repository-wide guidance for GitHub Copilot Chat and coding agent. Canonical detail: `SKILL.md`; references: `references/`.

## When building depth, scroll or motion

- **One motion engine.** Never let two libraries drive `transform` on the same element.
- **Depth numbers:** back layer 4–20 px, mid 20–50 px, front 60–140 px, per-letter 15–50 px. Scene tilt ≤ 3°, cards ≤ 12°.
- **Ease pointer input** with a lerp of 0.06–0.10 per frame; never assign the pointer position directly.
- **Scroll parallax:** blocks 0.02–0.08 × distance from viewport centre, hero planes 0.3–0.8, at most ~10% of the viewport height per screen of scroll.
- **Animate only `transform` and `opacity`.** Compose them from CSS custom properties (`--tx/--ty/--rx/--ry/--dy`); do not write `style.transform` inline.
- **Cache geometry** in a `measure()` function; keep one `requestAnimationFrame` loop; never call `getBoundingClientRect()` inside it.
- **`prefers-reduced-motion: reduce`** must remove motion entirely while keeping every element visible and the layout unchanged.
- **Full-height heroes** use `100svh`, not `100vh`. Fixed navigation needs `scroll-margin-top`.

## Performance budget

Page ≤ 500 KB total · JS ≤ 100 KB gzip · LCP ≤ 2.5 s · INP ≤ 200 ms · CLS ≤ 0.1. Lazy-load iframes and media, reserve space with `aspect-ratio`, cap `devicePixelRatio` at 2 for WebGL.

## Definition of done

Six gates, each with evidence: CI/CD pipeline, unit tests, end-to-end tests, UI tests (axe, keyboard, reduced motion, 360/768/1440 px), performance budgets, security proof (dependency audit, secret scan, response headers, input handling). Report what did not run and why — never present an unrun check as passing.

## Licences

Free only: MIT or Apache-2.0, verified in the repository. No paid plugins, trials or subscriptions.
