---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-sliding-gradient-button-with-hover-shine-sweep/"
title: "Tailwind CSS Sliding Gradient Button with Hover Shine Sweep"
section: "components"
category: "tailwind-css-gradient-buttons"
category_name: "Tailwind CSS Gradient Buttons"
description: "A music-player CTA whose grape&rarr;rose&rarr;ember gradient is painted on a 300%-wide canvas and slid fully across on hover with bg-left hover:bg-right,…"
has_js: "false"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS Sliding Gradient Button with Hover Shine Sweep
Source: https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-sliding-gradient-button-with-hover-shine-sweep/

A music-player CTA whose grape&rarr;rose&rarr;ember gradient is painted on a 300%-wide canvas and slid fully across on hover with bg-left hover:bg-right, while a skewed glint built from after: utilities surfs the same cubic-bezier(.22,1,.36,1) curve. Keyboard users get the identical sweep on focus-visible, and every stop is deep enough to keep white text above 4.5:1.
## HTML
```html
<section class="tgb-07 w-full min-h-svh grid place-items-center bg-tgb07-bg bg-[radial-gradient(70%_55%_at_12%_-8%,var(--color-tgb07-glow),transparent_70%),radial-gradient(60%_50%_at_100%_110%,var(--color-tgb07-glow2),transparent_70%)] px-4 py-14 font-tgb07-sans text-tgb07-ink antialiased" aria-label="Tailwind CSS sliding gradient button on a music player card demo">
  <div class="grid w-full max-w-[25rem] justify-items-center gap-5">
    <article aria-labelledby="tgb-07-track" class="w-full rounded-[28px] bg-tgb07-card p-5 shadow-tgb07-card ring-1 ring-tgb07-line sm:p-7">
      <div class="flex items-center gap-4">
        <div aria-hidden="true" class="relative grid size-16 shrink-0 place-items-center overflow-hidden rounded-2xl bg-[conic-gradient(from_220deg,var(--color-tgb07-hot),var(--color-tgb07-tang),var(--color-tgb07-grape),var(--color-tgb07-hot))] shadow-tgb07-art">
          <span class="absolute inset-0 bg-[radial-gradient(circle_at_30%_25%,rgb(255_255_255/0.35),transparent_55%)]"></span>
          <span class="size-4 rounded-full bg-tgb07-card ring-4 ring-black/15"></span>
        </div>
        <div class="min-w-0 flex-1">
          <p class="text-[11px] font-semibold tracking-[0.16em] text-tgb07-acc-ink uppercase">New release</p>
          <h2 id="tgb-07-track" class="mt-0.5 truncate text-[20px] leading-tight font-bold tracking-[-0.02em]">Neon Tangerine</h2>
          <p class="mt-0.5 truncate text-[13.5px] text-tgb07-mut">Velvet Static &middot; Midnight EP</p>
        </div>
        <button type="button" aria-label="Save Neon Tangerine to your library" class="grid size-11 shrink-0 place-items-center rounded-full text-tgb07-mut ring-1 ring-tgb07-line transition-colors duration-200 hover:bg-tgb07-hot/8 hover:text-tgb07-acc-ink focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tgb07-ring motion-reduce:transition-none">
          <svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" focusable="false"><path d="M10 16.5s-6-3.6-6-8.1A3.4 3.4 0 0 1 10 6.3a3.4 3.4 0 0 1 6 2.1c0 4.5-6 8.1-6 8.1Z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>
        </button>
      </div>
      <ul class="mt-5 flex flex-wrap gap-1.5" aria-label="Track details">
        <li class="rounded-full bg-tgb07-chip px-2.5 py-1 text-[11.5px] font-medium text-tgb07-mut ring-1 ring-tgb07-line ring-inset">Lossless</li>
        <li class="rounded-full bg-tgb07-chip px-2.5 py-1 text-[11.5px] font-medium text-tgb07-mut ring-1 ring-tgb07-line ring-inset">Spatial audio</li>
        <li class="rounded-full bg-tgb07-chip px-2.5 py-1 font-tgb07-mono text-[11px] font-medium text-tgb07-mut tabular-nums ring-1 ring-tgb07-line ring-inset">118 BPM</li>
      </ul>
      <div class="mt-5">
        <div role="progressbar" aria-label="Preview progress" aria-valuemin="0" aria-valuemax="214" aria-valuenow="81" aria-valuetext="1:21 of 3:34" class="h-1.5 overflow-hidden rounded-full bg-tgb07-track">
          <div class="h-full w-[38%] rounded-full bg-linear-to-r from-tgb07-grape via-tgb07-hot to-tgb07-tang"></div>
        </div>
        <div class="mt-2 flex justify-between font-tgb07-mono text-[11.5px] text-tgb07-mut tabular-nums" aria-hidden="true"><span>1:21</span><span>3:34</span></div>
      </div>
      <button type="button" class="relative mt-5 inline-flex min-h-14 w-full items-center justify-center gap-2.5 overflow-hidden rounded-2xl bg-[linear-gradient(90deg,var(--color-tgb07-grape)_0%,var(--color-tgb07-hot)_25%,var(--color-tgb07-tang)_50%,var(--color-tgb07-hot)_75%,var(--color-tgb07-grape)_100%)] bg-[length:300%_auto] bg-left px-7 text-[16px] font-bold tracking-[0.01em] text-white shadow-tgb07-btn [text-shadow:0_1px_1px_rgb(60_0_20/0.25)] transition-[background-position,translate,box-shadow,scale] duration-700 ease-[cubic-bezier(.22,1,.36,1)] after:pointer-events-none after:absolute after:inset-y-0 after:left-0 after:w-[22%] after:-translate-x-[130%] after:-skew-x-18 after:bg-[linear-gradient(100deg,transparent,rgb(255_255_255/0.4),transparent)] after:transition-[translate] after:duration-700 after:ease-[cubic-bezier(.22,1,.36,1)] hover:-translate-y-0.5 hover:bg-right hover:shadow-tgb07-btn-hover hover:after:translate-x-[560%] focus-visible:bg-right focus-visible:outline-3 focus-visible:outline-offset-3 focus-visible:outline-tgb07-ring focus-visible:after:translate-x-[560%] active:translate-y-0 active:scale-[.98] motion-reduce:transition-none motion-reduce:after:hidden motion-reduce:hover:translate-y-0">
        <svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" focusable="false" class="shrink-0"><path d="M6.5 4.6v10.8a.8.8 0 0 0 1.2.7l8.6-5.4a.8.8 0 0 0 0-1.4L7.7 3.9a.8.8 0 0 0-1.2.7Z" fill="currentColor"/></svg>
        Listen now
      </button>
      <p class="mt-3 text-center text-[12.5px] text-tgb07-mut tabular-nums">2.4M plays this week &middot; Free with ads</p>
    </article>
    <p class="max-w-[22rem] text-center text-[13px] text-tgb07-mut text-balance">Hover or Tab to the button: the 300% gradient slides across and a glint rides the same curve.</p>
    <p aria-hidden="true" class="rounded-full bg-tgb07-card px-3.5 py-2 text-center font-tgb07-mono text-[11px] text-tgb07-mut ring-1 ring-tgb07-line">bg-left &rarr; hover:bg-right &middot; after:translate-x</p>
  </div>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tgb07-bg: #fbf3f2;
  --color-tgb07-bg: oklch(0.97 0.009 26);
  --color-tgb07-glow: #f7c9dcb3;
  --color-tgb07-glow: oklch(0.881 0.057 351.6 / 0.7);
  --color-tgb07-glow2: #fed7aa99;
  --color-tgb07-glow2: oklch(0.901 0.073 70.7 / 0.6);
  --color-tgb07-card: #ffffff;
  --color-tgb07-card: oklch(1 0 0);
  --color-tgb07-ink: #2a0f1f;
  --color-tgb07-ink: oklch(0.217 0.051 345.6);
  --color-tgb07-mut: #6b4a5c;
  --color-tgb07-mut: oklch(0.451 0.052 345.5);
  --color-tgb07-line: #f0dde5;
  --color-tgb07-line: oklch(0.915 0.023 350.1);
  --color-tgb07-track: #f3e6eb;
  --color-tgb07-track: oklch(0.937 0.016 352);
  --color-tgb07-chip: #fbf0f4;
  --color-tgb07-chip: oklch(0.965 0.013 353.1);
  --color-tgb07-grape: #86198f;
  --color-tgb07-grape: oklch(0.452 0.192 324.6);
  --color-tgb07-hot: #be123c;
  --color-tgb07-hot: oklch(0.514 0.198 16.9);
  --color-tgb07-tang: #c2410c;
  --color-tgb07-tang: oklch(0.553 0.174 38.4);
  --color-tgb07-acc-ink: #a3123a;
  --color-tgb07-acc-ink: oklch(0.462 0.175 13.9);
  --color-tgb07-ring: #c2410c;
  --color-tgb07-ring: oklch(0.553 0.174 38.4);
  --font-tgb07-sans: 'Bricolage Grotesque', ui-sans-serif, system-ui, sans-serif;
  --font-tgb07-mono: 'JetBrains Mono', ui-monospace, monospace;
  --shadow-tgb07-card: 0 1px 2px oklch(0.3 0.08 350 / 0.06), 0 32px 64px -30px oklch(0.42 0.16 355 / 0.4);
  --shadow-tgb07-art: 0 10px 22px -8px oklch(0.52 0.22 15 / 0.55), inset 0 1px 0 oklch(1 0 0 / 0.3);
  --shadow-tgb07-btn: 0 14px 30px -12px oklch(0.5 0.21 10 / 0.62), 0 1px 2px oklch(0.3 0.12 350 / 0.25), inset 0 1px 0 oklch(1 0 0 / 0.24);
  --shadow-tgb07-btn-hover: 0 22px 40px -14px oklch(0.56 0.2 35 / 0.62), 0 1px 2px oklch(0.3 0.12 350 / 0.25), inset 0 1px 0 oklch(1 0 0 / 0.28);
}
/* Root rule: the full-bleed contract, stated in CSS as well as in the markup's utilities. */

.tgb-07 {
  width: 100%;
  min-height: 100svh;
}
/* Dark palette: the same tokens re-pointed; the button stops stay, the room goes velvet. */

@media (prefers-color-scheme: dark) {
  .tgb-07:not([data-theme="light"]) {
    --color-tgb07-bg: #170811;
    --color-tgb07-bg: oklch(0.162 0.031 344.1);
    --color-tgb07-bg: oklch(0.162 0.031 344.1);
    --color-tgb07-glow: #a21caf59;
    --color-tgb07-glow: oklch(0.518 0.226 323.9 / 0.35);
    --color-tgb07-glow: oklch(0.518 0.226 323.9 / 0.35);
    --color-tgb07-glow2: #c2410c33;
    --color-tgb07-glow2: oklch(0.553 0.174 38.4 / 0.2);
    --color-tgb07-glow2: oklch(0.553 0.174 38.4 / 0.2);
    --color-tgb07-card: #24101c;
    --color-tgb07-card: oklch(0.207 0.039 344.2);
    --color-tgb07-card: oklch(0.207 0.039 344.2);
    --color-tgb07-ink: #fdf2f7;
    --color-tgb07-ink: oklch(0.971 0.013 347.9);
    --color-tgb07-ink: oklch(0.971 0.013 347.9);
    --color-tgb07-mut: #c7a8b9;
    --color-tgb07-mut: oklch(0.764 0.043 344);
    --color-tgb07-mut: oklch(0.764 0.043 344);
    --color-tgb07-line: #3e2034;
    --color-tgb07-line: oklch(0.292 0.055 340.8);
    --color-tgb07-line: oklch(0.292 0.055 340.8);
    --color-tgb07-track: #3a1c2f;
    --color-tgb07-track: oklch(0.276 0.055 342.7);
    --color-tgb07-track: oklch(0.276 0.055 342.7);
    --color-tgb07-chip: #2f1626;
    --color-tgb07-chip: oklch(0.242 0.048 342.3);
    --color-tgb07-chip: oklch(0.242 0.048 342.3);
    --color-tgb07-acc-ink: #fda4af;
    --color-tgb07-acc-ink: oklch(0.81 0.106 11.6);
    --color-tgb07-acc-ink: oklch(0.81 0.106 11.6);
    --color-tgb07-ring: #fdba74;
    --color-tgb07-ring: oklch(0.837 0.117 66.3);
    --color-tgb07-ring: oklch(0.837 0.117 66.3);
  }
}

.tgb-07[data-theme="dark"] {
  --color-tgb07-bg: #170811;
  --color-tgb07-bg: oklch(0.162 0.031 344.1);
  --color-tgb07-bg: oklch(0.162 0.031 344.1);
  --color-tgb07-glow: #a21caf59;
  --color-tgb07-glow: oklch(0.518 0.226 323.9 / 0.35);
  --color-tgb07-glow: oklch(0.518 0.226 323.9 / 0.35);
  --color-tgb07-glow2: #c2410c33;
  --color-tgb07-glow2: oklch(0.553 0.174 38.4 / 0.2);
  --color-tgb07-glow2: oklch(0.553 0.174 38.4 / 0.2);
  --color-tgb07-card: #24101c;
  --color-tgb07-card: oklch(0.207 0.039 344.2);
  --color-tgb07-card: oklch(0.207 0.039 344.2);
  --color-tgb07-ink: #fdf2f7;
  --color-tgb07-ink: oklch(0.971 0.013 347.9);
  --color-tgb07-ink: oklch(0.971 0.013 347.9);
  --color-tgb07-mut: #c7a8b9;
  --color-tgb07-mut: oklch(0.764 0.043 344);
  --color-tgb07-mut: oklch(0.764 0.043 344);
  --color-tgb07-line: #3e2034;
  --color-tgb07-line: oklch(0.292 0.055 340.8);
  --color-tgb07-line: oklch(0.292 0.055 340.8);
  --color-tgb07-track: #3a1c2f;
  --color-tgb07-track: oklch(0.276 0.055 342.7);
  --color-tgb07-track: oklch(0.276 0.055 342.7);
  --color-tgb07-chip: #2f1626;
  --color-tgb07-chip: oklch(0.242 0.048 342.3);
  --color-tgb07-chip: oklch(0.242 0.048 342.3);
  --color-tgb07-acc-ink: #fda4af;
  --color-tgb07-acc-ink: oklch(0.81 0.106 11.6);
  --color-tgb07-acc-ink: oklch(0.81 0.106 11.6);
  --color-tgb07-ring: #fdba74;
  --color-tgb07-ring: oklch(0.837 0.117 66.3);
  --color-tgb07-ring: oklch(0.837 0.117 66.3);
}
```
