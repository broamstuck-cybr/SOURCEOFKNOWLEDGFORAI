---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-search-bar-with-gradient-search-button/"
title: "Tailwind CSS Search Bar with Gradient Search Button"
section: "components"
category: "tailwind-css-gradient-buttons"
category_name: "Tailwind CSS Gradient Buttons"
description: "A travel-site hero where a rounded search input and a sunset-gradient Search button sit inside one seamless pill."
has_js: "false"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS Search Bar with Gradient Search Button
Source: https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-search-bar-with-gradient-search-button/

A travel-site hero where a rounded search input and a sunset-gradient Search button sit inside one seamless pill. Focusing the field lights a pink ring and a violet bloom around the whole bar via focus-within:, the pin icon picks up the accent through group-focus-within/bar:, and the button glides its gradient on hover &mdash; collapsing to an icon-only circle under 420px while keeping its accessible name.
## HTML
```html
<section class="tgb-15 relative isolate w-full min-h-svh grid place-items-center overflow-hidden bg-linear-to-b from-tgb15-bg-a via-tgb15-bg-b to-tgb15-bg-c px-4 py-16 font-tgb15-sans text-tgb15-ink antialiased" aria-label="Tailwind CSS search bar with gradient search button demo">
  <div aria-hidden="true" class="pointer-events-none absolute -top-24 left-[8%] -z-10 size-[26rem] rounded-full bg-tgb15-orb blur-3xl"></div>
  <div aria-hidden="true" class="pointer-events-none absolute right-[4%] -bottom-28 -z-10 size-[28rem] rounded-full bg-tgb15-orb2 blur-3xl"></div>
  <div class="w-full max-w-[36rem] text-center">
    <p class="inline-flex items-center gap-2 rounded-full bg-tgb15-chip px-3.5 py-1.5 text-[12.5px] font-semibold text-tgb15-mut ring-1 ring-tgb15-line backdrop-blur-sm tabular-nums"><span aria-hidden="true" class="size-1.5 rounded-full bg-linear-to-r from-tgb15-a to-tgb15-c"></span>12,400+ stays, tours and hidden beaches</p>
    <h2 class="mt-5 font-tgb15-display text-[clamp(38px,7vw,58px)] leading-[0.98] font-extrabold tracking-[-0.035em] text-balance">Where to <span class="bg-linear-to-r from-tgb15-hl-a via-tgb15-hl-b to-tgb15-hl-c bg-clip-text pe-1 text-transparent">next?</span></h2>
    <p class="mx-auto mt-4 max-w-[28rem] text-[16px] leading-relaxed text-tgb15-mut text-pretty">Search hand-picked places to stay and things to do, with free cancellation on most bookings.</p>
    <div role="search" aria-label="Destinations" class="group/bar mt-9 flex items-center gap-1.5 rounded-full bg-tgb15-card p-1.5 text-left shadow-tgb15-bar ring-1 ring-tgb15-line transition-[box-shadow] duration-300 focus-within:shadow-tgb15-bar-focus focus-within:ring-2 focus-within:ring-tgb15-b motion-reduce:transition-none">
      <svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false" class="ms-3.5 shrink-0 text-tgb15-ph transition-colors duration-300 group-focus-within/bar:text-tgb15-b"><path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11Z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><circle cx="12" cy="10" r="2.4" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>
      <label for="tgb-15-q" class="sr-only">Search destinations</label>
      <input id="tgb-15-q" type="search" autocomplete="off" placeholder="Try &quot;Lisbon in October&quot;" class="min-w-0 flex-1 bg-transparent py-3 pe-1 text-[16px] text-tgb15-ink outline-none placeholder:text-tgb15-ph [&::-webkit-search-cancel-button]:hidden">
      <button type="button" class="inline-flex min-h-12 shrink-0 items-center gap-2 rounded-full bg-linear-110 from-tgb15-a via-tgb15-b to-tgb15-c bg-[length:180%_100%] bg-[position:0%_50%] px-6 text-[15px] font-bold text-white shadow-tgb15-btn transition-[background-position,translate,scale,box-shadow] duration-500 ease-[cubic-bezier(.16,1,.3,1)] hover:-translate-y-px hover:bg-[position:100%_50%] hover:shadow-tgb15-btn-hover active:translate-y-0 active:scale-[.97] focus-visible:outline-3 focus-visible:outline-offset-3 focus-visible:outline-tgb15-c max-[420px]:min-w-12 max-[420px]:justify-center max-[420px]:px-0 motion-reduce:transition-none motion-reduce:hover:translate-y-0">
        <svg viewBox="0 0 24 24" width="17" height="17" aria-hidden="true" focusable="false" class="shrink-0"><circle cx="11" cy="11" r="6.5" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="m20 20-4-4" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>
        <span class="max-[420px]:sr-only">Search</span>
      </button>
    </div>
    <div class="mt-6 flex flex-wrap items-center justify-center gap-2">
      <span class="me-1 text-[12.5px] font-semibold tracking-[0.08em] text-tgb15-mut uppercase">Popular</span>
      <button type="button" class="inline-flex min-h-10 items-center rounded-full bg-tgb15-chip px-3.5 text-[13.5px] font-medium text-tgb15-mut ring-1 ring-tgb15-line backdrop-blur-sm transition-[color,box-shadow,translate] duration-200 ring-inset hover:-translate-y-px hover:text-tgb15-ink hover:ring-tgb15-b/50 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tgb15-b motion-reduce:transition-none motion-reduce:hover:translate-y-0">Kyoto ryokans</button>
      <button type="button" class="inline-flex min-h-10 items-center rounded-full bg-tgb15-chip px-3.5 text-[13.5px] font-medium text-tgb15-mut ring-1 ring-tgb15-line backdrop-blur-sm transition-[color,box-shadow,translate] duration-200 ring-inset hover:-translate-y-px hover:text-tgb15-ink hover:ring-tgb15-b/50 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tgb15-b motion-reduce:transition-none motion-reduce:hover:translate-y-0">Amalfi coast</button>
      <button type="button" class="inline-flex min-h-10 items-center rounded-full bg-tgb15-chip px-3.5 text-[13.5px] font-medium text-tgb15-mut ring-1 ring-tgb15-line backdrop-blur-sm transition-[color,box-shadow,translate] duration-200 ring-inset hover:-translate-y-px hover:text-tgb15-ink hover:ring-tgb15-b/50 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tgb15-b motion-reduce:transition-none motion-reduce:hover:translate-y-0">Patagonia treks</button>
    </div>
    <ul class="mt-10 flex flex-wrap justify-center gap-x-6 gap-y-2 text-[13px] text-tgb15-mut">
      <li class="inline-flex items-center gap-1.5"><svg viewBox="0 0 20 20" width="15" height="15" aria-hidden="true" focusable="false" class="text-tgb15-b"><path d="m4.5 10.5 3.5 3.5 7.5-8" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>Free cancellation</li>
      <li class="inline-flex items-center gap-1.5"><svg viewBox="0 0 20 20" width="15" height="15" aria-hidden="true" focusable="false" class="text-tgb15-b"><path d="m4.5 10.5 3.5 3.5 7.5-8" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>Price-match promise</li>
      <li class="inline-flex items-center gap-1.5 tabular-nums"><svg viewBox="0 0 20 20" width="15" height="15" aria-hidden="true" focusable="false" class="text-tgb15-b"><path d="m4.5 10.5 3.5 3.5 7.5-8" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>4.8 from 31k reviews</li>
    </ul>
  </div>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tgb15-bg-a: #fff3e8;
  --color-tgb15-bg-a: oklch(0.971 0.020 65.1);
  --color-tgb15-bg-b: #ffe9f2;
  --color-tgb15-bg-b: oklch(0.954 0.027 350.9);
  --color-tgb15-bg-c: #f2edff;
  --color-tgb15-bg-c: oklch(0.955 0.025 298.6);
  --color-tgb15-orb: #fdba7466;
  --color-tgb15-orb: oklch(0.837 0.117 66.3 / 0.40);
  --color-tgb15-orb2: #c4b5fd59;
  --color-tgb15-orb2: oklch(0.811 0.101 293.6 / 0.35);
  --color-tgb15-card: #ffffff;
  --color-tgb15-card: oklch(1.000 0.000 0.0);
  --color-tgb15-chip: #ffffffb8;
  --color-tgb15-chip: oklch(1.000 0.000 0.0 / 0.72);
  --color-tgb15-ink: #2e1a12;
  --color-tgb15-ink: oklch(0.242 0.035 42.5);
  --color-tgb15-mut: #6f5446;
  --color-tgb15-mut: oklch(0.470 0.042 48.7);
  --color-tgb15-ph: #a08778;
  --color-tgb15-ph: oklch(0.642 0.038 52.8);
  --color-tgb15-line: #efdbcd;
  --color-tgb15-line: oklch(0.904 0.029 57.3);
  --color-tgb15-a: #c2410c;
  --color-tgb15-a: oklch(0.553 0.174 38.4);
  --color-tgb15-b: #db2777;
  --color-tgb15-b: oklch(0.592 0.218 0.6);
  --color-tgb15-c: #7c3aed;
  --color-tgb15-c: oklch(0.541 0.247 293.0);
  --color-tgb15-hl-a: #ea580c;
  --color-tgb15-hl-a: oklch(0.646 0.194 41.1);
  --color-tgb15-hl-b: #db2777;
  --color-tgb15-hl-b: oklch(0.592 0.218 0.6);
  --color-tgb15-hl-c: #7c3aed;
  --color-tgb15-hl-c: oklch(0.541 0.247 293.0);
  --font-tgb15-display: 'Bricolage Grotesque', system-ui, sans-serif;
  --font-tgb15-sans: 'DM Sans', system-ui, sans-serif;
  --shadow-tgb15-bar: 0 1px 2px oklch(0.3 0.05 40 / 0.06), 0 22px 50px -24px oklch(0.6 0.2 350 / 0.45);
  --shadow-tgb15-bar-focus: 0 1px 2px oklch(0.3 0.05 40 / 0.06), 0 28px 64px -22px oklch(0.55 0.22 300 / 0.55);
  --shadow-tgb15-btn: 0 8px 20px -8px oklch(0.6 0.22 355 / 0.65), inset 0 1px 0 oklch(1 0 0 / 0.25);
  --shadow-tgb15-btn-hover: 0 12px 26px -8px oklch(0.55 0.22 300 / 0.7), inset 0 1px 0 oklch(1 0 0 / 0.25);
}
/* Root rule: the full-bleed contract, stated in CSS as well as in the markup's utilities, so the
   stage is sized before the browser build compiles. */

.tgb-15 {
  width: 100%;
  min-height: 100svh;
}
/* Dark palette: dusk instead of golden hour. The button stops stay (white text needs them dark);
   the headline gradient and the surfaces are re-pointed. */

@media (prefers-color-scheme: dark) {
  .tgb-15:not([data-theme="light"]) {
    --color-tgb15-bg-a: #170d10;
    --color-tgb15-bg-a: oklch(0.174 0.018 359.5);
    --color-tgb15-bg-b: #1b0e1d;
    --color-tgb15-bg-b: oklch(0.189 0.035 322.0);
    --color-tgb15-bg-c: #110e24;
    --color-tgb15-bg-c: oklch(0.181 0.044 287.4);
    --color-tgb15-orb: #c2410c40;
    --color-tgb15-orb: oklch(0.553 0.174 38.4 / 0.25);
    --color-tgb15-orb2: #7c3aed40;
    --color-tgb15-orb2: oklch(0.541 0.247 293.0 / 0.25);
    --color-tgb15-card: #1f1624;
    --color-tgb15-card: oklch(0.218 0.030 313.2);
    --color-tgb15-chip: #ffffff0f;
    --color-tgb15-chip: oklch(1.000 0.000 0.0 / 0.06);
    --color-tgb15-ink: #fdf1ea;
    --color-tgb15-ink: oklch(0.966 0.016 52.6);
    --color-tgb15-mut: #cbb2bd;
    --color-tgb15-mut: oklch(0.788 0.032 349.5);
    --color-tgb15-ph: #94808b;
    --color-tgb15-ph: oklch(0.622 0.029 343.7);
    --color-tgb15-line: #3b2b3e;
    --color-tgb15-line: oklch(0.315 0.040 321.0);
    --color-tgb15-hl-a: #fb923c;
    --color-tgb15-hl-a: oklch(0.758 0.159 55.9);
    --color-tgb15-hl-b: #f472b6;
    --color-tgb15-hl-b: oklch(0.725 0.175 349.8);
    --color-tgb15-hl-c: #a78bfa;
    --color-tgb15-hl-c: oklch(0.709 0.159 293.5);
  }
}

.tgb-15[data-theme="dark"] {
  --color-tgb15-bg-a: #170d10;
  --color-tgb15-bg-a: oklch(0.174 0.018 359.5);
  --color-tgb15-bg-b: #1b0e1d;
  --color-tgb15-bg-b: oklch(0.189 0.035 322.0);
  --color-tgb15-bg-c: #110e24;
  --color-tgb15-bg-c: oklch(0.181 0.044 287.4);
  --color-tgb15-orb: #c2410c40;
  --color-tgb15-orb: oklch(0.553 0.174 38.4 / 0.25);
  --color-tgb15-orb2: #7c3aed40;
  --color-tgb15-orb2: oklch(0.541 0.247 293.0 / 0.25);
  --color-tgb15-card: #1f1624;
  --color-tgb15-card: oklch(0.218 0.030 313.2);
  --color-tgb15-chip: #ffffff0f;
  --color-tgb15-chip: oklch(1.000 0.000 0.0 / 0.06);
  --color-tgb15-ink: #fdf1ea;
  --color-tgb15-ink: oklch(0.966 0.016 52.6);
  --color-tgb15-mut: #cbb2bd;
  --color-tgb15-mut: oklch(0.788 0.032 349.5);
  --color-tgb15-ph: #94808b;
  --color-tgb15-ph: oklch(0.622 0.029 343.7);
  --color-tgb15-line: #3b2b3e;
  --color-tgb15-line: oklch(0.315 0.040 321.0);
  --color-tgb15-hl-a: #fb923c;
  --color-tgb15-hl-a: oklch(0.758 0.159 55.9);
  --color-tgb15-hl-b: #f472b6;
  --color-tgb15-hl-b: oklch(0.725 0.175 349.8);
  --color-tgb15-hl-c: #a78bfa;
  --color-tgb15-hl-c: oklch(0.709 0.159 293.5);
}
```
