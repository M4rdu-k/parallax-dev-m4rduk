# Where these practices come from

Checked 2026-12-05. Re-verify time-sensitive facts (browser support, thresholds) before quoting them.

## Platform guidance

- **Chrome for Developers — Build a Parallax Effect on Scroll** <https://developer.chrome.com/docs/modern-web-guidance/guides/ui-behaviors/parallax-scroll-effects> — wrapper + layers + `view-timeline`; stagger with keyframes or `animation-range`; `@supports ((animation-timeline: view()) and (animation-range: entry))`; declare `animation-timeline` after the shorthand; avoid `scroll-timeline-polyfill`; compositor-only properties; reduced motion.
- **Chrome for Developers — Performant Parallaxing** <https://developer.chrome.com/blog/performant-parallaxing> — no scroll events or `background-position`; CSS 3D transforms; `position: sticky` for Mobile Safari.
- **web.dev — Parallaxin'** <https://web.dev/articles/speed-parallax> — full-screen paints and multiple layouts per frame are what kill parallax; translate existing elements; a fixed canvas is a third option.
- **web.dev — Animations and performance** <https://web.dev/articles/animations-and-performance> — layout/paint-triggering properties are the expensive ones.
- **MDN — `will-change`** <https://developer.mozilla.org/en-US/docs/Web/CSS/will-change> — "use as a last resort"; not on `body`; toggle from script; overuse costs memory and slows rendering.
- **MDN — Scroll-driven animations** <https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scroll-driven_animations/Timelines> — CSS timelines avoid main-thread scroll listeners.

## Accessibility

- **WCAG 2.2 SC 2.3.3 Animation from Interactions (AAA)** <https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions> — interaction-triggered motion must be disableable unless essential.
- **WCAG 2.2 SC 2.2.2 Pause, Stop, Hide (A)** — auto-moving content over 5 s needs a pause control.
- **Chrome Modern Web Guidance — Motion / Scrollytelling** <https://developer.chrome.com/docs/modern-web-guidance/guides/ui-behaviors/motion> — pause mechanisms; scroll-driven animations instead of JS listeners.

## Browser support

Scroll-driven animations reached **Baseline Newly available on 2026-10-27**: Chrome/Edge 115+, Firefox 159+, Safari 26+/iOS 26+, ~89% global (caniuse `wf-scroll-driven-animations`; web.dev platform blog October 2026). Scroll-*triggered* animations (`animation-trigger`) remain unsupported in Safari and Firefox.

## Performance thresholds

Core Web Vitals, good at the 75th percentile: **LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1** (web.dev/vitals; Search Console help). INP replaced FID in March 2024.

## Design and craft

- **NN/G — Scrolljacking 101** <https://www.nngroup.com/articles/scrolljacking-101> — short scrolljacks with functional value are tolerated; long ones cost orientation.
- **Awwwards — Dropbox Brand Guidelines case study** <https://www.awwwards.com/case-study-dropbox-brand-guidelines.html> — "not every section needed to be its own moment"; rhythm, peaks and pauses; grounded navigation.
- **EXHIBITA — What Award-Winning Websites Are Built With** <https://exhibita.design/stack.html> — 31 Site-of-the-Day winners, Aug 2026: GSAP 16, animation 15, WebGL 13, 3D 10, scrolling 9; frameworks barely register.
- **Web Designer Wall — interactive sites breakdown** <https://webdesignerwall.com/trends/30-great-interactive-sites> — Lusion frames its 3D in a card; Bruno Simon gates heavy assets behind a click.
- **Awwwards — Mat Voyce case study** <https://www.awwwards.com/case-study-mat-voyce-designing-a-digital-home-for-a-kinetic-creative.html> — large SVG typography is expensive; split rendering to WebGL; test across devices.

## The agent loop

- **Google Research — Harness²: Recursive Agent Harnessing for an Open World** <https://github.com/google-research/harness2> · <https://arxiv.org/abs/2610.14224> · Apache-2.0. Research code, not an officially supported Google product.
