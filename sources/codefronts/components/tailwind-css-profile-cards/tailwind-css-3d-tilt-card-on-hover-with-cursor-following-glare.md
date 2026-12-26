---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-profile-cards/tailwind-css-3d-tilt-card-on-hover-with-cursor-following-glare/"
title: "Tailwind CSS 3D Tilt Card on Hover with Cursor-Following Glare"
section: "components"
category: "tailwind-css-profile-cards"
category_name: "Tailwind CSS Profile Cards"
description: "A creative-technologist profile card that tilts toward the cursor in real 3D, with a specular glare that follows the pointer and four content layers floating…"
has_js: "true"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS 3D Tilt Card on Hover with Cursor-Following Glare
Source: https://codefronts.com/components/tailwind-css-profile-cards/tailwind-css-3d-tilt-card-on-hover-with-cursor-following-glare/

A creative-technologist profile card that tilts toward the cursor in real 3D, with a specular glare that follows the pointer and four content layers floating at different depths. The script only writes four custom properties and a data-tilting attribute; v4's rotate-x-(--rx) rotate-y-(--ry), perspective-[1000px], transform-3d and translate-z-* utilities do the rest &mdash; and Tab users get a gentle static tilt through has-[:focus-visible].
## HTML
```html
<section class="tpc-08 w-full min-h-svh grid place-items-center overflow-hidden bg-tpc08-bg bg-[radial-gradient(55%_45%_at_50%_40%,var(--color-tpc08-glow),transparent_70%)] px-4 py-16 font-tpc08-sans text-tpc08-ink antialiased" aria-label="Tailwind CSS 3D tilt card on hover with cursor-following glare demo">
  <div class="grid w-full max-w-[22rem] justify-items-center gap-6 perspective-[1000px]">
    <article id="tpc-08-tilt" aria-labelledby="tpc-08-name" class="group/card relative w-full rounded-[26px] bg-linear-to-br from-tpc08-card to-tpc08-card2 p-6 shadow-tpc08-card ring-1 ring-tpc08-line transform-3d [--rx:0deg] [--ry:0deg] [--mx:50%] [--my:0%] rotate-x-(--rx) rotate-y-(--ry) transition-transform duration-700 ease-[cubic-bezier(.16,1,.3,1)] has-[:focus-visible]:[--rx:4deg] has-[:focus-visible]:[--ry:-6deg] data-tilting:duration-150 data-tilting:ease-out motion-reduce:has-[:focus-visible]:[--rx:0deg] motion-reduce:has-[:focus-visible]:[--ry:0deg] sm:p-7">
      <div aria-hidden="true" class="pointer-events-none absolute inset-0 overflow-hidden rounded-[inherit]">
        <div class="absolute -top-24 -right-20 size-56 rounded-full bg-tpc08-acc/25 blur-3xl"></div>
        <div class="absolute -bottom-28 -left-16 size-56 rounded-full bg-tpc08-acc2/20 blur-3xl"></div>
        <div class="absolute inset-0 bg-[radial-gradient(340px_circle_at_var(--mx)_var(--my),var(--color-tpc08-sheen),transparent_60%)] opacity-0 transition-opacity duration-300 group-data-tilting/card:opacity-100"></div>
      </div>
      <div class="relative transform-3d">
        <div class="flex items-start justify-between gap-3 transform-3d">
          <div class="grid size-[84px] place-items-center rounded-[22px] bg-linear-to-br from-tpc08-acc to-tpc08-acc2 font-tpc08-display text-[28px] font-bold text-white shadow-tpc08-ava translate-z-8 motion-reduce:translate-z-0" aria-hidden="true">TN</div>
          <p class="inline-flex items-center gap-1.5 rounded-full bg-tpc08-card/80 px-2.5 py-1 text-[11.5px] font-semibold text-tpc08-ink ring-1 ring-tpc08-line backdrop-blur-sm translate-z-6"><span aria-hidden="true" class="size-1.5 rounded-full bg-tpc08-ok shadow-[0_0_0_3px] shadow-tpc08-ok/25"></span>Open to projects</p>
        </div>
        <div class="mt-5 translate-z-5">
          <h3 id="tpc-08-name" class="flex items-center gap-1.5 font-tpc08-display text-[24px] leading-tight font-semibold tracking-[-0.02em]">Theo Nakamura<svg viewBox="0 0 20 20" width="18" height="18" role="img" aria-label="Verified" class="shrink-0 text-tpc08-acc"><path fill="currentColor" d="m10 1.5 2.1 1.6 2.6-.3 1 2.4 2.4 1-.3 2.6L19.4 11l-1.6 2.1.3 2.6-2.4 1-1 2.4-2.6-.3L10 20.4l-2.1-1.6-2.6.3-1-2.4-2.4-1 .3-2.6L.6 11l1.6-2.1-.3-2.6 2.4-1 1-2.4 2.6.3z" transform="scale(.95) translate(.5 -.5)"/><path d="m6.5 10.5 2.3 2.3 4.7-4.8" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></h3>
          <p class="mt-1 text-[14px] font-medium text-tpc08-acc-ink">Creative Technologist · 3D &amp; WebGL</p>
          <p class="mt-3 text-[13.5px] leading-relaxed text-tpc08-mut text-pretty">Builds real-time product configurators and shader-driven brand sites for studios in Tokyo and London.</p>
        </div>
        <dl class="mt-5 grid grid-cols-3 divide-x divide-tpc08-line rounded-2xl bg-tpc08-card/60 text-center ring-1 ring-tpc08-line backdrop-blur-sm translate-z-3">
          <div class="flex flex-col-reverse items-center gap-0.5 py-2.5"><dt class="text-[11px] text-tpc08-mut">Projects</dt><dd class="font-tpc08-display text-[17px] leading-5 font-semibold tabular-nums">64</dd></div>
          <div class="flex flex-col-reverse items-center gap-0.5 py-2.5"><dt class="text-[11px] text-tpc08-mut">GitHub stars</dt><dd class="font-tpc08-display text-[17px] leading-5 font-semibold tabular-nums">8.7k</dd></div>
          <div class="flex flex-col-reverse items-center gap-0.5 py-2.5"><dt class="text-[11px] text-tpc08-mut">Awwwards</dt><dd class="font-tpc08-display text-[17px] leading-5 font-semibold tabular-nums">5</dd></div>
        </dl>
        <ul aria-label="Toolkit" class="mt-4 flex flex-wrap gap-1.5 translate-z-3"><li class="rounded-lg bg-tpc08-chip px-2.5 py-1 font-tpc08-mono text-[11.5px] font-medium text-tpc08-ink ring-1 ring-tpc08-line ring-inset">Three.js</li><li class="rounded-lg bg-tpc08-chip px-2.5 py-1 font-tpc08-mono text-[11.5px] font-medium text-tpc08-ink ring-1 ring-tpc08-line ring-inset">GLSL</li><li class="rounded-lg bg-tpc08-chip px-2.5 py-1 font-tpc08-mono text-[11.5px] font-medium text-tpc08-ink ring-1 ring-tpc08-line ring-inset">R3F</li><li class="rounded-lg bg-tpc08-chip px-2.5 py-1 font-tpc08-mono text-[11.5px] font-medium text-tpc08-ink ring-1 ring-tpc08-line ring-inset">Blender</li></ul>
        <div class="mt-6 flex gap-2.5 translate-z-6 motion-reduce:translate-z-0">
          <button type="button" class="inline-flex min-h-11 flex-1 items-center justify-center gap-2 rounded-xl bg-linear-to-r from-tpc08-acc to-tpc08-acc2 px-4 text-[14px] font-semibold text-white shadow-tpc08-btn transition-[filter,scale] duration-200 hover:brightness-110 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc08-ring active:scale-[.98] motion-reduce:transition-none">View portfolio<svg viewBox="0 0 20 20" width="15" height="15" aria-hidden="true" focusable="false"><path d="M6 14 14 6M7.5 6H14v6.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
          <button type="button" class="inline-flex min-h-11 items-center justify-center rounded-xl bg-tpc08-card/70 px-4 text-[14px] font-semibold text-tpc08-ink ring-1 ring-tpc08-line backdrop-blur-sm transition-colors duration-200 hover:bg-tpc08-chip focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc08-ring">Book a call</button>
        </div>
      </div>
    </article>
    <p class="flex items-center gap-2 text-[12.5px] text-tpc08-mut"><svg viewBox="0 0 20 20" width="15" height="15" aria-hidden="true" focusable="false"><path d="M6 3.5v10l2.6-2.4 1.8 4.2 1.9-.8-1.8-4.1H14z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></svg>Move your pointer across the card, or Tab into it</p>
  </div>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tpc08-bg: #fbf1f8;
  --color-tpc08-bg: oklch(0.968 0.014 335);
  --color-tpc08-glow: #fcc3e899;
  --color-tpc08-glow: oklch(0.88 0.08 340 / 0.6);
  --color-tpc08-card: #fffcff;
  --color-tpc08-card: oklch(0.995 0.006 330);
  --color-tpc08-card2: #ffecf8;
  --color-tpc08-card2: oklch(0.965 0.03 345);
  --color-tpc08-ink: #2a172e;
  --color-tpc08-ink: oklch(0.24 0.05 320);
  --color-tpc08-mut: #6a556f;
  --color-tpc08-mut: oklch(0.48 0.05 320);
  --color-tpc08-line: #ebd7e6;
  --color-tpc08-line: oklch(0.9 0.03 335);
  --color-tpc08-chip: #f9ebf6;
  --color-tpc08-chip: oklch(0.955 0.02 335);
  --color-tpc08-acc: #d30e63;
  --color-tpc08-acc: oklch(0.56 0.22 5);
  --color-tpc08-acc2: #8b28d4;
  --color-tpc08-acc2: oklch(0.52 0.24 305);
  --color-tpc08-acc-ink: #b10b69;
  --color-tpc08-acc-ink: oklch(0.5 0.2 355);
  --color-tpc08-ok: #0e9254;
  --color-tpc08-ok: oklch(0.58 0.14 155);
  --color-tpc08-sheen: #ffffffbf;
  --color-tpc08-sheen: oklch(1 0 0 / 0.75);
  --color-tpc08-ring: #bb007a;
  --color-tpc08-ring: oklch(0.52 0.22 350);
  --font-tpc08-sans: 'DM Sans', system-ui, sans-serif;
  --font-tpc08-display: 'Sora', 'DM Sans', system-ui, sans-serif;
  --font-tpc08-mono: 'IBM Plex Mono', ui-monospace, monospace;
  --shadow-tpc08-card: 0 1px 2px oklch(0.3 0.08 320 / 0.08), 0 22px 44px -24px oklch(0.4 0.18 330 / 0.5), 0 6px 14px -8px oklch(0.4 0.14 330 / 0.18);
  --shadow-tpc08-ava: 0 16px 30px -12px oklch(0.56 0.22 5 / 0.7), inset 0 1px 0 oklch(1 0 0 / 0.3);
  --shadow-tpc08-btn: 0 10px 22px -10px oklch(0.55 0.23 340 / 0.8), inset 0 1px 0 oklch(1 0 0 / 0.25);
}
/* Root rule: the full-bleed contract, stated in CSS as well as in the markup's utilities. */

.tpc-08 {
  width: 100%;
  min-height: 100svh;
}
/* Dark palette: the same tokens re-pointed, so every utility (and every /opacity modifier) follows. */

@media (prefers-color-scheme: dark) {
  .tpc-08:not([data-theme="light"]) {
    --color-tpc08-bg: #100713;
    --color-tpc08-bg: oklch(0.15 0.03 318);
    --color-tpc08-glow: #5a145780;
    --color-tpc08-glow: oklch(0.34 0.13 330 / 0.5);
    --color-tpc08-card: #271432;
    --color-tpc08-card: oklch(0.235 0.06 312);
    --color-tpc08-card2: #3b0d28;
    --color-tpc08-card2: oklch(0.25 0.08 348);
    --color-tpc08-ink: #f9f3f8;
    --color-tpc08-ink: oklch(0.97 0.01 330);
    --color-tpc08-mut: #c5afc6;
    --color-tpc08-mut: oklch(0.78 0.04 325);
    --color-tpc08-line: #4b3251;
    --color-tpc08-line: oklch(0.36 0.06 320);
    --color-tpc08-chip: #3a2341;
    --color-tpc08-chip: oklch(0.3 0.06 318);
    --color-tpc08-acc: #ea306d;
    --color-tpc08-acc: oklch(0.62 0.22 8);
    --color-tpc08-acc2: #9a49e0;
    --color-tpc08-acc2: oklch(0.58 0.22 305);
    --color-tpc08-acc-ink: #fdb0d4;
    --color-tpc08-acc-ink: oklch(0.84 0.1 350);
    --color-tpc08-ok: #63d18f;
    --color-tpc08-ok: oklch(0.78 0.14 155);
    --color-tpc08-sheen: #ffffff29;
    --color-tpc08-sheen: oklch(1 0 0 / 0.16);
    --color-tpc08-ring: #fd97d2;
    --color-tpc08-ring: oklch(0.8 0.14 345);
  }
}

.tpc-08[data-theme="dark"] {
  --color-tpc08-bg: #100713;
  --color-tpc08-bg: oklch(0.15 0.03 318);
  --color-tpc08-glow: #5a145780;
  --color-tpc08-glow: oklch(0.34 0.13 330 / 0.5);
  --color-tpc08-card: #271432;
  --color-tpc08-card: oklch(0.235 0.06 312);
  --color-tpc08-card2: #3b0d28;
  --color-tpc08-card2: oklch(0.25 0.08 348);
  --color-tpc08-ink: #f9f3f8;
  --color-tpc08-ink: oklch(0.97 0.01 330);
  --color-tpc08-mut: #c5afc6;
  --color-tpc08-mut: oklch(0.78 0.04 325);
  --color-tpc08-line: #4b3251;
  --color-tpc08-line: oklch(0.36 0.06 320);
  --color-tpc08-chip: #3a2341;
  --color-tpc08-chip: oklch(0.3 0.06 318);
  --color-tpc08-acc: #ea306d;
  --color-tpc08-acc: oklch(0.62 0.22 8);
  --color-tpc08-acc2: #9a49e0;
  --color-tpc08-acc2: oklch(0.58 0.22 305);
  --color-tpc08-acc-ink: #fdb0d4;
  --color-tpc08-acc-ink: oklch(0.84 0.1 350);
  --color-tpc08-ok: #63d18f;
  --color-tpc08-ok: oklch(0.78 0.14 155);
  --color-tpc08-sheen: #ffffff29;
  --color-tpc08-sheen: oklch(1 0 0 / 0.16);
  --color-tpc08-ring: #fd97d2;
  --color-tpc08-ring: oklch(0.8 0.14 345);
}
```

