---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-gradient-text-button-with-animated-bg-clip-text/"
title: "Tailwind CSS Gradient Text Button with Animated bg-clip-text"
section: "components"
category: "tailwind-css-gradient-buttons"
category_name: "Tailwind CSS Gradient Buttons"
description: "Two quiet studio pills &mdash; a hairline outline and a solid ink twin &mdash; whose labels carry an oil-slick gradient through bg-clip-text text-transparent."
has_js: "false"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS Gradient Text Button with Animated bg-clip-text
Source: https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-gradient-text-button-with-animated-bg-clip-text/

Two quiet studio pills &mdash; a hairline outline and a solid ink twin &mdash; whose labels carry an oil-slick gradient through bg-clip-text text-transparent. On hover or focus the 300% canvas slides with group-hover:bg-right and the hues pour through the letterforms. Each pill reads its own stop set from @theme, so the gradient clears 4.5:1 on white and on ink, in both themes.
## HTML
```html
<section class="tgb-08 w-full min-h-svh grid place-items-center bg-tgb08-bg px-5 py-14 font-tgb08-sans text-tgb08-ink antialiased selection:bg-tgb08-ink selection:text-tgb08-bg" aria-label="Tailwind CSS gradient text button demo">
  <div class="grid w-full max-w-[36rem] justify-items-center text-center">
    <div class="flex w-full flex-wrap items-center justify-center gap-x-5 gap-y-3 sm:justify-between">
      <p class="text-[13px] font-bold tracking-[0.32em] uppercase">Mono<span class="text-tgb08-mut" aria-hidden="true">/</span>Studio</p>
      <p class="inline-flex items-center gap-2 rounded-full px-3 py-1.5 text-[12px] font-semibold text-tgb08-mut ring-1 ring-tgb08-line"><span aria-hidden="true" class="size-1.5 rounded-full bg-tgb08-dot shadow-[0_0_0_3px] shadow-tgb08-dot/20"></span>Booking projects for Q1</p>
    </div>
    <h2 class="mt-14 font-tgb08-serif text-[clamp(34px,7vw,52px)] leading-[1.04] font-medium tracking-[-0.025em] text-balance">Brand systems for the <em class="font-normal">post-template</em> era.</h2>
    <p class="mt-5 max-w-[28rem] text-[15.5px] leading-relaxed text-tgb08-mut text-pretty">Identity, type and motion for software companies that would rather not look like everyone else. Twelve-week engagements, one senior team.</p>
    <div class="mt-9 flex w-full flex-wrap justify-center gap-3 sm:gap-4">
      <button type="button" class="group inline-flex min-h-13 items-center justify-center gap-2 rounded-full bg-tgb08-pill px-8 text-[16px] font-extrabold tracking-[-0.01em] shadow-tgb08-pill ring-1 ring-tgb08-line transition-[translate,box-shadow] duration-300 ease-out hover:-translate-y-0.5 hover:shadow-tgb08-pill-hover hover:ring-tgb08-line-strong focus-visible:outline-3 focus-visible:outline-offset-3 focus-visible:outline-tgb08-ring active:translate-y-0 motion-reduce:transition-none motion-reduce:hover:translate-y-0 max-[25rem]:w-full">
        <span class="inline-block bg-[linear-gradient(100deg,var(--color-tgb08-a1),var(--color-tgb08-a2)_30%,var(--color-tgb08-a3)_60%,var(--color-tgb08-a4)_85%,var(--color-tgb08-a1))] bg-[length:300%_auto] bg-left bg-clip-text text-transparent transition-[background-position] duration-800 ease-[cubic-bezier(.22,1,.36,1)] group-hover:bg-right group-focus-visible:bg-right motion-reduce:transition-none">See our work</span>
        <svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false" class="text-tgb08-a3 transition-transform duration-300 group-hover:translate-x-0.5 motion-reduce:transition-none"><path d="M4.5 10h11m-4.5-4.5L15.5 10 11 14.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>
      </button>
      <button type="button" class="group inline-flex min-h-13 items-center justify-center rounded-full bg-tgb08-solid px-8 text-[16px] font-extrabold tracking-[-0.01em] ring-1 ring-tgb08-solid transition-[translate,box-shadow] duration-300 ease-out hover:-translate-y-0.5 hover:shadow-tgb08-solid-hover focus-visible:outline-3 focus-visible:outline-offset-3 focus-visible:outline-tgb08-ring active:translate-y-0 motion-reduce:transition-none motion-reduce:hover:translate-y-0 max-[25rem]:w-full">
        <span class="inline-block bg-[linear-gradient(100deg,var(--color-tgb08-b1),var(--color-tgb08-b2)_30%,var(--color-tgb08-b3)_60%,var(--color-tgb08-b4)_85%,var(--color-tgb08-b1))] bg-[length:300%_auto] bg-left bg-clip-text text-transparent transition-[background-position] duration-800 ease-[cubic-bezier(.22,1,.36,1)] group-hover:bg-right group-focus-visible:bg-right motion-reduce:transition-none">Start a project</span>
      </button>
    </div>
    <div class="mt-14 w-full border-t border-tgb08-line pt-6">
      <p class="text-[11.5px] font-semibold tracking-[0.18em] text-tgb08-mut uppercase">Selected clients</p>
      <ul class="mt-3 flex flex-wrap justify-center gap-x-6 gap-y-2 font-tgb08-serif text-[17px] text-tgb08-mut italic">
        <li>Northwind</li><li>Halcyon</li><li>Kestrel Labs</li><li>Juniper &amp; Co</li>
      </ul>
    </div>
    <p class="mt-8 text-[12.5px] text-tgb08-mut">Hover or Tab: the oil-slick gradient flows through the letters.</p>
  </div>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tgb08-bg: #fbfaf7;
  --color-tgb08-bg: oklch(0.985 0.004 91.4);
  --color-tgb08-ink: #16151a;
  --color-tgb08-ink: oklch(0.199 0.01 294.6);
  --color-tgb08-mut: #5c5a66;
  --color-tgb08-mut: oklch(0.474 0.019 293.3);
  --color-tgb08-line: #e2dfd8;
  --color-tgb08-line: oklch(0.904 0.01 87.5);
  --color-tgb08-line-strong: #c9c5bb;
  --color-tgb08-line-strong: oklch(0.824 0.014 88.7);
  --color-tgb08-pill: #ffffff;
  --color-tgb08-pill: oklch(1 0 0);
  --color-tgb08-solid: #141318;
  --color-tgb08-solid: oklch(0.19 0.01 294.6);
  --color-tgb08-dot: #15803d;
  --color-tgb08-dot: oklch(0.527 0.137 150.1);
  --color-tgb08-a1: #c2410c;
  --color-tgb08-a1: oklch(0.553 0.174 38.4);
  --color-tgb08-a2: #be185d;
  --color-tgb08-a2: oklch(0.525 0.199 4);
  --color-tgb08-a3: #6d28d9;
  --color-tgb08-a3: oklch(0.491 0.241 292.6);
  --color-tgb08-a4: #0e7490;
  --color-tgb08-a4: oklch(0.52 0.094 223.1);
  --color-tgb08-b1: #fcd34d;
  --color-tgb08-b1: oklch(0.879 0.153 91.6);
  --color-tgb08-b2: #f9a8d4;
  --color-tgb08-b2: oklch(0.823 0.11 346);
  --color-tgb08-b3: #c4b5fd;
  --color-tgb08-b3: oklch(0.811 0.101 293.6);
  --color-tgb08-b4: #67e8f9;
  --color-tgb08-b4: oklch(0.865 0.115 207.1);
  --color-tgb08-ring: #6d28d9;
  --color-tgb08-ring: oklch(0.491 0.241 292.6);
  --font-tgb08-sans: 'Manrope', ui-sans-serif, system-ui, sans-serif;
  --font-tgb08-serif: 'Fraunces', Georgia, serif;
  --shadow-tgb08-pill: 0 1px 2px oklch(0.2 0.02 280 / 0.06);
  --shadow-tgb08-pill-hover: 0 1px 2px oklch(0.2 0.02 280 / 0.06), 0 16px 34px -18px oklch(0.5 0.22 295 / 0.5);
  --shadow-tgb08-solid-hover: 0 18px 36px -18px oklch(0.2 0.03 280 / 0.6);
}
/* Root rule: the full-bleed contract. */

.tgb-08 {
  width: 100%;
  min-height: 100svh;
}
/* Dark palette: surfaces flip, and the two stop sets trade places so each pill keeps 4.5:1. */

@media (prefers-color-scheme: dark) {
  .tgb-08:not([data-theme="light"]) {
    --color-tgb08-bg: #0f0e13;
    --color-tgb08-bg: oklch(0.167 0.01 294.4);
    --color-tgb08-bg: oklch(0.167 0.01 294.4);
    --color-tgb08-ink: #f4f3f7;
    --color-tgb08-ink: oklch(0.966 0.005 297.7);
    --color-tgb08-ink: oklch(0.966 0.005 297.7);
    --color-tgb08-mut: #a8a5b4;
    --color-tgb08-mut: oklch(0.729 0.022 295);
    --color-tgb08-mut: oklch(0.729 0.022 295);
    --color-tgb08-line: #2c2a35;
    --color-tgb08-line: oklch(0.292 0.02 293.5);
    --color-tgb08-line: oklch(0.292 0.02 293.5);
    --color-tgb08-line-strong: #45424f;
    --color-tgb08-line-strong: oklch(0.387 0.022 295.9);
    --color-tgb08-line-strong: oklch(0.387 0.022 295.9);
    --color-tgb08-pill: #17161d;
    --color-tgb08-pill: oklch(0.205 0.014 291.7);
    --color-tgb08-pill: oklch(0.205 0.014 291.7);
    --color-tgb08-solid: #f6f5f1;
    --color-tgb08-solid: oklch(0.97 0.005 95.1);
    --color-tgb08-solid: oklch(0.97 0.005 95.1);
    --color-tgb08-dot: #4ade80;
    --color-tgb08-dot: oklch(0.8 0.182 151.7);
    --color-tgb08-dot: oklch(0.8 0.182 151.7);
    --color-tgb08-a1: #fcd34d;
    --color-tgb08-a1: oklch(0.879 0.153 91.6);
    --color-tgb08-a1: oklch(0.879 0.153 91.6);
    --color-tgb08-a2: #f9a8d4;
    --color-tgb08-a2: oklch(0.823 0.11 346);
    --color-tgb08-a2: oklch(0.823 0.11 346);
    --color-tgb08-a3: #c4b5fd;
    --color-tgb08-a3: oklch(0.811 0.101 293.6);
    --color-tgb08-a3: oklch(0.811 0.101 293.6);
    --color-tgb08-a4: #67e8f9;
    --color-tgb08-a4: oklch(0.865 0.115 207.1);
    --color-tgb08-a4: oklch(0.865 0.115 207.1);
    --color-tgb08-b1: #c2410c;
    --color-tgb08-b1: oklch(0.553 0.174 38.4);
    --color-tgb08-b1: oklch(0.553 0.174 38.4);
    --color-tgb08-b2: #be185d;
    --color-tgb08-b2: oklch(0.525 0.199 4);
    --color-tgb08-b2: oklch(0.525 0.199 4);
    --color-tgb08-b3: #6d28d9;
    --color-tgb08-b3: oklch(0.491 0.241 292.6);
    --color-tgb08-b3: oklch(0.491 0.241 292.6);
    --color-tgb08-b4: #0e7490;
    --color-tgb08-b4: oklch(0.52 0.094 223.1);
    --color-tgb08-b4: oklch(0.52 0.094 223.1);
    --color-tgb08-ring: #c4b5fd;
    --color-tgb08-ring: oklch(0.811 0.101 293.6);
    --color-tgb08-ring: oklch(0.811 0.101 293.6);
  }
}

.tgb-08[data-theme="dark"] {
  --color-tgb08-bg: #0f0e13;
  --color-tgb08-bg: oklch(0.167 0.01 294.4);
  --color-tgb08-bg: oklch(0.167 0.01 294.4);
  --color-tgb08-ink: #f4f3f7;
  --color-tgb08-ink: oklch(0.966 0.005 297.7);
  --color-tgb08-ink: oklch(0.966 0.005 297.7);
  --color-tgb08-mut: #a8a5b4;
  --color-tgb08-mut: oklch(0.729 0.022 295);
  --color-tgb08-mut: oklch(0.729 0.022 295);
  --color-tgb08-line: #2c2a35;
  --color-tgb08-line: oklch(0.292 0.02 293.5);
  --color-tgb08-line: oklch(0.292 0.02 293.5);
  --color-tgb08-line-strong: #45424f;
  --color-tgb08-line-strong: oklch(0.387 0.022 295.9);
  --color-tgb08-line-strong: oklch(0.387 0.022 295.9);
  --color-tgb08-pill: #17161d;
  --color-tgb08-pill: oklch(0.205 0.014 291.7);
  --color-tgb08-pill: oklch(0.205 0.014 291.7);
  --color-tgb08-solid: #f6f5f1;
  --color-tgb08-solid: oklch(0.97 0.005 95.1);
  --color-tgb08-solid: oklch(0.97 0.005 95.1);
  --color-tgb08-dot: #4ade80;
  --color-tgb08-dot: oklch(0.8 0.182 151.7);
  --color-tgb08-dot: oklch(0.8 0.182 151.7);
  --color-tgb08-a1: #fcd34d;
  --color-tgb08-a1: oklch(0.879 0.153 91.6);
  --color-tgb08-a1: oklch(0.879 0.153 91.6);
  --color-tgb08-a2: #f9a8d4;
  --color-tgb08-a2: oklch(0.823 0.11 346);
  --color-tgb08-a2: oklch(0.823 0.11 346);
  --color-tgb08-a3: #c4b5fd;
  --color-tgb08-a3: oklch(0.811 0.101 293.6);
  --color-tgb08-a3: oklch(0.811 0.101 293.6);
  --color-tgb08-a4: #67e8f9;
  --color-tgb08-a4: oklch(0.865 0.115 207.1);
  --color-tgb08-a4: oklch(0.865 0.115 207.1);
  --color-tgb08-b1: #c2410c;
  --color-tgb08-b1: oklch(0.553 0.174 38.4);
  --color-tgb08-b1: oklch(0.553 0.174 38.4);
  --color-tgb08-b2: #be185d;
  --color-tgb08-b2: oklch(0.525 0.199 4);
  --color-tgb08-b2: oklch(0.525 0.199 4);
  --color-tgb08-b3: #6d28d9;
  --color-tgb08-b3: oklch(0.491 0.241 292.6);
  --color-tgb08-b3: oklch(0.491 0.241 292.6);
  --color-tgb08-b4: #0e7490;
  --color-tgb08-b4: oklch(0.52 0.094 223.1);
  --color-tgb08-b4: oklch(0.52 0.094 223.1);
  --color-tgb08-ring: #c4b5fd;
  --color-tgb08-ring: oklch(0.811 0.101 293.6);
  --color-tgb08-ring: oklch(0.811 0.101 293.6);
}
```
