---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-animated-gradient-button-with-staggered-shutter-hover/"
title: "Tailwind CSS Animated Gradient Button with Staggered Shutter Hover"
section: "components"
category: "tailwind-css-gradient-buttons"
category_name: "Tailwind CSS Gradient Buttons"
description: "A case-study CTA cut into six vertical strips that roll from a sunset gradient to an ocean gradient in a staggered left-to-right wave on hover and keyboard…"
has_js: "false"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS Animated Gradient Button with Staggered Shutter Hover
Source: https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-animated-gradient-button-with-staggered-shutter-hover/

A case-study CTA cut into six vertical strips that roll from a sunset gradient to an ocean gradient in a staggered left-to-right wave on hover and keyboard focus. Each strip windows its own column of one continuous gradient, so at rest the seams are invisible; the stagger is a per-slice [--i:N] utility feeding a calc()'d transition delay. Zero JavaScript.
## HTML
```html
<section class="tgb-20 w-full min-h-svh grid place-items-center bg-tgb20-bg px-4 py-16 font-tgb20-sans text-tgb20-ink antialiased sm:px-6" aria-label="Tailwind CSS animated gradient button with staggered shutter hover demo">
  <article class="grid w-full max-w-[36rem] justify-items-center text-center">
    <p class="text-[11px] font-semibold tracking-[0.24em] text-tgb20-mut uppercase">Case study · <span class="tabular-nums">07</span></p>
    <h2 class="mt-4 font-tgb20-serif text-[clamp(36px,7vw,54px)] leading-[1.02] font-normal tracking-[-0.02em] text-balance">Concrete <em class="bg-linear-to-r from-tgb20-a1 via-tgb20-a2 to-tgb20-a3 bg-clip-text pe-1 text-transparent">&amp;</em> Fog</h2>
    <p class="mt-4 max-w-[40ch] font-tgb20-serif text-[17px] leading-relaxed text-tgb20-mut text-pretty">How a brutalist architecture archive in Porto was rebuilt as a single-page experience &mdash; lighter, calmer and twice as legible.</p>

    <div class="mt-6 flex items-center gap-3 text-start">
      <span aria-hidden="true" class="grid size-9 place-items-center rounded-full bg-tgb20-avatar text-[12px] font-semibold text-tgb20-ink ring-1 ring-tgb20-line">MR</span>
      <p class="text-[13px] leading-snug"><span class="font-semibold">Marta Reis</span><br><span class="text-tgb20-mut">Design lead, Atelier Norte</span></p>
    </div>

    <dl class="mt-8 grid w-full max-w-[30rem] grid-cols-3 divide-x divide-tgb20-line rounded-2xl bg-tgb20-card ring-1 ring-tgb20-line">
      <div class="flex flex-col-reverse px-2 py-4"><dt class="mt-1.5 text-[11.5px] text-tgb20-mut"><span class="sr-only">Page weight: </span><span aria-hidden="true">page weight</span></dt><dd class="font-tgb20-serif text-[24px] leading-none tabular-nums">&minus;40%</dd></div>
      <div class="flex flex-col-reverse px-2 py-4"><dt class="mt-1.5 text-[11.5px] text-tgb20-mut"><span class="sr-only">Legibility score: </span><span aria-hidden="true">legibility</span></dt><dd class="font-tgb20-serif text-[24px] leading-none tabular-nums">2.1&times;</dd></div>
      <div class="flex flex-col-reverse px-2 py-4"><dt class="mt-1.5 text-[11.5px] text-tgb20-mut"><span class="sr-only">Largest contentful paint: </span><span aria-hidden="true">LCP</span></dt><dd class="font-tgb20-serif text-[24px] leading-none tabular-nums">0.9 s</dd></div>
    </dl>

    <button type="button" class="group relative isolate mt-9 inline-flex min-h-14 cursor-pointer overflow-hidden rounded-[14px] shadow-tgb20-a transition-[box-shadow,scale] duration-[600ms] ease-out hover:shadow-tgb20-b focus-visible:shadow-tgb20-b focus-visible:outline-[2.5px] focus-visible:outline-offset-4 focus-visible:outline-tgb20-focus active:scale-[.98] motion-reduce:transition-none">
      <span aria-hidden="true" class="absolute inset-0 -z-10 flex">
        <span class="tgb20-slice [--i:0] after:translate-y-full group-hover:before:-translate-y-full group-hover:after:translate-y-0 group-focus-visible:before:-translate-y-full group-focus-visible:after:translate-y-0"></span>
        <span class="tgb20-slice [--i:1] after:translate-y-full group-hover:before:-translate-y-full group-hover:after:translate-y-0 group-focus-visible:before:-translate-y-full group-focus-visible:after:translate-y-0"></span>
        <span class="tgb20-slice [--i:2] after:translate-y-full group-hover:before:-translate-y-full group-hover:after:translate-y-0 group-focus-visible:before:-translate-y-full group-focus-visible:after:translate-y-0"></span>
        <span class="tgb20-slice [--i:3] after:translate-y-full group-hover:before:-translate-y-full group-hover:after:translate-y-0 group-focus-visible:before:-translate-y-full group-focus-visible:after:translate-y-0"></span>
        <span class="tgb20-slice [--i:4] after:translate-y-full group-hover:before:-translate-y-full group-hover:after:translate-y-0 group-focus-visible:before:-translate-y-full group-focus-visible:after:translate-y-0"></span>
        <span class="tgb20-slice [--i:5] after:translate-y-full group-hover:before:-translate-y-full group-hover:after:translate-y-0 group-focus-visible:before:-translate-y-full group-focus-visible:after:translate-y-0"></span>
      </span>
      <span class="inline-flex items-center gap-2.5 px-8 text-[15px] font-semibold tracking-[0.04em] text-white [text-shadow:0_1px_2px_rgb(0_0_0/0.2)] transition-[letter-spacing] duration-[550ms] ease-tgb20 group-hover:tracking-[0.09em] group-focus-visible:tracking-[0.09em] motion-reduce:transition-none">
        Read the case study
        <svg viewBox="0 0 20 20" width="17" height="17" aria-hidden="true" focusable="false" class="transition-[translate] delay-[120ms] duration-[550ms] ease-tgb20 group-hover:translate-x-1.5 group-focus-visible:translate-x-1.5 motion-reduce:transition-none"><path d="M4 10h11.5m-4.5-5 5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>
      </span>
    </button>
    <p class="mt-4 text-[12.5px] text-tgb20-mut">12 min read · No paywall · Updated Oct 2026</p>
  </article>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tgb20-bg: #f4f1ea;
  --color-tgb20-bg: oklch(0.959 0.01 87.5);
  --color-tgb20-card: #fbf9f4;
  --color-tgb20-card: oklch(0.982 0.007 88.6);
  --color-tgb20-ink: #1c1917;
  --color-tgb20-ink: oklch(0.216 0.006 56);
  --color-tgb20-mut: #625b55;
  --color-tgb20-mut: oklch(0.476 0.013 63.1);
  --color-tgb20-line: #e2dcd0;
  --color-tgb20-line: oklch(0.896 0.017 84.6);
  --color-tgb20-avatar: #e7dfd1;
  --color-tgb20-avatar: oklch(0.906 0.021 81.8);
  --color-tgb20-a1: #c2410c;
  --color-tgb20-a1: oklch(0.553 0.174 38.4);
  --color-tgb20-a2: #e11d48;
  --color-tgb20-a2: oklch(0.586 0.222 17.6);
  --color-tgb20-a3: #7c3aed;
  --color-tgb20-a3: oklch(0.541 0.247 293);
  --color-tgb20-b1: #0e7490;
  --color-tgb20-b1: oklch(0.52 0.094 223.1);
  --color-tgb20-b2: #2563eb;
  --color-tgb20-b2: oklch(0.546 0.215 262.9);
  --color-tgb20-b3: #4f46e5;
  --color-tgb20-b3: oklch(0.511 0.23 277);
  --color-tgb20-focus: #2563eb;
  --color-tgb20-focus: oklch(0.546 0.215 262.9);
  --font-tgb20-serif: 'Fraunces', Georgia, 'Times New Roman', serif;
  --font-tgb20-sans: 'DM Sans', ui-sans-serif, system-ui, sans-serif;
  --shadow-tgb20-a: 0 18px 34px -16px oklch(0.58 0.22 15 / 0.55), inset 0 1px 0 oklch(1 0 0 / 0.18);
  --shadow-tgb20-b: 0 18px 34px -16px oklch(0.55 0.2 262 / 0.6), inset 0 1px 0 oklch(1 0 0 / 0.18);
  --ease-tgb20: cubic-bezier(0.76, 0, 0.24, 1);
}
/* Six windows onto one gradient: both pseudo-layers paint the whole surface and show their own column. */

@utility tgb20-slice {
  position: relative;
  flex: 1 1 0%;
  overflow: hidden;
  margin-inline-end: -0.5px;

  &::before,
    &::after {
    content: "";
    position: absolute;
    inset: 0;
    background-image: var(--tgb20-grad-a);
    background-size: calc(var(--tgb20-n) * 100% + 3px) 100%;
    background-position: calc(var(--i) / (var(--tgb20-n) - 1) * 100%) 0;
    transition: translate 0.55s var(--ease-tgb20) calc(var(--i) * 55ms);
  }

  &::after {
    background-image: var(--tgb20-grad-b);
  }

  @media (prefers-reduced-motion: reduce) {
    &::before,
        &::after {
      transition-duration: 0.01ms;
      transition-delay: 0s;
    }
  }
}
/* Root rule: the full-bleed contract, plus the two gradient moods and the slice count. */

.tgb-20 {
  width: 100%;
  min-height: 100svh;
  --tgb20-n: 6;
  --tgb20-grad-a: linear-gradient(110deg, var(--color-tgb20-a1) 0%, var(--color-tgb20-a2) 52%, var(--color-tgb20-a3) 100%);
  --tgb20-grad-b: linear-gradient(110deg, var(--color-tgb20-b1) 0%, var(--color-tgb20-b2) 52%, var(--color-tgb20-b3) 100%);
}

@media (prefers-color-scheme: dark) {
  .tgb-20:not([data-theme="light"]) {
    --color-tgb20-bg: #171412;
    --color-tgb20-bg: oklch(0.194 0.006 56);
    --color-tgb20-card: #1f1b18;
    --color-tgb20-card: oklch(0.226 0.008 59.2);
    --color-tgb20-ink: #f3eee6;
    --color-tgb20-ink: oklch(0.951 0.012 79.8);
    --color-tgb20-mut: #b0a79c;
    --color-tgb20-mut: oklch(0.733 0.019 73);
    --color-tgb20-line: #36302a;
    --color-tgb20-line: oklch(0.314 0.014 67.3);
    --color-tgb20-avatar: #3a332c;
    --color-tgb20-avatar: oklch(0.326 0.016 67.2);
    --color-tgb20-focus: #93c5fd;
    --color-tgb20-focus: oklch(0.809 0.096 251.8);
  }
}

.tgb-20[data-theme="dark"] {
  --color-tgb20-bg: #171412;
  --color-tgb20-bg: oklch(0.194 0.006 56);
  --color-tgb20-card: #1f1b18;
  --color-tgb20-card: oklch(0.226 0.008 59.2);
  --color-tgb20-ink: #f3eee6;
  --color-tgb20-ink: oklch(0.951 0.012 79.8);
  --color-tgb20-mut: #b0a79c;
  --color-tgb20-mut: oklch(0.733 0.019 73);
  --color-tgb20-line: #36302a;
  --color-tgb20-line: oklch(0.314 0.014 67.3);
  --color-tgb20-avatar: #3a332c;
  --color-tgb20-avatar: oklch(0.326 0.016 67.2);
  --color-tgb20-focus: #93c5fd;
  --color-tgb20-focus: oklch(0.809 0.096 251.8);
}
```