## JavaScript
```js
(() => {
  const card = document.getElementById('tpc-08-tilt');
  if (!card || card.dataset.wired) return;
  card.dataset.wired = '1';
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  const MAX_X = 7, MAX_Y = 9;
  let raf = 0, rx = 0, ry = 0, mx = 50, my = 0;
  const apply = () => {
    raf = 0;
    if (!reduce.matches) {
      card.style.setProperty('--rx', rx.toFixed(2) + 'deg');
      card.style.setProperty('--ry', ry.toFixed(2) + 'deg');
    }
    card.style.setProperty('--mx', mx.toFixed(1) + '%');
    card.style.setProperty('--my', my.toFixed(1) + '%');
  };
  const reset = () => {
    if (raf) cancelAnimationFrame(raf);
    raf = 0;
    card.removeAttribute('data-tilting');
    ['--rx', '--ry', '--mx', '--my'].forEach((p) => card.style.removeProperty(p));
  };
  card.addEventListener('pointermove', (e) => {
    if (e.pointerType === 'touch') return;
    const r = card.getBoundingClientRect();
    const px = Math.min(1, Math.max(0, (e.clientX - r.left) / r.width));
    const py = Math.min(1, Math.max(0, (e.clientY - r.top) / r.height));
    rx = (0.5 - py) * 2 * MAX_X;
    ry = (px - 0.5) * 2 * MAX_Y;
    mx = px * 100;
    my = py * 100;
    card.setAttribute('data-tilting', '');
    if (!raf) raf = requestAnimationFrame(apply);
  });
  card.addEventListener('pointerleave', reset);
  card.addEventListener('pointercancel', reset);
})();
```
