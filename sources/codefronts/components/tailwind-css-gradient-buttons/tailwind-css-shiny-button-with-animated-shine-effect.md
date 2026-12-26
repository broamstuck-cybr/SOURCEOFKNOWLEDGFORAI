---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-shiny-button-with-animated-shine-effect/"
title: "Tailwind CSS Shiny Button with Animated Shine Effect"
section: "components"
category: "tailwind-css-gradient-buttons"
category_name: "Tailwind CSS Gradient Buttons"
description: "A discount-coupon CTA on a royal&rarr;iris&rarr;blue gradient with a skewed white sheen that streaks across once every few seconds &mdash; the classic…"
has_js: "false"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS Shiny Button with Animated Shine Effect
Source: https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-shiny-button-with-animated-shine-effect/

A discount-coupon CTA on a royal&rarr;iris&rarr;blue gradient with a skewed white sheen that streaks across once every few seconds &mdash; the classic landing-page shine, tuned not to strobe. The sweep is an @theme animation (animate-tgb09-sheen) on an after: band, hover speeds it up with one arbitrary property, and reduced motion removes it.
## HTML
```html
<section class="tgb-09 w-full min-h-svh grid place-items-center bg-tgb09-bg bg-[radial-gradient(70%_60%_at_80%_0%,var(--color-tgb09-glow),transparent_70%)] px-4 py-14 font-tgb09-sans text-tgb09-ink antialiased" aria-label="Tailwind CSS shiny button with animated shine effect demo">
  <div class="grid w-full max-w-[25rem] justify-items-center gap-5">
    <article aria-labelledby="tgb-09-title" class="relative w-full overflow-hidden rounded-[26px] bg-tgb09-card text-center shadow-tgb09-card ring-1 ring-tgb09-line">
      <div aria-hidden="true" class="h-1.5 bg-linear-to-r from-tgb09-royal via-tgb09-blue to-tgb09-gold"></div>
      <div class="px-6 pt-8 pb-7 sm:px-8">
        <p class="inline-flex items-center gap-2 rounded-full bg-tgb09-chip px-3 py-1 text-[11.5px] font-bold tracking-[0.14em] text-tgb09-mut uppercase ring-1 ring-tgb09-line ring-inset"><span aria-hidden="true" class="size-1.5 rounded-full bg-tgb09-gold"></span>Summer drop &middot; 48h only</p>
        <h2 id="tgb-09-title" class="mt-5 flex items-baseline justify-center gap-2">
          <span class="bg-linear-120 from-tgb09-pct1 to-tgb09-pct2 bg-clip-text text-[64px] leading-none font-extrabold tracking-[-0.05em] text-transparent tabular-nums">30%</span>
          <span class="text-[20px] font-bold tracking-[-0.01em]">off everything</span>
        </h2>
        <p class="mx-auto mt-3 max-w-[18rem] text-[14px] leading-relaxed text-tgb09-mut text-pretty">On orders over $80 across the Solstice collection. Free returns, always.</p>
        <button type="button" class="relative isolate mt-7 inline-flex min-h-14 w-full items-center justify-center gap-2 overflow-hidden rounded-2xl bg-linear-120 from-tgb09-royal via-tgb09-iris via-45% to-tgb09-blue px-7 text-[16px] font-bold tracking-[0.01em] text-white shadow-tgb09-btn transition-[translate,box-shadow,scale] duration-250 ease-out after:pointer-events-none after:absolute after:-inset-y-1/4 after:left-0 after:w-[28%] after:-skew-x-20 after:bg-[linear-gradient(105deg,transparent_0%,rgb(255_255_255/0.05)_30%,rgb(255_255_255/0.55)_50%,rgb(255_255_255/0.05)_70%,transparent_100%)] after:animate-tgb09-sheen hover:-translate-y-0.5 hover:shadow-tgb09-btn-hover hover:after:[animation-duration:1.6s] focus-visible:outline-3 focus-visible:outline-offset-3 focus-visible:outline-tgb09-ring focus-visible:after:[animation-duration:1.6s] active:translate-y-0 active:scale-[.985] motion-reduce:transition-none motion-reduce:after:hidden motion-reduce:hover:translate-y-0">
          <span class="relative z-10">Claim your offer</span>
          <svg viewBox="0 0 20 20" width="17" height="17" aria-hidden="true" focusable="false" class="relative z-10"><path d="M4.5 10h11m-4.5-4.5L15.5 10 11 14.5" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>
        </button>
      </div>
      <div aria-hidden="true" class="relative h-0 border-t-2 border-dashed border-tgb09-line">
        <span class="absolute -top-3.5 -left-3.5 size-7 rounded-full bg-tgb09-bg"></span>
        <span class="absolute -top-3.5 -right-3.5 size-7 rounded-full bg-tgb09-bg"></span>
      </div>
      <dl class="flex items-center justify-between gap-4 px-6 py-5 text-left sm:px-8">
        <div>
          <dt class="text-[11px] font-bold tracking-[0.14em] text-tgb09-mut uppercase">Code</dt>
          <dd class="mt-1.5"><span class="rounded-lg border border-dashed border-tgb09-chip-line bg-tgb09-chip px-2.5 py-1 font-tgb09-mono text-[14px] font-semibold tracking-[0.06em] text-tgb09-ink">SOLSTICE30</span></dd>
        </div>
        <div class="text-right">
          <dt class="text-[11px] font-bold tracking-[0.14em] text-tgb09-mut uppercase">Ends in</dt>
          <dd class="mt-1.5 font-tgb09-mono text-[16px] font-semibold text-tgb09-ink tabular-nums"><time datetime="PT47H59M">47:59:12</time></dd>
        </div>
      </dl>
    </article>
    <p class="max-w-[22rem] text-center text-[13px] text-tgb09-mut text-balance">The sheen crosses once every 4.2 seconds, then rests. Hover or focus the button to make it eager.</p>
  </div>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tgb09-bg: #f3f0ff;
  --color-tgb09-bg: oklch(0.962 0.02 295.2);
  --color-tgb09-glow: #dbeafecc;
  --color-tgb09-glow: oklch(0.932 0.032 255.6 / 0.8);
  --color-tgb09-card: #ffffff;
  --color-tgb09-card: oklch(1 0 0);
  --color-tgb09-ink: #1e1446;
  --color-tgb09-ink: oklch(0.239 0.089 286.7);
  --color-tgb09-mut: #5b5285;
  --color-tgb09-mut: oklch(0.47 0.082 291);
  --color-tgb09-line: #e3ddfa;
  --color-tgb09-line: oklch(0.911 0.04 295.1);
  --color-tgb09-chip: #f4f1ff;
  --color-tgb09-chip: oklch(0.965 0.019 295.9);
  --color-tgb09-chip-line: #c9bdf3;
  --color-tgb09-chip-line: oklch(0.826 0.076 294.9);
  --color-tgb09-pct1: #4c1d95;
  --color-tgb09-pct1: oklch(0.38 0.178 293.7);
  --color-tgb09-pct2: #2563eb;
  --color-tgb09-pct2: oklch(0.546 0.215 262.9);
  --color-tgb09-royal: #4c1d95;
  --color-tgb09-royal: oklch(0.38 0.178 293.7);
  --color-tgb09-iris: #6d28d9;
  --color-tgb09-iris: oklch(0.491 0.241 292.6);
  --color-tgb09-blue: #2563eb;
  --color-tgb09-blue: oklch(0.546 0.215 262.9);
  --color-tgb09-gold: #eab308;
  --color-tgb09-gold: oklch(0.795 0.162 86);
  --color-tgb09-ring: #2563eb;
  --color-tgb09-ring: oklch(0.546 0.215 262.9);
  --font-tgb09-sans: 'Plus Jakarta Sans', ui-sans-serif, system-ui, sans-serif;
  --font-tgb09-mono: 'IBM Plex Mono', ui-monospace, monospace;
  --shadow-tgb09-card: 0 1px 2px oklch(0.3 0.1 290 / 0.06), 0 30px 64px -30px oklch(0.38 0.2 290 / 0.42);
  --shadow-tgb09-btn: 0 12px 30px -10px oklch(0.47 0.24 293 / 0.6), inset 0 1px 0 oklch(1 0 0 / 0.22);
  --shadow-tgb09-btn-hover: 0 18px 40px -12px oklch(0.55 0.2 262 / 0.62), inset 0 1px 0 oklch(1 0 0 / 0.28);
  --animate-tgb09-sheen: tgb09-sheen 4.2s cubic-bezier(0.4, 0, 0.2, 1) infinite;

  @keyframes tgb09-sheen {
    0% {
      translate: -220% 0;
    }

    28%,
        100% {
      translate: 520% 0;
    }
  }
}
/* Root rule: the full-bleed contract. */

.tgb-09 {
  width: 100%;
  min-height: 100svh;
}
/* Dark palette: midnight indigo; the percentage lightens so it stays legible on the night card. */

@media (prefers-color-scheme: dark) {
  .tgb-09:not([data-theme="light"]) {
    --color-tgb09-bg: #0c0a22;
    --color-tgb09-bg: oklch(0.164 0.049 283.4);
    --color-tgb09-bg: oklch(0.164 0.049 283.4);
    --color-tgb09-glow: #312e8166;
    --color-tgb09-glow: oklch(0.359 0.135 278.7 / 0.4);
    --color-tgb09-glow: oklch(0.359 0.135 278.7 / 0.4);
    --color-tgb09-card: #16123a;
    --color-tgb09-card: oklch(0.215 0.074 282.7);
    --color-tgb09-card: oklch(0.215 0.074 282.7);
    --color-tgb09-ink: #f3f0ff;
    --color-tgb09-ink: oklch(0.962 0.02 295.2);
    --color-tgb09-ink: oklch(0.962 0.02 295.2);
    --color-tgb09-mut: #b4acd8;
    --color-tgb09-mut: oklch(0.766 0.063 293.2);
    --color-tgb09-mut: oklch(0.766 0.063 293.2);
    --color-tgb09-line: #2d2662;
    --color-tgb09-line: oklch(0.313 0.102 284.1);
    --color-tgb09-line: oklch(0.313 0.102 284.1);
    --color-tgb09-chip: #211a4f;
    --color-tgb09-chip: oklch(0.262 0.093 283.9);
    --color-tgb09-chip: oklch(0.262 0.093 283.9);
    --color-tgb09-chip-line: #4b3f8f;
    --color-tgb09-chip-line: oklch(0.424 0.127 286.5);
    --color-tgb09-chip-line: oklch(0.424 0.127 286.5);
    --color-tgb09-pct1: #c4b5fd;
    --color-tgb09-pct1: oklch(0.811 0.101 293.6);
    --color-tgb09-pct1: oklch(0.811 0.101 293.6);
    --color-tgb09-pct2: #93c5fd;
    --color-tgb09-pct2: oklch(0.809 0.096 251.8);
    --color-tgb09-pct2: oklch(0.809 0.096 251.8);
    --color-tgb09-gold: #facc15;
    --color-tgb09-gold: oklch(0.861 0.173 91.9);
    --color-tgb09-gold: oklch(0.861 0.173 91.9);
    --color-tgb09-ring: #93c5fd;
    --color-tgb09-ring: oklch(0.809 0.096 251.8);
    --color-tgb09-ring: oklch(0.809 0.096 251.8);
  }
}

.tgb-09[data-theme="dark"] {
  --color-tgb09-bg: #0c0a22;
  --color-tgb09-bg: oklch(0.164 0.049 283.4);
  --color-tgb09-bg: oklch(0.164 0.049 283.4);
  --color-tgb09-glow: #312e8166;
  --color-tgb09-glow: oklch(0.359 0.135 278.7 / 0.4);
  --color-tgb09-glow: oklch(0.359 0.135 278.7 / 0.4);
  --color-tgb09-card: #16123a;
  --color-tgb09-card: oklch(0.215 0.074 282.7);
  --color-tgb09-card: oklch(0.215 0.074 282.7);
  --color-tgb09-ink: #f3f0ff;
  --color-tgb09-ink: oklch(0.962 0.02 295.2);
  --color-tgb09-ink: oklch(0.962 0.02 295.2);
  --color-tgb09-mut: #b4acd8;
  --color-tgb09-mut: oklch(0.766 0.063 293.2);
  --color-tgb09-mut: oklch(0.766 0.063 293.2);
  --color-tgb09-line: #2d2662;
  --color-tgb09-line: oklch(0.313 0.102 284.1);
  --color-tgb09-line: oklch(0.313 0.102 284.1);
  --color-tgb09-chip: #211a4f;
  --color-tgb09-chip: oklch(0.262 0.093 283.9);
  --color-tgb09-chip: oklch(0.262 0.093 283.9);
  --color-tgb09-chip-line: #4b3f8f;
  --color-tgb09-chip-line: oklch(0.424 0.127 286.5);
  --color-tgb09-chip-line: oklch(0.424 0.127 286.5);
  --color-tgb09-pct1: #c4b5fd;
  --color-tgb09-pct1: oklch(0.811 0.101 293.6);
  --color-tgb09-pct1: oklch(0.811 0.101 293.6);
  --color-tgb09-pct2: #93c5fd;
  --color-tgb09-pct2: oklch(0.809 0.096 251.8);
  --color-tgb09-pct2: oklch(0.809 0.096 251.8);
  --color-tgb09-gold: #facc15;
  --color-tgb09-gold: oklch(0.861 0.173 91.9);
  --color-tgb09-gold: oklch(0.861 0.173 91.9);
  --color-tgb09-ring: #93c5fd;
  --color-tgb09-ring: oklch(0.809 0.096 251.8);
  --color-tgb09-ring: oklch(0.809 0.096 251.8);
}
```
