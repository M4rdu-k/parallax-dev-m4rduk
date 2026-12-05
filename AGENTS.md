# AGENTS.md — Parallax Dev (M4.rduk edition)

Operating rules for any coding agent working on depth-driven, scroll-reactive sites or app screens. Free-only. Self-contained; deeper detail in `references/`.

## When this applies

Any page, hero, section or app screen that should feel deep, cinematic or physically reactive — and any audit of one that already exists.

## Build order

1. One sentence: the promise the hero must communicate.
2. Plain semantic HTML first; the page must read completely with all motion off.
3. Exactly **one** motion engine (hand-rolled by default; never two writing `transform` on the same element).
4. 5–8 depth planes, `data-depth` per layer, `data-scroll` only where needed.
5. Tune one axis at a time; then content in story order (promise → proof → detail → invitation).
6. Run the six delivery gates; fix failures at the cause.
7. Publish with versioned assets (`?v=N`), then re-check the live URL.

## Depth numbers (do not invent your own)

- Pointer: back 4–20 px · mid 20–50 px · front 60–140 px · per-letter 15–50 px
- Ease with lerp 0.06–0.10 per frame; never assign pointer position directly
- Scene tilt ≤ 3°; cards ≤ 12°
- Scroll: blocks 0.02–0.08 · hero planes 0.3–0.8 · ≤ ~10% viewport height per screen
- Below ~1000 px width, halve or drop pointer depths (no hover on touch)
- Pinned scenes: 1.5–3 screens of scroll

## Hard rules

- Animate **only** `transform` and `opacity`.
- Compose transforms from CSS variables (`--tx/--ty/--rx/--ry/--dy`); never overwrite `style.transform` inline.
- Cache geometry in `measure()`; no `getBoundingClientRect()` inside the loop; one `requestAnimationFrame` loop per page.
- `will-change` sparingly, on few nested elements, toggled from script — never on `body`.
- `prefers-reduced-motion: reduce` ⇒ no loop, all content visible, identical layout.
- CSS scroll-driven animations only inside `@supports ((animation-timeline: view()) and (animation-range: entry))`.
- Full-height heroes use `100svh`. Fixed nav needs `scroll-margin-top`.
- Budgets: page ≤ 500 KB · JS ≤ 100 KB gzip · LCP ≤ 2.5 s · INP ≤ 200 ms · CLS ≤ 0.1.

## Six delivery gates — all six, sized to the work

1. **CI/CD** — pipeline from the lockfile, red blocks merge.
2. **Unit** — the branching logic actually tested.
3. **End-to-end** — Playwright on the paths that matter; zero console errors.
4. **UI** — axe clean, keyboard pass, reduced-motion pass, 360/768/1440 px.
5. **Performance** — budgets plus before/after numbers.
6. **Security proof** — dependency audit, secret scan, headers, input handling.

A gate is passed only if it ran and the output is shown. Report "not run, because …" instead of implying green.

## Improving an existing page

Propose one edit → probe baseline and candidate on the same check → keep only what the contrast explains → record the lesson. Never redecorate by taste, never bundle changes, never weaken a test to make a number look good.

## Free-only

MIT/Apache-2.0 libraries, free hosting, free fonts, free tooling. Anything with an unconfirmed licence stays out. See `references/repo-catalogue.md` for the verified list and the deliberately excluded ones.
