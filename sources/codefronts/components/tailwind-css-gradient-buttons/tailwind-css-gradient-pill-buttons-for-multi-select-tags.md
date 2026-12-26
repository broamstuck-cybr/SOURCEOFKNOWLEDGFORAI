---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-gradient-pill-buttons-for-multi-select-tags/"
title: "Tailwind CSS Gradient Pill Buttons for Multi-Select Tags"
section: "components"
category: "tailwind-css-gradient-buttons"
category_name: "Tailwind CSS Gradient Buttons"
description: "An onboarding topic picker built from six fully-rounded gradient pill buttons, each with its own duotone."
has_js: "false"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS Gradient Pill Buttons for Multi-Select Tags
Source: https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-gradient-pill-buttons-for-multi-select-tags/

An onboarding topic picker built from six fully-rounded gradient pill buttons, each with its own duotone. Every pill is a <label> wrapping a real checkbox, so has-checked: turns the gradient on, a check mark slides in, a hue-matched glow appears and a pure-CSS counter reports &ldquo;2 of 6 selected&rdquo; &mdash; and the footer button flips from Skip for now to a gradient Continue &mdash; all with zero JavaScript.
## HTML
```html
<section class="tgb-14 w-full min-h-svh grid place-items-center bg-tgb14-bg bg-[radial-gradient(var(--color-tgb14-dot)_1px,transparent_1px)] bg-[size:22px_22px] px-4 py-14 font-tgb14-sans text-tgb14-ink antialiased" aria-label="Tailwind CSS gradient pill buttons for multi-select tags demo">
  <div class="w-full max-w-[35rem] rounded-[28px] bg-tgb14-card p-6 shadow-tgb14-card ring-1 ring-tgb14-line sm:p-9">
    <div class="flex items-center justify-between gap-4">
      <p class="text-[12px] font-bold tracking-[0.14em] text-tgb14-mut uppercase">Step 2 of 3</p>
      <div class="flex gap-1.5" aria-hidden="true">
        <span class="h-1.5 w-7 rounded-full bg-linear-to-r from-tgb14-brand-a to-tgb14-brand-b"></span>
        <span class="h-1.5 w-7 rounded-full bg-linear-to-r from-tgb14-brand-a to-tgb14-brand-b"></span>
        <span class="h-1.5 w-7 rounded-full bg-tgb14-line"></span>
      </div>
    </div>
    <fieldset class="mt-6 min-w-0">
      <legend class="text-[clamp(24px,4vw,30px)] leading-[1.1] font-extrabold tracking-[-0.025em] text-balance">What are you into?</legend>
      <div class="group/f [counter-reset:tgb14] has-checked:[--tgb14-picked:1]">
      <p class="mt-2 text-[15px] leading-relaxed text-tgb14-mut text-pretty">Pick a few topics and we'll tune your Weekend Edition feed. You can change these any time.</p>
      <div class="mt-7 flex flex-wrap gap-2.5">
        <label class="group relative inline-flex min-h-11 cursor-pointer items-center gap-2 rounded-full bg-tgb14-card bg-[length:220%_100%] bg-[position:0%_50%] px-4.5 text-[14px] font-semibold text-tgb14-ink2 select-none ring-1 ring-tgb14-line transition-[translate,scale,box-shadow,color,background-color,background-position] duration-500 ease-[cubic-bezier(.16,1,.3,1)] ring-inset hover:-translate-y-0.5 hover:bg-tgb14-sun-a/8 hover:ring-tgb14-sun-a/45 active:scale-[.97] has-checked:bg-linear-110 has-checked:from-tgb14-sun-a has-checked:via-tgb14-sun-b has-checked:to-tgb14-sun-a has-checked:text-white has-checked:shadow-lg has-checked:shadow-tgb14-sun-b/35 has-checked:ring-transparent has-checked:hover:bg-[position:100%_50%] has-focus-visible:outline-2 has-focus-visible:outline-offset-3 has-focus-visible:outline-tgb14-sun-a motion-reduce:transition-none motion-reduce:hover:translate-y-0">
          <input type="checkbox" class="sr-only checked:[counter-increment:tgb14]" checked>
          <span aria-hidden="true" class="-me-2 grid w-0 place-items-center overflow-hidden opacity-0 transition-[width,opacity,margin] duration-300 group-has-checked:me-0 group-has-checked:w-4 group-has-checked:opacity-100 motion-reduce:transition-none"><svg viewBox="0 0 20 20" width="16" height="16" focusable="false" class="shrink-0"><path d="m4.5 10.5 3.5 3.5 7.5-8" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
          <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" focusable="false" class="shrink-0"><path d="M4 8h3l2-3h6l2 3h3v11H4z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><circle cx="12" cy="13" r="3.5" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>
          Photography
        </label>
        <label class="group relative inline-flex min-h-11 cursor-pointer items-center gap-2 rounded-full bg-tgb14-card bg-[length:220%_100%] bg-[position:0%_50%] px-4.5 text-[14px] font-semibold text-tgb14-ink2 select-none ring-1 ring-tgb14-line transition-[translate,scale,box-shadow,color,background-color,background-position] duration-500 ease-[cubic-bezier(.16,1,.3,1)] ring-inset hover:-translate-y-0.5 hover:bg-tgb14-reef-a/8 hover:ring-tgb14-reef-a/45 active:scale-[.97] has-checked:bg-linear-110 has-checked:from-tgb14-reef-a has-checked:via-tgb14-reef-b has-checked:to-tgb14-reef-a has-checked:text-white has-checked:shadow-lg has-checked:shadow-tgb14-reef-b/35 has-checked:ring-transparent has-checked:hover:bg-[position:100%_50%] has-focus-visible:outline-2 has-focus-visible:outline-offset-3 has-focus-visible:outline-tgb14-reef-a motion-reduce:transition-none motion-reduce:hover:translate-y-0">
          <input type="checkbox" class="sr-only checked:[counter-increment:tgb14]">
          <span aria-hidden="true" class="-me-2 grid w-0 place-items-center overflow-hidden opacity-0 transition-[width,opacity,margin] duration-300 group-has-checked:me-0 group-has-checked:w-4 group-has-checked:opacity-100 motion-reduce:transition-none"><svg viewBox="0 0 20 20" width="16" height="16" focusable="false" class="shrink-0"><path d="m4.5 10.5 3.5 3.5 7.5-8" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
          <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" focusable="false" class="shrink-0"><path d="M2.5 10c2.4-2.6 4.8-2.6 7.2 0s4.8 2.6 7.2 0c1.5-1.6 3-2 4.6-1.2M2.5 16c2.4-2.6 4.8-2.6 7.2 0s4.8 2.6 7.2 0c1.5-1.6 3-2 4.6-1.2" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>
          Freediving
        </label>
        <label class="group relative inline-flex min-h-11 cursor-pointer items-center gap-2 rounded-full bg-tgb14-card bg-[length:220%_100%] bg-[position:0%_50%] px-4.5 text-[14px] font-semibold text-tgb14-ink2 select-none ring-1 ring-tgb14-line transition-[translate,scale,box-shadow,color,background-color,background-position] duration-500 ease-[cubic-bezier(.16,1,.3,1)] ring-inset hover:-translate-y-0.5 hover:bg-tgb14-moss-a/8 hover:ring-tgb14-moss-a/45 active:scale-[.97] has-checked:bg-linear-110 has-checked:from-tgb14-moss-a has-checked:via-tgb14-moss-b has-checked:to-tgb14-moss-a has-checked:text-white has-checked:shadow-lg has-checked:shadow-tgb14-moss-b/35 has-checked:ring-transparent has-checked:hover:bg-[position:100%_50%] has-focus-visible:outline-2 has-focus-visible:outline-offset-3 has-focus-visible:outline-tgb14-moss-a motion-reduce:transition-none motion-reduce:hover:translate-y-0">
          <input type="checkbox" class="sr-only checked:[counter-increment:tgb14]" checked>
          <span aria-hidden="true" class="-me-2 grid w-0 place-items-center overflow-hidden opacity-0 transition-[width,opacity,margin] duration-300 group-has-checked:me-0 group-has-checked:w-4 group-has-checked:opacity-100 motion-reduce:transition-none"><svg viewBox="0 0 20 20" width="16" height="16" focusable="false" class="shrink-0"><path d="m4.5 10.5 3.5 3.5 7.5-8" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
          <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" focusable="false" class="shrink-0"><path d="m2.5 19.5 6.5-12 4.2 6.6 2.8-3.8 5.5 9.2Z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>
          Trail running
        </label>
        <label class="group relative inline-flex min-h-11 cursor-pointer items-center gap-2 rounded-full bg-tgb14-card bg-[length:220%_100%] bg-[position:0%_50%] px-4.5 text-[14px] font-semibold text-tgb14-ink2 select-none ring-1 ring-tgb14-line transition-[translate,scale,box-shadow,color,background-color,background-position] duration-500 ease-[cubic-bezier(.16,1,.3,1)] ring-inset hover:-translate-y-0.5 hover:bg-tgb14-berry-a/8 hover:ring-tgb14-berry-a/45 active:scale-[.97] has-checked:bg-linear-110 has-checked:from-tgb14-berry-a has-checked:via-tgb14-berry-b has-checked:to-tgb14-berry-a has-checked:text-white has-checked:shadow-lg has-checked:shadow-tgb14-berry-b/35 has-checked:ring-transparent has-checked:hover:bg-[position:100%_50%] has-focus-visible:outline-2 has-focus-visible:outline-offset-3 has-focus-visible:outline-tgb14-berry-a motion-reduce:transition-none motion-reduce:hover:translate-y-0">
          <input type="checkbox" class="sr-only checked:[counter-increment:tgb14]">
          <span aria-hidden="true" class="-me-2 grid w-0 place-items-center overflow-hidden opacity-0 transition-[width,opacity,margin] duration-300 group-has-checked:me-0 group-has-checked:w-4 group-has-checked:opacity-100 motion-reduce:transition-none"><svg viewBox="0 0 20 20" width="16" height="16" focusable="false" class="shrink-0"><path d="m4.5 10.5 3.5 3.5 7.5-8" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
          <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" focusable="false" class="shrink-0"><path d="M9 18V6l11-2v12" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><circle cx="6.5" cy="18" r="2.5" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="17.5" cy="16" r="2.5" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>
          Synthwave
        </label>
        <label class="group relative inline-flex min-h-11 cursor-pointer items-center gap-2 rounded-full bg-tgb14-card bg-[length:220%_100%] bg-[position:0%_50%] px-4.5 text-[14px] font-semibold text-tgb14-ink2 select-none ring-1 ring-tgb14-line transition-[translate,scale,box-shadow,color,background-color,background-position] duration-500 ease-[cubic-bezier(.16,1,.3,1)] ring-inset hover:-translate-y-0.5 hover:bg-tgb14-clay-a/8 hover:ring-tgb14-clay-a/45 active:scale-[.97] has-checked:bg-linear-110 has-checked:from-tgb14-clay-a has-checked:via-tgb14-clay-b has-checked:to-tgb14-clay-a has-checked:text-white has-checked:shadow-lg has-checked:shadow-tgb14-clay-b/35 has-checked:ring-transparent has-checked:hover:bg-[position:100%_50%] has-focus-visible:outline-2 has-focus-visible:outline-offset-3 has-focus-visible:outline-tgb14-clay-a motion-reduce:transition-none motion-reduce:hover:translate-y-0">
          <input type="checkbox" class="sr-only checked:[counter-increment:tgb14]">
          <span aria-hidden="true" class="-me-2 grid w-0 place-items-center overflow-hidden opacity-0 transition-[width,opacity,margin] duration-300 group-has-checked:me-0 group-has-checked:w-4 group-has-checked:opacity-100 motion-reduce:transition-none"><svg viewBox="0 0 20 20" width="16" height="16" focusable="false" class="shrink-0"><path d="m4.5 10.5 3.5 3.5 7.5-8" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
          <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" focusable="false" class="shrink-0"><path d="M9 3.5h6M10 3.5c0 3-4.5 5-4.5 10a6.5 6.5 0 0 0 13 0c0-5-4.5-7-4.5-10" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>
          Ceramics
        </label>
        <label class="group relative inline-flex min-h-11 cursor-pointer items-center gap-2 rounded-full bg-tgb14-card bg-[length:220%_100%] bg-[position:0%_50%] px-4.5 text-[14px] font-semibold text-tgb14-ink2 select-none ring-1 ring-tgb14-line transition-[translate,scale,box-shadow,color,background-color,background-position] duration-500 ease-[cubic-bezier(.16,1,.3,1)] ring-inset hover:-translate-y-0.5 hover:bg-tgb14-star-a/8 hover:ring-tgb14-star-a/45 active:scale-[.97] has-checked:bg-linear-110 has-checked:from-tgb14-star-a has-checked:via-tgb14-star-b has-checked:to-tgb14-star-a has-checked:text-white has-checked:shadow-lg has-checked:shadow-tgb14-star-b/35 has-checked:ring-transparent has-checked:hover:bg-[position:100%_50%] has-focus-visible:outline-2 has-focus-visible:outline-offset-3 has-focus-visible:outline-tgb14-star-a motion-reduce:transition-none motion-reduce:hover:translate-y-0">
          <input type="checkbox" class="sr-only checked:[counter-increment:tgb14]">
          <span aria-hidden="true" class="-me-2 grid w-0 place-items-center overflow-hidden opacity-0 transition-[width,opacity,margin] duration-300 group-has-checked:me-0 group-has-checked:w-4 group-has-checked:opacity-100 motion-reduce:transition-none"><svg viewBox="0 0 20 20" width="16" height="16" focusable="false" class="shrink-0"><path d="m4.5 10.5 3.5 3.5 7.5-8" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
          <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" focusable="false" class="shrink-0"><path d="m12 3 2.6 5.6 6.1.7-4.5 4.1 1.2 6L12 16.4l-5.4 3 1.2-6-4.5-4.1 6.1-.7Z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>
          Astronomy
        </label>
      </div>
      <div class="mt-8 flex flex-wrap items-center justify-between gap-4 border-t border-tgb14-line pt-6">
        <p class="text-[14px] text-tgb14-mut tabular-nums"><b class="font-bold text-tgb14-ink after:content-[counter(tgb14)]"></b> of 6 selected</p>
        <button type="button" class="inline-flex min-h-11 items-center gap-2 rounded-full px-5 text-[14px] font-bold text-tgb14-ink2 ring-1 ring-tgb14-line transition-[translate,box-shadow,color] duration-300 ring-inset hover:-translate-y-px hover:text-tgb14-ink focus-visible:outline-2 focus-visible:outline-offset-3 focus-visible:outline-tgb14-brand-a group-has-checked/f:bg-linear-to-r group-has-checked/f:from-tgb14-brand-a group-has-checked/f:to-tgb14-brand-b group-has-checked/f:text-white group-has-checked/f:shadow-lg group-has-checked/f:shadow-tgb14-brand-a/30 group-has-checked/f:ring-transparent motion-reduce:transition-none motion-reduce:hover:translate-y-0">
          <span class="group-has-checked/f:hidden">Skip for now</span>
          <span class="hidden group-has-checked/f:inline">Continue</span>
          <svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false"><path d="M4 10h11m-4-4.5L15.5 10 11 14.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>
        </button>
      </div>
      </div>
    </fieldset>
  </div>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tgb14-bg: #f5f6fb;
  --color-tgb14-bg: oklch(0.974 0.007 277.2);
  --color-tgb14-dot: #dde1ec;
  --color-tgb14-dot: oklch(0.910 0.016 270.0);
  --color-tgb14-card: #ffffff;
  --color-tgb14-card: oklch(1.000 0.000 0.0);
  --color-tgb14-ink: #121826;
  --color-tgb14-ink: oklch(0.210 0.029 266.1);
  --color-tgb14-ink2: #374151;
  --color-tgb14-ink2: oklch(0.373 0.031 259.7);
  --color-tgb14-mut: #5b6476;
  --color-tgb14-mut: oklch(0.502 0.031 264.2);
  --color-tgb14-line: #e0e4ee;
  --color-tgb14-line: oklch(0.919 0.014 268.5);
  --color-tgb14-brand-a: #4f46e5;
  --color-tgb14-brand-a: oklch(0.511 0.230 277.0);
  --color-tgb14-brand-b: #9333ea;
  --color-tgb14-brand-b: oklch(0.558 0.252 302.3);
  --color-tgb14-sun-a: #b45309;
  --color-tgb14-sun-a: oklch(0.555 0.146 49.0);
  --color-tgb14-sun-b: #be123c;
  --color-tgb14-sun-b: oklch(0.514 0.198 16.9);
  --color-tgb14-reef-a: #0e7490;
  --color-tgb14-reef-a: oklch(0.520 0.094 223.1);
  --color-tgb14-reef-b: #1d4ed8;
  --color-tgb14-reef-b: oklch(0.488 0.217 264.4);
  --color-tgb14-moss-a: #15803d;
  --color-tgb14-moss-a: oklch(0.527 0.137 150.1);
  --color-tgb14-moss-b: #0f766e;
  --color-tgb14-moss-b: oklch(0.511 0.086 186.4);
  --color-tgb14-berry-a: #a21caf;
  --color-tgb14-berry-a: oklch(0.518 0.226 323.9);
  --color-tgb14-berry-b: #6d28d9;
  --color-tgb14-berry-b: oklch(0.491 0.241 292.6);
  --color-tgb14-clay-a: #9a3412;
  --color-tgb14-clay-a: oklch(0.470 0.143 37.3);
  --color-tgb14-clay-b: #be185d;
  --color-tgb14-clay-b: oklch(0.525 0.199 4.0);
  --color-tgb14-star-a: #0369a1;
  --color-tgb14-star-a: oklch(0.500 0.119 242.7);
  --color-tgb14-star-b: #4338ca;
  --color-tgb14-star-b: oklch(0.457 0.215 277.0);
  --font-tgb14-sans: 'Plus Jakarta Sans', system-ui, sans-serif;
  --shadow-tgb14-card: 0 1px 2px oklch(0.3 0.03 260 / 0.06), 0 28px 60px -30px oklch(0.3 0.06 260 / 0.3);
}
/* Root rule: the full-bleed contract, stated in CSS as well as in the markup's utilities, so the
   stage is sized before the browser build compiles. */

.tgb-14 {
  width: 100%;
  min-height: 100svh;
}
/* Dark palette: the same tokens re-pointed, so every utility (and every /opacity modifier) follows.
   The pill duotones stay put: their darker stops keep white labels above 4.5:1 on either theme. */

@media (prefers-color-scheme: dark) {
  .tgb-14:not([data-theme="light"]) {
    --color-tgb14-bg: #0a0c13;
    --color-tgb14-bg: oklch(0.156 0.015 272.2);
    --color-tgb14-dot: #1b2030;
    --color-tgb14-dot: oklch(0.246 0.031 270.6);
    --color-tgb14-card: #121622;
    --color-tgb14-card: oklch(0.202 0.025 269.9);
    --color-tgb14-ink: #eef1f8;
    --color-tgb14-ink: oklch(0.958 0.010 267.4);
    --color-tgb14-ink2: #cfd5e2;
    --color-tgb14-ink2: oklch(0.872 0.019 266.0);
    --color-tgb14-mut: #9ba4b8;
    --color-tgb14-mut: oklch(0.718 0.031 266.3);
    --color-tgb14-line: #273044;
    --color-tgb14-line: oklch(0.310 0.038 265.5);
    --color-tgb14-brand-a: #6366f1;
    --color-tgb14-brand-a: oklch(0.585 0.204 277.1);
    --color-tgb14-brand-b: #9333ea;
    --color-tgb14-brand-b: oklch(0.558 0.252 302.3);
  }
}

.tgb-14[data-theme="dark"] {
  --color-tgb14-bg: #0a0c13;
  --color-tgb14-bg: oklch(0.156 0.015 272.2);
  --color-tgb14-dot: #1b2030;
  --color-tgb14-dot: oklch(0.246 0.031 270.6);
  --color-tgb14-card: #121622;
  --color-tgb14-card: oklch(0.202 0.025 269.9);
  --color-tgb14-ink: #eef1f8;
  --color-tgb14-ink: oklch(0.958 0.010 267.4);
  --color-tgb14-ink2: #cfd5e2;
  --color-tgb14-ink2: oklch(0.872 0.019 266.0);
  --color-tgb14-mut: #9ba4b8;
  --color-tgb14-mut: oklch(0.718 0.031 266.3);
  --color-tgb14-line: #273044;
  --color-tgb14-line: oklch(0.310 0.038 265.5);
  --color-tgb14-brand-a: #6366f1;
  --color-tgb14-brand-a: oklch(0.585 0.204 277.1);
  --color-tgb14-brand-b: #9333ea;
  --color-tgb14-brand-b: oklch(0.558 0.252 302.3);
}
```
