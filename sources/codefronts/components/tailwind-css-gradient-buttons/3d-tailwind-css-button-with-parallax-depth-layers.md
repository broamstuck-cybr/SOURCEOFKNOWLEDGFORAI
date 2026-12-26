---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-gradient-buttons/3d-tailwind-css-button-with-parallax-depth-layers/"
title: "3D Tailwind CSS Button with Parallax Depth Layers"
section: "components"
category: "tailwind-css-gradient-buttons"
category_name: "Tailwind CSS Gradient Buttons"
description: "A game-launch CTA built from three gradient layers at three Z-depths &mdash; a blurred back plate, the crisp face and a specular gleam &mdash; that parallax…"
has_js: "true"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: 3D Tailwind CSS Button with Parallax Depth Layers
Source: https://codefronts.com/components/tailwind-css-gradient-buttons/3d-tailwind-css-button-with-parallax-depth-layers/

A game-launch CTA built from three gradient layers at three Z-depths &mdash; a blurred back plate, the crisp face and a specular gleam &mdash; that parallax at different rates as the pointer moves, while the whole stage tilts toward the cursor. Twenty lines of JS write two custom properties and a data-releasing flag; utilities like [transform:translate3d(calc(var(--tgb10-dx)*8px),…)] and group-data-releasing/stage:ease-[cubic-bezier(.34,1.56,.64,1)] do the rest.
## HTML
```html
<section class="tgb-10 w-full min-h-svh grid place-items-center bg-tgb10-bg bg-[radial-gradient(70%_60%_at_15%_-10%,var(--color-tgb10-glow),transparent_70%),radial-gradient(60%_60%_at_100%_110%,var(--color-tgb10-glow2),transparent_70%)] px-4 py-14 font-tgb10-sans text-tgb10-ink antialiased" aria-label="3D Tailwind CSS button with parallax depth layers demo">
  <article aria-labelledby="tgb-10-title" class="w-full max-w-[29rem] rounded-[24px] bg-tgb10-card p-6 text-center shadow-tgb10-card ring-1 ring-tgb10-line sm:p-8">
    <p class="inline-flex items-center gap-2 text-[11px] font-bold tracking-[0.18em] text-tgb10-kick uppercase"><svg viewBox="0 0 16 16" width="13" height="13" aria-hidden="true" focusable="false"><path d="M8 1.5 14 5v6l-6 3.5L2 11V5l6-3.5Zm0 0V8m0 0 6-3M8 8 2 5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round"/></svg>Nightfall &middot; Season 4</p>
    <h2 id="tgb-10-title" class="mt-3 text-[26px] leading-[1.1] font-bold tracking-[-0.03em] text-balance">Drop in. The rift is open.</h2>
    <p class="mx-auto mt-3 max-w-[24rem] text-[14px] leading-relaxed text-tgb10-mut text-pretty">New map, three new operators and ranked crossplay on every platform. Free to play, no wipe.</p>
    <p class="mt-4 inline-flex items-center gap-2 rounded-full px-3 py-1.5 text-[12.5px] text-tgb10-mut tabular-nums ring-1 ring-tgb10-line"><span aria-hidden="true" class="size-1.5 rounded-full bg-tgb10-live shadow-[0_0_0_3px] shadow-tgb10-live/25"></span><b class="font-semibold text-tgb10-ink">182,406</b> players online</p>
    <div class="mt-6 [perspective:1000px]">
      <div id="tgb-10-stage" class="group/stage grid place-items-center rounded-2xl bg-tgb10-stage bg-[linear-gradient(var(--color-tgb10-grid)_1px,transparent_1px),linear-gradient(90deg,var(--color-tgb10-grid)_1px,transparent_1px)] bg-[length:22px_22px] bg-center px-4 py-12 ring-1 ring-tgb10-line [transform-style:preserve-3d] [transform:rotateX(calc(var(--tgb10-dy)*-7deg))_rotateY(calc(var(--tgb10-dx)*7deg))] transition-transform duration-300 ease-[cubic-bezier(.4,.2,.2,1)] data-releasing:duration-700 data-releasing:ease-[cubic-bezier(.34,1.56,.64,1)] motion-reduce:[transform:none] motion-reduce:transition-none">
        <button type="button" class="group/btn relative block h-16 w-60 max-w-full rounded-2xl [transform-style:preserve-3d] focus-visible:outline-2 focus-visible:outline-offset-8 focus-visible:outline-tgb10-ring">
          <span aria-hidden="true" class="pointer-events-none absolute inset-x-6 -bottom-5 h-6 rounded-full bg-tgb10-floor blur-lg [transform:translate3d(calc(var(--tgb10-dx)*-6px),calc(var(--tgb10-dy)*-4px),-40px)] transition-transform duration-200 ease-out group-data-releasing/stage:duration-700 group-data-releasing/stage:ease-[cubic-bezier(.34,1.56,.64,1)] motion-reduce:[transform:none]"></span>
          <span aria-hidden="true" class="pointer-events-none absolute inset-0 rounded-2xl bg-linear-135 from-tgb10-b1 via-tgb10-b2 via-55% to-tgb10-b3 opacity-70 blur-md [backface-visibility:hidden] [transform:translate3d(calc(var(--tgb10-dx)*4px),calc(var(--tgb10-dy)*4px),-18px)] transition-transform duration-200 ease-out group-data-releasing/stage:duration-700 group-data-releasing/stage:ease-[cubic-bezier(.34,1.56,.64,1)] motion-reduce:[transform:none] motion-reduce:opacity-0"></span>
          <span class="absolute inset-0 inline-flex items-center justify-center gap-2 rounded-2xl bg-[radial-gradient(60%_100%_at_50%_0%,rgb(255_255_255/0.22),transparent_60%),linear-gradient(135deg_in_oklab,var(--color-tgb10-c1)_0%,var(--color-tgb10-c2)_50%,var(--color-tgb10-c3)_100%)] text-[16px] font-bold tracking-[0.005em] text-white shadow-tgb10-face [backface-visibility:hidden] [text-shadow:0_1px_2px_rgb(0_0_30/0.3)] [transform:translate3d(calc(var(--tgb10-dx)*8px),calc(var(--tgb10-dy)*8px),0)] transition-transform duration-150 ease-out group-active/btn:[transform:translate3d(calc(var(--tgb10-dx)*8px),calc(var(--tgb10-dy)*8px),-6px)] group-data-releasing/stage:duration-700 group-data-releasing/stage:ease-[cubic-bezier(.34,1.56,.64,1)] motion-reduce:[transform:none]">
            <svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" focusable="false"><path d="M6.5 4.6v10.8a.8.8 0 0 0 1.2.7l8.6-5.4a.8.8 0 0 0 0-1.4L7.7 3.9a.8.8 0 0 0-1.2.7Z" fill="currentColor"/></svg>
            Play free now
          </span>
          <span aria-hidden="true" class="pointer-events-none absolute inset-x-[22%] top-2 h-4 rounded-full bg-[radial-gradient(60%_100%_at_50%_50%,rgb(255_255_255/0.6),transparent_70%)] blur-[3px] [backface-visibility:hidden] [transform:translate3d(calc(var(--tgb10-dx)*14px),calc(var(--tgb10-dy)*14px),14px)] transition-transform duration-100 ease-out group-data-releasing/stage:duration-700 group-data-releasing/stage:ease-[cubic-bezier(.34,1.56,.64,1)] motion-reduce:[transform:none]"></span>
        </button>
      </div>
    </div>
    <div class="mt-5 flex flex-wrap items-center justify-center gap-x-4 gap-y-2 text-[12px] text-tgb10-mut">
      <span>Move the cursor across the stage</span>
      <span aria-hidden="true" class="rounded-md px-2 py-0.5 font-tgb10-mono text-[11px] tabular-nums ring-1 ring-tgb10-line">x <span data-readout="x">+0.00</span> &middot; y <span data-readout="y">+0.00</span></span>
    </div>
  </article>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tgb10-bg: #eef1f8;
  --color-tgb10-bg: oklch(0.958 0.01 267.4);
  --color-tgb10-glow: #c7d2fe99;
  --color-tgb10-glow: oklch(0.87 0.062 274 / 0.6);
  --color-tgb10-glow2: #fbcfe880;
  --color-tgb10-glow2: oklch(0.899 0.059 343.2 / 0.5);
  --color-tgb10-card: #ffffff;
  --color-tgb10-card: oklch(1 0 0);
  --color-tgb10-stage: #f4f6fb;
  --color-tgb10-stage: oklch(0.973 0.007 268.5);
  --color-tgb10-grid: #dfe4f0;
  --color-tgb10-grid: oklch(0.919 0.017 267.8);
  --color-tgb10-ink: #0f172a;
  --color-tgb10-ink: oklch(0.208 0.04 265.8);
  --color-tgb10-mut: #55607a;
  --color-tgb10-mut: oklch(0.49 0.044 266.9);
  --color-tgb10-line: #dce2ee;
  --color-tgb10-line: oklch(0.912 0.018 264.5);
  --color-tgb10-kick: #0e7490;
  --color-tgb10-kick: oklch(0.52 0.094 223.1);
  --color-tgb10-live: #16a34a;
  --color-tgb10-live: oklch(0.627 0.17 149.2);
  --color-tgb10-c1: #4f46e5;
  --color-tgb10-c1: oklch(0.511 0.23 277);
  --color-tgb10-c2: #2563eb;
  --color-tgb10-c2: oklch(0.546 0.215 262.9);
  --color-tgb10-c3: #a21caf;
  --color-tgb10-c3: oklch(0.518 0.226 323.9);
  --color-tgb10-b1: #312e81;
  --color-tgb10-b1: oklch(0.359 0.135 278.7);
  --color-tgb10-b2: #1e3a8a;
  --color-tgb10-b2: oklch(0.379 0.138 265.5);
  --color-tgb10-b3: #701a75;
  --color-tgb10-b3: oklch(0.401 0.16 325.6);
  --color-tgb10-floor: #1e1b4b59;
  --color-tgb10-floor: oklch(0.257 0.086 281.3 / 0.35);
  --color-tgb10-ring: #5b4cf0;
  --color-tgb10-ring: oklch(0.538 0.234 279.1);
  --font-tgb10-sans: 'Sora', ui-sans-serif, system-ui, sans-serif;
  --font-tgb10-mono: 'JetBrains Mono', ui-monospace, monospace;
  --shadow-tgb10-card: 0 1px 2px oklch(0.25 0.04 265 / 0.06), 0 34px 70px -34px oklch(0.3 0.08 270 / 0.4);
  --shadow-tgb10-face: 0 22px 40px -18px oklch(0.5 0.22 280 / 0.55), inset 0 1px 0 oklch(1 0 0 / 0.3), inset 0 -2px 0 oklch(0.2 0.1 280 / 0.25);
}
/* Root rule: the full-bleed contract, plus the resting parallax inputs the script overwrites. */

.tgb-10 {
  width: 100%;
  min-height: 100svh;
  --tgb10-dx: 0;
  --tgb10-dy: 0;
}
/* Dark palette: arena navy; the face keeps its stops, the room and the kicker brighten. */

@media (prefers-color-scheme: dark) {
  .tgb-10:not([data-theme="light"]) {
    --color-tgb10-bg: #050914;
    --color-tgb10-bg: oklch(0.141 0.026 264.8);
    --color-tgb10-bg: oklch(0.141 0.026 264.8);
    --color-tgb10-glow: #4338ca4d;
    --color-tgb10-glow: oklch(0.457 0.215 277 / 0.3);
    --color-tgb10-glow: oklch(0.457 0.215 277 / 0.3);
    --color-tgb10-glow2: #be185d33;
    --color-tgb10-glow2: oklch(0.525 0.199 4 / 0.2);
    --color-tgb10-glow2: oklch(0.525 0.199 4 / 0.2);
    --color-tgb10-card: #0e1425;
    --color-tgb10-card: oklch(0.195 0.036 268.2);
    --color-tgb10-card: oklch(0.195 0.036 268.2);
    --color-tgb10-stage: #0a1020;
    --color-tgb10-stage: oklch(0.176 0.035 267.3);
    --color-tgb10-stage: oklch(0.176 0.035 267.3);
    --color-tgb10-grid: #1b2440;
    --color-tgb10-grid: oklch(0.267 0.054 269.1);
    --color-tgb10-grid: oklch(0.267 0.054 269.1);
    --color-tgb10-ink: #e8edf7;
    --color-tgb10-ink: oklch(0.945 0.014 264.5);
    --color-tgb10-ink: oklch(0.945 0.014 264.5);
    --color-tgb10-mut: #98a2bc;
    --color-tgb10-mut: oklch(0.713 0.04 268.7);
    --color-tgb10-mut: oklch(0.713 0.04 268.7);
    --color-tgb10-line: #1f2a44;
    --color-tgb10-line: oklch(0.288 0.05 265.9);
    --color-tgb10-line: oklch(0.288 0.05 265.9);
    --color-tgb10-kick: #67e8f9;
    --color-tgb10-kick: oklch(0.865 0.115 207.1);
    --color-tgb10-kick: oklch(0.865 0.115 207.1);
    --color-tgb10-live: #4ade80;
    --color-tgb10-live: oklch(0.8 0.182 151.7);
    --color-tgb10-live: oklch(0.8 0.182 151.7);
    --color-tgb10-floor: #000000b3;
    --color-tgb10-floor: oklch(0 0 0 / 0.7);
    --color-tgb10-floor: oklch(0 0 0 / 0.7);
    --color-tgb10-ring: #67e8f9;
    --color-tgb10-ring: oklch(0.865 0.115 207.1);
    --color-tgb10-ring: oklch(0.865 0.115 207.1);
  }
}

.tgb-10[data-theme="dark"] {
  --color-tgb10-bg: #050914;
  --color-tgb10-bg: oklch(0.141 0.026 264.8);
  --color-tgb10-bg: oklch(0.141 0.026 264.8);
  --color-tgb10-glow: #4338ca4d;
  --color-tgb10-glow: oklch(0.457 0.215 277 / 0.3);
  --color-tgb10-glow: oklch(0.457 0.215 277 / 0.3);
  --color-tgb10-glow2: #be185d33;
  --color-tgb10-glow2: oklch(0.525 0.199 4 / 0.2);
  --color-tgb10-glow2: oklch(0.525 0.199 4 / 0.2);
  --color-tgb10-card: #0e1425;
  --color-tgb10-card: oklch(0.195 0.036 268.2);
  --color-tgb10-card: oklch(0.195 0.036 268.2);
  --color-tgb10-stage: #0a1020;
  --color-tgb10-stage: oklch(0.176 0.035 267.3);
  --color-tgb10-stage: oklch(0.176 0.035 267.3);
  --color-tgb10-grid: #1b2440;
  --color-tgb10-grid: oklch(0.267 0.054 269.1);
  --color-tgb10-grid: oklch(0.267 0.054 269.1);
  --color-tgb10-ink: #e8edf7;
  --color-tgb10-ink: oklch(0.945 0.014 264.5);
  --color-tgb10-ink: oklch(0.945 0.014 264.5);
  --color-tgb10-mut: #98a2bc;
  --color-tgb10-mut: oklch(0.713 0.04 268.7);
  --color-tgb10-mut: oklch(0.713 0.04 268.7);
  --color-tgb10-line: #1f2a44;
  --color-tgb10-line: oklch(0.288 0.05 265.9);
  --color-tgb10-line: oklch(0.288 0.05 265.9);
  --color-tgb10-kick: #67e8f9;
  --color-tgb10-kick: oklch(0.865 0.115 207.1);
  --color-tgb10-kick: oklch(0.865 0.115 207.1);
  --color-tgb10-live: #4ade80;
  --color-tgb10-live: oklch(0.8 0.182 151.7);
  --color-tgb10-live: oklch(0.8 0.182 151.7);
  --color-tgb10-floor: #000000b3;
  --color-tgb10-floor: oklch(0 0 0 / 0.7);
  --color-tgb10-floor: oklch(0 0 0 / 0.7);
  --color-tgb10-ring: #67e8f9;
  --color-tgb10-ring: oklch(0.865 0.115 207.1);
  --color-tgb10-ring: oklch(0.865 0.115 207.1);
}
```

