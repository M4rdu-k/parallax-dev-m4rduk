---
name: parallax-dev
license: MIT
metadata:
  version: 1.0.0
description: Build and audit depth-driven, scroll-reactive websites and app screens — layered pointer parallax, scroll-stepped scenes, pinned sections, momentum scrolling, WebGL planes. Contains the build procedure, the depth numbers that read correctly, the patterns award-winning sites use, performance budgets tied to Core Web Vitals, WCAG motion rules, six delivery gates (CI/CD, unit, end-to-end, UI, performance, security proof) and the Harness² Propose-Probe-Compose improvement loop. Everything recommended is free and openly licensed. Use when a page or app screen should feel deep, cinematic or physically reactive, or when an existing one needs auditing.
---

# Parallax Dev — M4.rduk edition

Parallax is differential displacement: layers that move by different amounts so the eye infers distance. Everything here keeps that displacement smooth, meaningful and cheap.

**Free-only rule:** openly licensed code (MIT/Apache-2.0), free hosting, free fonts, free embeds, free checks. No paid plugins, subscriptions, trials or "free for personal use" traps.

**Evidence rule:** a change counts only when a measurement confirms it. Use the Harness² loop in §8 and report what actually ran.

## 1. Build procedure

1. **Write the promise first.** One sentence the hero must communicate. Motion that doesn't serve it gets cut.
2. **Structure in plain HTML.** Sections, ordered headings, real links, real text. The page must be complete and readable with all motion off.
3. **Pick exactly one motion engine.** Hand-rolled (default, zero deps) or one library. Never two on the same element.
4. **Build 5–8 depth planes** with `data-depth`; add `data-scroll` only where a layer should also drift.
5. **Tune one axis at a time** with the numbers in §3. Check 1440 px, 390 px, then reduced motion.
6. **Add content in story order**: promise → proof → detail → invitation. Alternate quiet and loud sections.
7. **Run the six delivery gates** (§7) and fix what fails.
8. **Publish, then re-check the live URL** with versioned assets (`styles.css?v=N`).

## 2. Tool choice

| Goal | Use | Notes |
|---|---|---|
| Hero depth | Hand-rolled engine (`references/vanilla-parallax-engine.md`) | ~80 lines, no deps. Default. |
| Scroll parallax, no JS | CSS `animation-timeline` (`scroll()`/`view()`) | Baseline Oct 2026: Chrome/Edge 115+, Safari 26+, Firefox 159+. |
| Scrubbed timelines, pinning | Motion (MIT), anime.js (MIT) | GSAP is free of charge now but not OSI-licensed. |
| Momentum scroll | Lenis (MIT) | Drive effects from its scroll value. |
| 3D / shaders | three.js (MIT), r3f (MIT), curtains.js (MIT) | One shader plane first. |
| Hover depth | atropos (MIT), vanilla-tilt.js (MIT) | Touch-friendly. |
| Element parallax | rellax (MIT), basicScroll (MIT) | basicScroll writes CSS vars. |
| Reveals | IntersectionObserver + class, AOS (MIT) | Don't ship a scroll library for fades. |
| Text splitting | Splitting (MIT) | Then animate letters yourself. |

Full catalogue: `references/repo-catalogue.md`.

## 3. Numbers

Pointer parallax (1400×900): back 4–20 px · mid 20–50 px · front 60–140 px · per-letter 15–50 px · lerp 0.06–0.10 · scene tilt ≤ 3° · cards ≤ 12° · halve or drop depths below ~1000 px width.

Scroll parallax: content blocks 0.02–0.08 × distance from viewport centre · hero planes 0.3–0.8 · max ~10% of viewport height displacement per screen of scroll · grid stagger ~0.006 · pinned scenes 1.5–3 screens.

## 4. What winning sites do

