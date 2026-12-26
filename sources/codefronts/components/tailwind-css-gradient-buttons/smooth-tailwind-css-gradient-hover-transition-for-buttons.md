---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-gradient-buttons/smooth-tailwind-css-gradient-hover-transition-for-buttons/"
title: "Smooth Tailwind CSS Gradient Hover Transition for Buttons"
section: "components"
category: "tailwind-css-gradient-buttons"
category_name: "Tailwind CSS Gradient Buttons"
description: "A side-by-side lab of the two production fixes for the fact that background-image can't transition: A slides an oversized aurora gradient with…"
has_js: "false"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Smooth Tailwind CSS Gradient Hover Transition for Buttons
Source: https://codefronts.com/components/tailwind-css-gradient-buttons/smooth-tailwind-css-gradient-hover-transition-for-buttons/

A side-by-side lab of the two production fixes for the fact that background-image can't transition: A slides an oversized aurora gradient with bg-[length:250%_100%] bg-left hover:bg-right; B cross-fades a completely different sunset gradient on an overlay span with opacity-0 group-hover:opacity-100. Each card spells out what it animates and when to reach for it, and both respond to keyboard focus.
## HTML
```html
<section class="tgb-06 w-full min-h-svh grid place-items-center bg-tgb06-bg bg-[radial-gradient(70%_50%_at_50%_0%,var(--color-tgb06-glow),transparent_70%)] px-5 py-14 font-tgb06-sans text-tgb06-ink antialiased" aria-label="Smooth Tailwind CSS gradient hover transition demo">
  <div class="grid w-full max-w-[46rem] gap-8">
    <header class="mx-auto max-w-[32rem] text-center">
      <p class="text-[12px] font-semibold tracking-[0.16em] text-tgb06-acc-ink uppercase">Hover lab</p>
      <h2 class="mt-2 text-[clamp(26px,4.4vw,34px)] leading-[1.1] font-semibold tracking-[-0.02em] text-balance">Two ways to animate a gradient on hover</h2>
      <p class="mt-3 text-[15px] leading-relaxed text-tgb06-mut text-pretty"><code class="font-tgb06-mono text-[13px]">background-image</code> can't transition. These two fixes can &mdash; hover or Tab to each button.</p>
    </header>
    <div class="grid gap-4 sm:grid-cols-2">
      <article class="flex flex-col rounded-[22px] bg-tgb06-card p-6 shadow-tgb06-card ring-1 ring-tgb06-line">
        <div class="flex items-center justify-between gap-3"><span class="text-[11.5px] font-bold tracking-[0.16em] text-tgb06-mut uppercase">Technique A</span><code class="rounded-md bg-tgb06-b/10 px-1.5 py-0.5 font-tgb06-mono text-[11.5px] text-tgb06-acc-ink">background-position</code></div>
        <h3 class="mt-3 text-[18px] font-semibold tracking-[-0.01em]">Slide an oversized gradient</h3>
        <button type="button" class="group/a relative inline-flex min-h-12 w-full items-center justify-center gap-2 rounded-xl px-6 text-[15px] font-semibold text-white active:scale-[.98] focus-visible:outline-2 focus-visible:outline-offset-3 focus-visible:outline-tgb06-ring motion-reduce:transition-none mt-5 bg-[linear-gradient(100deg,var(--color-tgb06-a),var(--color-tgb06-b)_40%,var(--color-tgb06-c)_80%,var(--color-tgb06-a))] bg-[length:250%_100%] bg-left shadow-tgb06-a transition-[background-position,box-shadow,scale] duration-550 ease-[cubic-bezier(.22,1,.36,1)] hover:bg-right hover:shadow-tgb06-a-hover focus-visible:bg-right focus-visible:shadow-tgb06-a-hover">Join the beta<svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false" class="relative transition-transform duration-300 group-hover/a:translate-x-0.5 motion-reduce:transition-none"><path d="M4 10h11m-4.5-4.5L15 10l-4.5 4.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
        <p class="mt-4 mb-5 text-[13.5px] leading-relaxed text-tgb06-mut text-pretty">The gradient is drawn 2.5&times; wider than the button and glides from left to right. Same palette, flowing.</p>
        <dl class="mt-auto grid grid-cols-2 gap-3 border-t border-tgb06-line pt-4 text-[12.5px]">
          <div><dt class="text-tgb06-mut">Animates</dt><dd class="mt-0.5 font-semibold">background-position</dd></div>
          <div><dt class="text-tgb06-mut">Best for</dt><dd class="mt-0.5 font-semibold">Same-palette flow</dd></div>
        </dl>
      </article>
      <article class="flex flex-col rounded-[22px] bg-tgb06-card p-6 shadow-tgb06-card ring-1 ring-tgb06-line">
        <div class="flex items-center justify-between gap-3"><span class="text-[11.5px] font-bold tracking-[0.16em] text-tgb06-mut uppercase">Technique B</span><code class="rounded-md bg-tgb06-b/10 px-1.5 py-0.5 font-tgb06-mono text-[11.5px] text-tgb06-acc-ink">opacity</code></div>
        <h3 class="mt-3 text-[18px] font-semibold tracking-[-0.01em]">Cross-fade a second gradient</h3>
        <button type="button" class="group/b relative inline-flex min-h-12 w-full items-center justify-center gap-2 rounded-xl px-6 text-[15px] font-semibold text-white active:scale-[.98] focus-visible:outline-2 focus-visible:outline-offset-3 focus-visible:outline-tgb06-ring motion-reduce:transition-none mt-5 isolate overflow-hidden bg-linear-100 from-tgb06-b to-tgb06-a shadow-tgb06-b transition-[box-shadow,scale] duration-500 hover:shadow-tgb06-b-hover focus-visible:shadow-tgb06-b-hover"><span aria-hidden="true" class="absolute inset-0 -z-10 bg-linear-100 from-tgb06-d to-tgb06-e opacity-0 transition-opacity duration-500 ease-out group-hover/b:opacity-100 group-focus-visible/b:opacity-100 motion-reduce:transition-none"></span><span class="relative">Join the beta</span><svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false" class="relative transition-transform duration-300 group-hover/b:translate-x-0.5 motion-reduce:transition-none"><path d="M4 10h11m-4.5-4.5L15 10l-4.5 4.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
        <p class="mt-4 mb-5 text-[13.5px] leading-relaxed text-tgb06-mut text-pretty">A sunset gradient waits on an overlay at zero opacity and fades in. Any two gradients, compositor-only.</p>
        <dl class="mt-auto grid grid-cols-2 gap-3 border-t border-tgb06-line pt-4 text-[12.5px]">
          <div><dt class="text-tgb06-mut">Animates</dt><dd class="mt-0.5 font-semibold">opacity</dd></div>
          <div><dt class="text-tgb06-mut">Best for</dt><dd class="mt-0.5 font-semibold">Mood change</dd></div>
        </dl>
      </article>
    </div>
  </div>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tgb06-bg: #f4f5fb;
  --color-tgb06-bg: oklch(0.971 0.008 278.6);
  --color-tgb06-glow: #d6dbff99;
  --color-tgb06-glow: oklch(0.899 0.05 279.1 / 0.6);
  --color-tgb06-card: #ffffff;
  --color-tgb06-card: oklch(1 0 0);
  --color-tgb06-ink: #12152b;
  --color-tgb06-ink: oklch(0.206 0.044 276);
  --color-tgb06-mut: #555b78;
  --color-tgb06-mut: oklch(0.478 0.047 275.4);
  --color-tgb06-line: #e2e4f0;
  --color-tgb06-line: oklch(0.921 0.016 278.5);
  --color-tgb06-a: #1d6fd8;
  --color-tgb06-a: oklch(0.554 0.178 257.2);
  --color-tgb06-b: #5b4cf0;
  --color-tgb06-b: oklch(0.538 0.234 279.1);
  --color-tgb06-c: #a21caf;
  --color-tgb06-c: oklch(0.518 0.226 323.9);
  --color-tgb06-d: #c2410c;
  --color-tgb06-d: oklch(0.553 0.174 38.4);
  --color-tgb06-e: #be185d;
  --color-tgb06-e: oklch(0.525 0.199 4);
  --color-tgb06-acc-ink: #4338ca;
  --color-tgb06-acc-ink: oklch(0.457 0.215 277);
  --color-tgb06-ring: #4f46e5;
  --color-tgb06-ring: oklch(0.511 0.23 277);
  --font-tgb06-sans: 'Outfit', system-ui, sans-serif;
  --font-tgb06-mono: 'IBM Plex Mono', ui-monospace, monospace;
  --shadow-tgb06-card: 0 1px 2px oklch(0.3 0.06 275 / 0.06), 0 26px 52px -30px oklch(0.3 0.1 275 / 0.32);
  --shadow-tgb06-a: 0 10px 24px -10px oklch(0.55 0.18 255 / 0.6), inset 0 1px 0 oklch(1 0 0 / 0.22);
  --shadow-tgb06-a-hover: 0 14px 30px -10px oklch(0.5 0.22 320 / 0.6), inset 0 1px 0 oklch(1 0 0 / 0.22);
  --shadow-tgb06-b: 0 10px 24px -10px oklch(0.5 0.22 280 / 0.6), inset 0 1px 0 oklch(1 0 0 / 0.22);
  --shadow-tgb06-b-hover: 0 14px 30px -10px oklch(0.55 0.2 20 / 0.6), inset 0 1px 0 oklch(1 0 0 / 0.22);
}
/* Root rule: the full-bleed contract, stated in CSS as well as in the markup's utilities, so the
   stage is sized before the browser build compiles. */

.tgb-06 {
  width: 100%;
  min-height: 100svh;
}
/* Dark palette: the same tokens re-pointed, so every utility (and every /opacity modifier) follows. */

@media (prefers-color-scheme: dark) {
  .tgb-06:not([data-theme="light"]) {
    --color-tgb06-bg: #0a0e1f;
    --color-tgb06-bg: oklch(0.17 0.036 272.1);
    --color-tgb06-glow: #26307a66;
    --color-tgb06-glow: oklch(0.349 0.125 272.3 / 0.4);
    --color-tgb06-card: #101631;
    --color-tgb06-card: oklch(0.211 0.054 271.7);
    --color-tgb06-ink: #e8ebf8;
    --color-tgb06-ink: oklch(0.942 0.018 275.6);
    --color-tgb06-mut: #98a0c2;
    --color-tgb06-mut: oklch(0.711 0.05 274.7);
    --color-tgb06-line: #232b4e;
    --color-tgb06-line: oklch(0.301 0.064 272.3);
    --color-tgb06-a: #1d6fd8;
    --color-tgb06-a: oklch(0.554 0.178 257.2);
    --color-tgb06-b: #5b4cf0;
    --color-tgb06-b: oklch(0.538 0.234 279.1);
    --color-tgb06-c: #a21caf;
    --color-tgb06-c: oklch(0.518 0.226 323.9);
    --color-tgb06-d: #c2410c;
    --color-tgb06-d: oklch(0.553 0.174 38.4);
    --color-tgb06-e: #be185d;
    --color-tgb06-e: oklch(0.525 0.199 4);
    --color-tgb06-acc-ink: #b4bdff;
    --color-tgb06-acc-ink: oklch(0.815 0.094 278.1);
    --color-tgb06-ring: #a5b4fc;
    --color-tgb06-ring: oklch(0.785 0.104 274.7);
  }
}

.tgb-06[data-theme="dark"] {
  --color-tgb06-bg: #0a0e1f;
  --color-tgb06-bg: oklch(0.17 0.036 272.1);
  --color-tgb06-glow: #26307a66;
  --color-tgb06-glow: oklch(0.349 0.125 272.3 / 0.4);
  --color-tgb06-card: #101631;
  --color-tgb06-card: oklch(0.211 0.054 271.7);
  --color-tgb06-ink: #e8ebf8;
  --color-tgb06-ink: oklch(0.942 0.018 275.6);
  --color-tgb06-mut: #98a0c2;
  --color-tgb06-mut: oklch(0.711 0.05 274.7);
  --color-tgb06-line: #232b4e;
  --color-tgb06-line: oklch(0.301 0.064 272.3);
  --color-tgb06-a: #1d6fd8;
  --color-tgb06-a: oklch(0.554 0.178 257.2);
  --color-tgb06-b: #5b4cf0;
  --color-tgb06-b: oklch(0.538 0.234 279.1);
  --color-tgb06-c: #a21caf;
  --color-tgb06-c: oklch(0.518 0.226 323.9);
  --color-tgb06-d: #c2410c;
  --color-tgb06-d: oklch(0.553 0.174 38.4);
  --color-tgb06-e: #be185d;
  --color-tgb06-e: oklch(0.525 0.199 4);
  --color-tgb06-acc-ink: #b4bdff;
  --color-tgb06-acc-ink: oklch(0.815 0.094 278.1);
  --color-tgb06-ring: #a5b4fc;
  --color-tgb06-ring: oklch(0.785 0.104 274.7);
}
```
