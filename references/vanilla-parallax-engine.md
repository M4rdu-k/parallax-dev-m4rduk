# Dependency-free parallax engine

One rAF loop, eased pointer, per-plane depth, scroll drift, cached geometry, reduced-motion bail-out. About 80 lines and 3 KB. No library, no build step, no licence to check.

## Markup

```html
<section class="hero">
  <div class="scene" aria-hidden="true">
    <div class="layer" data-depth="16" data-scroll="0.06">stars</div>
    <div class="layer" data-depth="30" data-scroll="0.14">nebula</div>
    <div class="layer" data-depth="62" data-scroll="0.40">rings</div>
    <div class="layer" data-depth="124" data-scroll="0.72">chips</div>
  </div>
  <div class="hero-copy">
    <h1 class="title"><span data-depth="34">M</span><span data-depth="22">4</span></h1>
  </div>
</section>
```

`data-depth` is pointer displacement in px at full tilt. `data-scroll` is a multiplier on raw scrollY.

## CSS

```css
.hero { position: relative; overflow: clip; perspective: 1600px; }
.scene {
  position: absolute; inset: -8%;
  transform: rotateX(var(--scx, 0deg)) rotateY(var(--scy, 0deg));
}
.layer { position: absolute; inset: 0; transform-style: preserve-3d; }

.hero-copy {
  position: relative; z-index: 2;
  transform: perspective(1000px) rotateX(var(--hrx, 0deg)) rotateY(var(--hry, 0deg))
             translateY(var(--hy, 0px)) scale(var(--hs, 1));
  opacity: var(--ho, 1);
}

@media (prefers-reduced-motion: reduce) {
  .layer, .hero-copy { transform: none !important; }
}
```

## JS

```js
(() => {
  const reduced = matchMedia("(prefers-reduced-motion: reduce)");
  const planes = [...document.querySelectorAll("[data-depth]")];
  const hero = document.querySelector(".hero");
  const root = document.documentElement;
  const st = { tx: 0, ty: 0, x: 0, y: 0, scroll: window.scrollY, vh: innerHeight };

  addEventListener("pointermove", (e) => {
    st.tx = (e.clientX / innerWidth - 0.5) * 2;
    st.ty = (e.clientY / innerHeight - 0.5) * 2;
  }, { passive: true });

  addEventListener("pointerleave", () => { st.tx = 0; st.ty = 0; }, { passive: true });
  addEventListener("scroll", () => { st.scroll = scrollY; }, { passive: true });
  addEventListener("resize", () => { st.vh = innerHeight; }, { passive: true });

  const scale = () => Math.min(1, innerWidth / 1000); // soften on small screens

  function frame() {
    st.x += (st.tx - st.x) * 0.085;   // lerp 0.06–0.10
    st.y += (st.ty - st.y) * 0.085;

    for (const el of planes) {
      const d = parseFloat(el.dataset.depth || "0") * scale();
      const s = parseFloat(el.dataset.scroll || "0");
      el.style.transform =
        `translate3d(${(-st.x * d).toFixed(2)}px, ${(-st.y * d * 0.82 - st.scroll * s).toFixed(2)}px, 0)`;
    }

    if (hero) {
      hero.style.setProperty("--scx", (-st.y * 2.4).toFixed(2) + "deg");
      hero.style.setProperty("--scy", (st.x * 3).toFixed(2) + "deg");
    }

    root.style.setProperty("--hrx", (st.y * 5).toFixed(2) + "deg");
    root.style.setProperty("--hry", (-st.x * 5).toFixed(2) + "deg");

    const past = Math.min(1, st.scroll / (st.vh || 1));
    root.style.setProperty("--hy", (st.scroll * 0.18).toFixed(1) + "px");
    root.style.setProperty("--hs", (1 - past * 0.07).toFixed(3));
    root.style.setProperty("--ho", (1 - past * 0.55).toFixed(3));

    requestAnimationFrame(frame);
  }

  if (!reduced.matches) requestAnimationFrame(frame);
})();
```