- Rhythm, not constant spectacle — when every section is a "moment", usability drowns (Dropbox Brand Guidelines case study).
- Type carries the design; motion supports it.
- One framed 3D scene beats full-bleed (Lusion keeps 3D inside a card so nav and headline stay readable).
- Heavy assets wait for a deliberate click (Bruno Simon's gate).
- The stack barely matters: on Awwwards' Site of the Day board, 16/31 used the same animation library; what separates winners is the craft on top.
- Navigation and orientation survive the theatre.

## 5. Performance

- Animate only `transform` and `opacity`.
- Compose transforms from CSS custom properties (`--tx/--ty/--rx/--ry/--dy`) so hover, reveal and tilt never fight an inline `style.transform`.
- Prefer CSS scroll-driven animations; guard with `@supports ((animation-timeline: view()) and (animation-range: entry))` — the `animation-range` part is required, partial implementations pass a bare check. Declare `animation-timeline`/`animation-range` **after** the `animation` shorthand or it resets them. Don't ship `scroll-timeline-polyfill`.
- Cache geometry in `measure()`; never `getBoundingClientRect()` inside the loop. One rAF loop per page.
- `will-change` is a last resort (MDN): few elements, deeply nested, toggled from script. Never on `body`.
- iOS Safari: use `position: sticky` for scroll-coupled effects; `background-position` parallax stutters.
- Lazy-load iframes/video/textures; keep the first screen dependency-free.
- WebGL: cap `devicePixelRatio` at 2, pause offscreen, dispose textures.
- Budget: total ≤ 500 KB, JS ≤ 100 KB gzip, LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 (75th percentile). Reserve embed space with `aspect-ratio`.
- Full-height heroes use `100svh`, not `100vh`.

## 6. Accessibility (non-negotiable)

- `prefers-reduced-motion: reduce` → no loop, everything visible, identical layout (WCAG 2.3.3 AAA).
- Motion never carries information.
- Pointer effects additive: complete design without moving the mouse.
- Contrast checked at the worst frame of any moving background; add a scrim.
- No oscillation faster than ~3 Hz near large areas.
- Visible `:focus-visible`, skip link as first tab stop, never focus-trapped, nothing revealed only on hover.
- Tap targets ≥ 44 px; fixed nav needs `scroll-margin-top`.
- Anything auto-moving beyond 5 s needs a pause control (WCAG 2.2.2).

## 7. Delivery gates

Every build reports these six, with evidence:

1. **CI/CD** — lockfile install → lint/typecheck → unit → build → e2e → UI → perf → security → preview deploy. Red blocks merge.
2. **Unit** — the branching logic (maths, parsers, formatters, reducers).
3. **End-to-end** — Playwright on the paths that lose you a customer; zero console errors.
4. **UI** — axe-core clean, keyboard pass, reduced-motion pass, 360/768/1440 px, computed contrast.
5. **Performance** — Lighthouse budgets and before/after numbers for any claimed speed-up.
6. **Security proof** — dependency audit, secret scan incl. git history, SAST, input handling, observed response headers.

Report format: one line per gate, then everything that could **not** run and why. `references/delivery-gates.md` has commands and the CI template.

## 8. Improvement loop (Harness²)

For any change to an existing page:

1. **Propose** one invariant edit and one domain edit — never bundled.
2. **Probe** baseline + candidate on the same task, same check, transcripts saved.
3. **Compose** from the behavioural contrast: keep edits that explain the difference, drop the rest, re-run once.
4. **Record** the lesson with its evidence so the next task starts smarter.

Free measurements: unit tests, the audit script in `tools/audit.py`, Lighthouse, axe, your own before/after numbers. `references/harness-loop.md` has the detail.

## 9. Verification checklist

1. Weight: gzip total, external requests, every iframe lazy.
2. Structure: no heading skips, no duplicate ids, no dead anchors, one `h1`.
3. Motion: one rAF loop; reduced-motion branch exists; smooth scroll reset under it.
4. Contrast: computed ratios for body, muted text, button text.
5. Keyboard: `:focus-visible` present, skip link first, no `outline: none` without replacement.
6. Manual: 4× CPU throttle for long frames; toggle reduced motion; resize 360→1600; mouse-leave settles; hard-refresh shows no untransformed flash.
7. Live: fetch the published URL and confirm the new content and versioned asset URLs are served.

---

MIT © M4RDUK. Sources: `references/sources.md`.
