# Free parallax / scroll-motion repo catalogue

**Every entry is free to use.** Licences read from the GitHub API on 2026-12-05: MIT or Apache-2.0 only. Star counts from the same day. Nothing here needs a paid plan, an account, a trial or a card.

## Scroll engines & smooth scroll

| Repo | Stars | Licence | State | Use for |
|---|---|---|---|---|
| [darkroomengineering/lenis](https://github.com/darkroomengineering/lenis) | 17.6k | MIT | active | Momentum smooth scroll; expose `scroll` and drive other effects from it. |
| [locomotivemtl/locomotive-scroll](https://github.com/locomotivemtl/locomotive-scroll) | 8.9k | MIT | active | Smooth scroll + `data-speed`/`data-lag` out of the box. |
| [janpaepke/ScrollMagic](https://github.com/janpaepke/ScrollMagic) | 15.0k | MIT | legacy | Older scroll scenes; don't start new work on it. |
| [Prinzhorn/skrollr](https://github.com/Prinzhorn/skrollr) | 18.4k | MIT | archived 2018 | Historical reference only. |

## Element-level parallax

| Repo | Stars | Licence | Use for |
|---|---|---|---|
| [dixonandmoe/rellax](https://github.com/dixonandmoe/rellax) | 7.1k | MIT | `data-rellax-speed` scroll parallax, tiny, vanilla. |
| [electerious/basicScroll](https://github.com/electerious/basicScroll) | 3.6k | MIT | Scroll to CSS custom properties; avoids transform conflicts. |
| [geosigno/simpleParallax.js](https://github.com/geosigno/simpleParallax.js) | 2.2k | MIT | Parallax on images, vanilla + React. |
| [jscottsmith/react-scroll-parallax](https://github.com/jscottsmith/react-scroll-parallax) | 3.0k | MIT | React hooks/components for scroll parallax. |
| [michalsnik/aos](https://github.com/michalsnik/aos) | 28.0k | MIT | Data-attribute reveals (not true parallax). |

## Motion engines

| Repo | Stars | Licence | Use for |
|---|---|---|---|
| [juliangarnier/anime](https://github.com/juliangarnier/anime) | 75.5k | MIT | Small timeline/easing engine, SVG-friendly. |
| [motiondivision/motion](https://github.com/motiondivision/motion) | 36.1k | MIT | Motion One / Framer Motion: `scroll()` progress, springs, React. |
| [theatre-js/theatre](https://github.com/theatre-js/theatre) | 13.2k | Apache-2.0 | Sequenced keyframes and a visual editor for 3D/DOM scenes. |
| [barbajs/barba](https://github.com/barbajs/barba) | 13.0k | MIT | Page transitions that keep scroll continuity. |

**GSAP** ([greensock/GSAP](https://github.com/greensock/GSAP), 31.8k): free of charge for every use since the 2025 Webflow acquisition, all plugins included, no paid tier. It is not OSI-licensed, so it is listed for completeness rather than as the default; reach for Motion or anime.js for a pure MIT stack.

## 3D, WebGL and canvas

| Repo | Stars | Licence | Use for |
|---|---|---|---|
| [mrdoob/three.js](https://github.com/mrdoob/three.js) | 120.3k | MIT | Full 3D scenes, shaders, particle fields. |
| [pmndrs/react-three-fiber](https://github.com/pmndrs/react-three-fiber) | 34.2k | MIT | three.js as React components. |
| [pmndrs/drei](https://github.com/pmndrs/drei) | 10.2k | MIT | Helpers for r3f (controls, materials, loaders). |
| [pixijs/pixijs](https://github.com/pixijs/pixijs) | 49.0k | MIT | Fast 2D WebGL/WebGPU rendering. |
| [martinlaxenaire/curtainsjs](https://github.com/martinlaxenaire/curtainsjs) | 1.8k | MIT | DOM elements as WebGL planes. |
| [airbnb/lottie-web](https://github.com/airbnb/lottie-web) | 32.8k | MIT | After Effects playback for hero loops. |

## Micro-interaction

| Repo | Stars | Licence | Use for |
|---|---|---|---|
| [nolimits4web/atropos](https://github.com/nolimits4web/atropos) | 3.6k | MIT | 3D parallax hover cards, touch-friendly. |
| [micku7zu/vanilla-tilt.js](https://github.com/micku7zu/vanilla-tilt.js) | 4.0k | MIT | Lightweight tilt (repo path includes `.js`). |
| [shshaw/Splitting](https://github.com/shshaw/Splitting) | 1.8k | MIT | Split text into chars/words for per-letter depth. |
| [Cuberto/mouse-follower](https://github.com/Cuberto/mouse-follower) | 0.8k | MIT | Custom cursor with magnetic hover. |

## Left out because the licence is not free

| Not free / unconfirmed | Use instead |
|---|---|
| `mattdelacdev/WOW` (no licence file) | AOS (MIT) or IntersectionObserver |
| `jlmakes/scrollreveal` (no licence file; older versions GPL/commercial) | AOS (MIT) |
| `lukePeavey/SplitType` (no licence file) | Splitting (MIT) |
| `oframe/ogl` (no licence file) | three.js (MIT) or curtains.js (MIT) |
| `metafizzy/zdog` (no licence file) | CSS 3D transforms, or three.js (MIT) |

Treat "no licence file" as "not free to reuse".

## No dependency at all

- **IntersectionObserver + CSS classes** — reveals and scroll-progress flags.
- **`position: sticky`** — pinned scenes without a library.
- **CSS scroll-driven animations** — Baseline newly available Oct 2026 (Chrome/Edge 115+, Safari 26+, Firefox 159+, ~89% global).
- **View Transitions API** — cross-page continuity where supported.
- **`perspective` + `translate3d` + custom properties** — a convincing multi-plane hero.
- **Canvas 2D + `requestAnimationFrame`** — particle fields, spirals, grain.

## The free stack around the code

Hosting: Cloudflare Pages/Workers free tier, GitHub Pages, Netlify free tier (static, no server bill). Libraries: npm or jsDelivr/unpkg. Fonts: system stack or OFL fonts (Inter, Space Grotesk, JetBrains Mono, Instrument Serif); never Adobe Fonts. Icons: Feather, Lucide, Bootstrap Icons (MIT). Images: Unsplash/Pexels licences, or self-generated gradients and SVG noise. Analytics: Cloudflare Web Analytics, self-hosted Plausible CE, or none. Audit tools: DevTools, Lighthouse, axe DevTools, WebAIM contrast checker.
