---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-gradient-buttons/magnetic-button-in-tailwind-css-with-cursor-following-gradient/"
title: "Magnetic Button in Tailwind CSS with Cursor-Following Gradient"
section: "components"
category: "tailwind-css-gradient-buttons"
category_name: "Tailwind CSS Gradient Buttons"
description: "A conversion-lab card whose sign-up button leans toward the cursor as it enters a dashed magnetic field, while a white hotspot inside the…"
has_js: "true"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Magnetic Button in Tailwind CSS with Cursor-Following Gradient
Source: https://codefronts.com/components/tailwind-css-gradient-buttons/magnetic-button-in-tailwind-css-with-cursor-following-gradient/

A conversion-lab card whose sign-up button leans toward the cursor as it enters a dashed magnetic field, while a white hotspot inside the indigo&rarr;violet&rarr;teal gradient tracks the exact pointer position &mdash; then springs home with an overshoot when the pointer leaves. The script only writes two custom properties and toggles data-active / data-releasing; utilities such as translate-x-[calc(var(--tgb02-x,0)*0.35px)] and data-releasing:duration-550 do the rest.
## HTML
```html
<section class="tgb-02 w-full min-h-svh grid place-items-center bg-tgb02-bg bg-[radial-gradient(70%_60%_at_15%_-10%,var(--color-tgb02-glow),transparent_60%),radial-gradient(60%_60%_at_100%_110%,var(--color-tgb02-glow2),transparent_60%)] px-5 py-14 font-tgb02-sans text-tgb02-ink antialiased" aria-label="Magnetic gradient button in Tailwind CSS demo">
  <article class="w-full max-w-[30rem] rounded-3xl bg-tgb02-card p-6 text-center shadow-tgb02-card ring-1 ring-tgb02-line sm:p-8">
    <p class="inline-flex items-center gap-2 rounded-full bg-tgb02-a/8 px-3 py-1 text-[11.5px] font-semibold tracking-[0.14em] text-tgb02-acc-ink uppercase ring-1 ring-tgb02-a/15 ring-inset"><span aria-hidden="true" class="size-1.5 rounded-full bg-linear-to-r from-tgb02-a to-tgb02-b"></span>Conversion lab</p>
    <h2 class="mt-4 text-[clamp(24px,4vw,30px)] leading-[1.1] font-semibold tracking-[-0.025em] text-balance">Buttons that reach for you</h2>
    <p class="mx-auto mt-3 max-w-[26rem] text-[14.5px] leading-relaxed text-tgb02-mut text-pretty">Over six weeks, a magnetic sign-up button lifted click-through 41% against a static control. Same brand, same copy &mdash; different pull.</p>
    <dl class="mt-6 grid grid-cols-3 divide-x divide-tgb02-line rounded-2xl bg-tgb02-sub ring-1 ring-tgb02-line">
      <div class="px-2 py-3"><dt class="text-[11.5px] text-tgb02-mut">Click-through</dt><dd class="mt-0.5 font-tgb02-mono text-[17px] font-semibold text-tgb02-acc-ink tabular-nums">+41%</dd></div>
      <div class="px-2 py-3"><dt class="text-[11.5px] text-tgb02-mut">Sessions</dt><dd class="mt-0.5 font-tgb02-mono text-[17px] font-semibold tabular-nums">12,480</dd></div>
      <div class="px-2 py-3"><dt class="text-[11.5px] text-tgb02-mut">Confidence</dt><dd class="mt-0.5 font-tgb02-mono text-[17px] font-semibold tabular-nums">99%</dd></div>
    </dl>
    <div id="tgb-02-field" class="group/field relative mt-5 grid place-items-center rounded-[28px] px-6 py-12 sm:px-16">
      <span aria-hidden="true" class="pointer-events-none absolute inset-0 rounded-[28px] border border-dashed border-tgb02-a/35 bg-[radial-gradient(closest-side,var(--color-tgb02-glow),transparent)] opacity-45 transition-opacity duration-300 group-data-active/field:opacity-100 motion-reduce:transition-none"></span>
      <button id="tgb-02-btn" type="button" aria-describedby="tgb-02-hint" class="group/btn relative inline-flex min-h-12 translate-x-[calc(var(--tgb02-x,0)*0.35px)] translate-y-[calc(var(--tgb02-y,0)*0.35px)] items-center gap-2.5 overflow-hidden rounded-[14px] bg-linear-135 from-tgb02-a via-tgb02-c via-55% to-tgb02-b px-6 text-[15px] font-semibold tracking-[-0.005em] text-white shadow-tgb02-btn transition-[box-shadow] duration-200 will-change-transform hover:shadow-tgb02-btn-hover focus-visible:outline-2 focus-visible:outline-offset-3 focus-visible:outline-tgb02-ring data-releasing:transition-[translate,box-shadow] data-releasing:duration-550 data-releasing:ease-[cubic-bezier(.34,1.56,.64,1)] motion-reduce:translate-none motion-reduce:transition-none">
        <span aria-hidden="true" class="pointer-events-none absolute inset-0 bg-[radial-gradient(160px_circle_at_var(--tgb02-hx,50%)_var(--tgb02-hy,50%),rgb(255_255_255/0.32),transparent_60%)] opacity-0 transition-opacity duration-300 group-hover/btn:opacity-100 motion-reduce:transition-none"></span>
        <span class="relative">Start free trial</span>
        <svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false" class="relative transition-transform duration-300 ease-[cubic-bezier(.34,1.56,.64,1)] group-hover/btn:translate-x-1 motion-reduce:transition-none"><path d="M4 10h11m-4.5-4.5L15 10l-4.5 4.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>
      </button>
    </div>
    <p id="tgb-02-hint" class="mt-4 text-[12.5px] text-tgb02-mut text-pretty">Move your cursor into the dashed field &mdash; the button leans toward it, then springs home.</p>
  </article>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tgb02-bg: #f3f3fb;
  --color-tgb02-bg: oklch(0.966 0.011 286.2);
  --color-tgb02-glow: #c9c6ff99;
  --color-tgb02-glow: oklch(0.848 0.079 287 / 0.6);
  --color-tgb02-glow2: #a5ecf466;
  --color-tgb02-glow2: oklch(0.899 0.071 204.8 / 0.4);
  --color-tgb02-card: #ffffff;
  --color-tgb02-card: oklch(1 0 0);
  --color-tgb02-sub: #f6f6fc;
  --color-tgb02-sub: oklch(0.975 0.008 286.3);
  --color-tgb02-ink: #141729;
  --color-tgb02-ink: oklch(0.211 0.036 275.7);
  --color-tgb02-mut: #545a75;
  --color-tgb02-mut: oklch(0.473 0.044 274.8);
  --color-tgb02-line: #e2e3f1;
  --color-tgb02-line: oklch(0.919 0.019 282.8);
  --color-tgb02-a: #5b47f5;
  --color-tgb02-a: oklch(0.535 0.246 279.3);
  --color-tgb02-b: #0e7490;
  --color-tgb02-b: oklch(0.52 0.094 223.1);
  --color-tgb02-c: #8b3ff0;
  --color-tgb02-c: oklch(0.565 0.246 297.3);
  --color-tgb02-acc-ink: #4c3bd6;
  --color-tgb02-acc-ink: oklch(0.479 0.224 278.7);
  --color-tgb02-ring: #5b47f5;
  --color-tgb02-ring: oklch(0.535 0.246 279.3);
  --font-tgb02-sans: 'Sora', system-ui, sans-serif;
  --font-tgb02-mono: 'JetBrains Mono', ui-monospace, monospace;
  --shadow-tgb02-card: 0 1px 2px oklch(0.3 0.08 280 / 0.06), 0 30px 60px -30px oklch(0.3 0.12 280 / 0.35);
  --shadow-tgb02-btn: 0 18px 32px -14px oklch(0.5 0.24 285 / 0.6), 0 2px 8px -2px oklch(0.55 0.1 210 / 0.35), inset 0 1px 0 oklch(1 0 0 / 0.24);
  --shadow-tgb02-btn-hover: 0 24px 40px -14px oklch(0.5 0.24 285 / 0.7), 0 6px 16px -4px oklch(0.55 0.1 210 / 0.45), inset 0 1px 0 oklch(1 0 0 / 0.3);
}
/* Root rule: the full-bleed contract, stated in CSS as well as in the markup's utilities, so the
   stage is sized before the browser build compiles. */

.tgb-02 {
  width: 100%;
  min-height: 100svh;
}
/* Dark palette: the same tokens re-pointed, so every utility (and every /opacity modifier) follows. */

@media (prefers-color-scheme: dark) {
  .tgb-02:not([data-theme="light"]) {
    --color-tgb02-bg: #0a0d1b;
    --color-tgb02-bg: oklch(0.164 0.03 273.5);
    --color-tgb02-glow: #3b2f9666;
    --color-tgb02-glow: oklch(0.388 0.161 281.1 / 0.4);
    --color-tgb02-glow2: #0e4d5c55;
    --color-tgb02-glow2: oklch(0.39 0.065 218.3 / 0.33);
    --color-tgb02-card: #121729;
    --color-tgb02-card: oklch(0.209 0.037 271.2);
    --color-tgb02-sub: #0d1122;
    --color-tgb02-sub: oklch(0.183 0.035 272.5);
    --color-tgb02-ink: #e8ebf7;
    --color-tgb02-ink: oklch(0.941 0.016 274.8);
    --color-tgb02-mut: #9aa2bf;
    --color-tgb02-mut: oklch(0.716 0.043 273.1);
    --color-tgb02-line: #262d48;
    --color-tgb02-line: oklch(0.304 0.05 272.1);
    --color-tgb02-a: #5b47f5;
    --color-tgb02-a: oklch(0.535 0.246 279.3);
    --color-tgb02-b: #0e7490;
    --color-tgb02-b: oklch(0.52 0.094 223.1);
    --color-tgb02-c: #8b3ff0;
    --color-tgb02-c: oklch(0.565 0.246 297.3);
    --color-tgb02-acc-ink: #b3a9ff;
    --color-tgb02-acc-ink: oklch(0.776 0.121 288.6);
    --color-tgb02-ring: #a99dff;
    --color-tgb02-ring: oklch(0.746 0.139 288.1);
  }
}

.tgb-02[data-theme="dark"] {
  --color-tgb02-bg: #0a0d1b;
  --color-tgb02-bg: oklch(0.164 0.03 273.5);
  --color-tgb02-glow: #3b2f9666;
  --color-tgb02-glow: oklch(0.388 0.161 281.1 / 0.4);
  --color-tgb02-glow2: #0e4d5c55;
  --color-tgb02-glow2: oklch(0.39 0.065 218.3 / 0.33);
  --color-tgb02-card: #121729;
  --color-tgb02-card: oklch(0.209 0.037 271.2);
  --color-tgb02-sub: #0d1122;
  --color-tgb02-sub: oklch(0.183 0.035 272.5);
  --color-tgb02-ink: #e8ebf7;
  --color-tgb02-ink: oklch(0.941 0.016 274.8);
  --color-tgb02-mut: #9aa2bf;
  --color-tgb02-mut: oklch(0.716 0.043 273.1);
  --color-tgb02-line: #262d48;
  --color-tgb02-line: oklch(0.304 0.05 272.1);
  --color-tgb02-a: #5b47f5;
  --color-tgb02-a: oklch(0.535 0.246 279.3);
  --color-tgb02-b: #0e7490;
  --color-tgb02-b: oklch(0.52 0.094 223.1);
  --color-tgb02-c: #8b3ff0;
  --color-tgb02-c: oklch(0.565 0.246 297.3);
  --color-tgb02-acc-ink: #b3a9ff;
  --color-tgb02-acc-ink: oklch(0.776 0.121 288.6);
  --color-tgb02-ring: #a99dff;
  --color-tgb02-ring: oklch(0.746 0.139 288.1);
}
```