## CSS-only parallax (Baseline since Oct 2026)

No JS where supported. The guard includes `animation-range`, which partial implementations fail:

```css
@supports ((animation-timeline: view()) and (animation-range: entry)) {
  .wrapper { view-timeline: --w; }
  .layer {
    animation: parallax linear both;
    animation-timeline: --w;       /* after the shorthand, or it is reset */
    animation-range: entry 25% exit calc(100% / sibling-count() * sibling-index());
  }
  @keyframes parallax { from { transform: translateY(var(--offset, 100px)); } }
}
@media (prefers-reduced-motion: reduce) { .layer { animation: none; } }
```

## Scroll-linked content drift

Cache offsets once, then offset each block by its distance from the viewport centre. Never measure inside the loop.

```js
let targets = [];
function measure() {
  for (const el of document.querySelectorAll("[data-drift]")) el.style.removeProperty("--dy");
  targets = [...document.querySelectorAll("[data-drift]")].map((el) => {
    const r = el.getBoundingClientRect();
    return { el, top: r.top + scrollY, h: r.height, speed: parseFloat(el.dataset.drift) };
  });
}
addEventListener("resize", measure, { passive: true });
addEventListener("load", measure);
document.fonts?.ready.then(measure);
measure();

// inside frame():
const mid = st.scroll + st.vh / 2;
for (const d of targets) {
  const dist = d.top + d.h / 2 - mid;
  d.el.style.setProperty("--dy", (dist * d.speed).toFixed(1) + "px");
}
```

```css
.reveal { transform: translateY(calc(var(--ty, 0px) + var(--dy, 0px))); }
```

## Card tilt (integrate, do not override)

```js
card.addEventListener("pointermove", (e) => {
  const r = card.getBoundingClientRect();
  const px = (e.clientX - r.left) / r.width - 0.5;
  const py = (e.clientY - r.top) / r.height - 0.5;
  card.style.setProperty("--ry", (px * 11).toFixed(2) + "deg");
  card.style.setProperty("--rx", (-py * 11).toFixed(2) + "deg");
  card.style.setProperty("--gx", ((px + 0.5) * 100).toFixed(1) + "%");
  card.style.setProperty("--gy", ((py + 0.5) * 100).toFixed(1) + "%");
}, { passive: true });
```

```css
.card {
  transform: perspective(900px) translateY(calc(var(--ty, 0px) + var(--dy, 0px) - var(--lift, 0px)))
             rotateX(var(--rx, 0deg)) rotateY(var(--ry, 0deg));
  transition: transform .4s cubic-bezier(.22,.68,.24,1), opacity .8s ease;
}
.card::after {
  background: radial-gradient(340px circle at var(--gx, 50%) var(--gy, 50%), rgba(255,255,255,.13), transparent 62%);
  opacity: 0; transition: opacity .35s ease;
}
.card:hover { --lift: 6px; }
.card:hover::after { opacity: 1; }
```

## Reveals

```js
const io = new IntersectionObserver((es) => {
  for (const e of es) if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
}, { threshold: 0.15, rootMargin: "0px 0px -6% 0px" });
document.querySelectorAll(".reveal, .card, .pop").forEach((el) => io.observe(el));
```

```css
.reveal, .card { opacity: var(--op, 1); transition: opacity .8s ease, transform .7s cubic-bezier(.22,.68,.24,1); }
.reveal.in, .card.in { --ty: 0px; --op: 1; }
```

## Adapting this

- Reveals on a wrapper, tilt on the child, or drive both from variables.
- Measure untransformed elements; clear `--dy` before re-measuring.
- One rAF loop for the page.
- Bail out entirely under `prefers-reduced-motion` and reveal all content.
- Halve or drop depths under ~760 px width.
- Ship it as one file: nothing to license, nothing to pin, no CDN that can go paid.