## JavaScript
```js
(() => {
  const stage = document.getElementById('tgb-10-stage');
  if (!stage || stage.dataset.wired) return;
  stage.dataset.wired = '1';
  const mq = (q) => window.matchMedia && window.matchMedia(q).matches;
  if (!mq('(pointer: fine)') || mq('(prefers-reduced-motion: reduce)')) return;
  const root = stage.closest('.tgb-10') || document;
  const rx = root.querySelector('[data-readout="x"]');
  const ry = root.querySelector('[data-readout="y"]');
  const fmt = (n) => (n >= 0 ? '+' : '') + n.toFixed(2);
  let rect = null, raf = 0, nx = 0, ny = 0;
  const clamp = (n) => Math.max(-1, Math.min(1, n));
  const write = () => {
    raf = 0;
    stage.style.setProperty('--tgb10-dx', nx.toFixed(3));
    stage.style.setProperty('--tgb10-dy', ny.toFixed(3));
    if (rx) rx.textContent = fmt(nx);
    if (ry) ry.textContent = fmt(ny);
  };
  stage.addEventListener('pointerenter', () => {
    rect = stage.getBoundingClientRect();
    stage.removeAttribute('data-releasing');
  });
  stage.addEventListener('pointermove', (e) => {
    if (!rect) rect = stage.getBoundingClientRect();
    nx = clamp(((e.clientX - rect.left) / rect.width - 0.5) * 2);
    ny = clamp(((e.clientY - rect.top) / rect.height - 0.5) * 2);
    if (!raf) raf = requestAnimationFrame(write);
  });
  stage.addEventListener('pointerleave', () => {
    if (raf) cancelAnimationFrame(raf);
    stage.setAttribute('data-releasing', '');
    nx = 0; ny = 0; rect = null;
    write();
  });
  const reset = () => { rect = null; };
  window.addEventListener('resize', reset, { passive: true });
  window.addEventListener('scroll', reset, { passive: true });
})();
```