## JavaScript
```js
(() => {
  const field = document.getElementById('tgb-02-field');
  const btn = document.getElementById('tgb-02-btn');
  if (!field || !btn || field.dataset.wired) return;
  field.dataset.wired = '1';
  // A pull needs a hovering cursor; touch and reduced-motion users keep a still button.
  if (!matchMedia('(pointer: fine)').matches || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  let rect = null;
  const set = (x, y, hx, hy) => {
    btn.style.setProperty('--tgb02-x', x);
    btn.style.setProperty('--tgb02-y', y);
    btn.style.setProperty('--tgb02-hx', hx);
    btn.style.setProperty('--tgb02-hy', hy);
  };
  field.addEventListener('pointerenter', () => {
    rect = btn.getBoundingClientRect();
    btn.removeAttribute('data-releasing');
    field.setAttribute('data-active', '');
  });
  field.addEventListener('pointermove', (e) => {
    if (!rect) rect = btn.getBoundingClientRect();
    // Clamp the reach so the button never leaves its field: at most 42px x 21px of travel.
    const clamp = (v, m) => Math.max(-m, Math.min(m, v));
    const dx = clamp(e.clientX - (rect.left + rect.width / 2), 120);
    const dy = clamp(e.clientY - (rect.top + rect.height / 2), 60);
    set(dx.toFixed(1), dy.toFixed(1),
      ((e.clientX - rect.left) / rect.width * 100).toFixed(1) + '%',
      ((e.clientY - rect.top) / rect.height * 100).toFixed(1) + '%');
  });
  field.addEventListener('pointerleave', () => {
    btn.setAttribute('data-releasing', '');
    field.removeAttribute('data-active');
    set(0, 0, '50%', '50%');
    rect = null;
  });
})();
```
