---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-gradient-buttons/glassmorphism-button-in-tailwind-css-with-backdrop-blur/"
title: "Glassmorphism Button in Tailwind CSS with Backdrop Blur"
section: "components"
category: "tailwind-css-gradient-buttons"
category_name: "Tailwind CSS Gradient Buttons"
description: "A frosted membership card and button floating over four drifting gradient blobs, with backdrop-blur, backdrop-saturate and backdrop-brightness doing live…"
has_js: "false"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Glassmorphism Button in Tailwind CSS with Backdrop Blur
Source: https://codefronts.com/components/tailwind-css-gradient-buttons/glassmorphism-button-in-tailwind-css-with-backdrop-blur/

A frosted membership card and button floating over four drifting gradient blobs, with backdrop-blur, backdrop-saturate and backdrop-brightness doing live work on everything behind the glass. The button is a second, denser pane tinted with a violet&rarr;pink wash; light mode is pastel daylight glass with ink text, dark mode is the original's neon night.
## HTML
```html
<section class="tgb-12 relative isolate w-full min-h-svh grid place-items-center overflow-hidden bg-tgb12-bg px-4 py-16 font-tgb12-sans text-tgb12-ink antialiased" aria-label="Glassmorphism button in Tailwind CSS with backdrop blur demo">
  <div class="relative w-full max-w-[24rem]">
    <div aria-hidden="true" class="pointer-events-none absolute -top-24 -left-28 -z-10 size-[18rem] rounded-full bg-tgb12-blob1 opacity-80 blur-[64px] animate-tgb12-drift1 motion-reduce:animate-none"></div>
    <div aria-hidden="true" class="pointer-events-none absolute top-10 -right-36 -z-10 size-[16rem] rounded-full bg-tgb12-blob2 opacity-75 blur-[64px] animate-tgb12-drift2 motion-reduce:animate-none"></div>
    <div aria-hidden="true" class="pointer-events-none absolute -bottom-28 -left-6 -z-10 size-[15rem] rounded-full bg-tgb12-blob3 opacity-75 blur-[64px] animate-tgb12-drift3 motion-reduce:animate-none"></div>
    <div aria-hidden="true" class="pointer-events-none absolute -right-20 -bottom-16 -z-10 size-[13rem] rounded-full bg-tgb12-blob4 opacity-75 blur-[64px] animate-tgb12-drift1 [animation-duration:19s] [animation-direction:alternate-reverse] motion-reduce:animate-none"></div>
  <article aria-labelledby="tgb-12-title" class="w-full max-w-[24rem] rounded-[28px] bg-tgb12-pane-solid p-7 shadow-tgb12-card ring-1 ring-tgb12-edge inset-shadow-[0_1px_0_var(--color-tgb12-edge-hi)] backdrop-blur-[18px] backdrop-saturate-140 supports-[backdrop-filter:blur(1px)]:bg-tgb12-pane sm:p-8">
    <div class="flex items-start justify-between gap-4">
      <div>
        <p class="text-[11.5px] font-semibold tracking-[0.18em] text-tgb12-mut uppercase">Season membership</p>
        <h2 id="tgb-12-title" class="mt-1.5 font-tgb12-serif text-[34px] leading-none tracking-[-0.01em]">Aurora <em>Pass</em></h2>
      </div>
      <p class="shrink-0 rounded-full bg-tgb12-g2 px-3 py-1.5 text-[13px] text-tgb12-mut tabular-nums ring-1 ring-tgb12-edge"><b class="text-[17px] font-bold text-tgb12-ink">$12</b>/mo</p>
    </div>
    <p class="mt-4 text-[14.5px] leading-relaxed text-tgb12-mut text-pretty">One membership, every venue. Walk into 40+ rooftop sessions this season without queuing for a ticket.</p>
    <ul class="mt-5 grid gap-2.5 text-[14px]">
      <li class="flex items-center gap-2.5"><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" focusable="false" class="shrink-0 text-tgb12-check"><circle cx="10" cy="10" r="8" fill="currentColor" opacity=".15"/><path d="m6.5 10.2 2.3 2.3 4.7-4.9" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>Priority entry at every rooftop</li>
      <li class="flex items-center gap-2.5"><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" focusable="false" class="shrink-0 text-tgb12-check"><circle cx="10" cy="10" r="8" fill="currentColor" opacity=".15"/><path d="m6.5 10.2 2.3 2.3 4.7-4.9" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>Bring a friend free, twice a month</li>
      <li class="flex items-center gap-2.5"><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" focusable="false" class="shrink-0 text-tgb12-check"><circle cx="10" cy="10" r="8" fill="currentColor" opacity=".15"/><path d="m6.5 10.2 2.3 2.3 4.7-4.9" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>Pause or cancel any time</li>
    </ul>
    <button type="button" class="group relative isolate mt-7 inline-flex min-h-14 w-full items-center justify-center gap-2 overflow-hidden rounded-2xl bg-linear-120 from-tgb12-g1 via-tgb12-g2 to-tgb12-g3 px-7 text-[16px] font-bold text-tgb12-ink shadow-tgb12-btn ring-1 ring-tgb12-edge inset-shadow-[0_1px_0_var(--color-tgb12-edge-hi)] backdrop-blur-md backdrop-saturate-160 backdrop-brightness-110 transition-[translate,box-shadow,scale] duration-300 ease-out hover:-translate-y-0.5 hover:shadow-tgb12-btn-hover hover:ring-tgb12-edge-hi focus-visible:outline-3 focus-visible:outline-offset-3 focus-visible:outline-tgb12-ring active:translate-y-0 active:scale-[.985] motion-reduce:transition-none motion-reduce:hover:translate-y-0">
      <span aria-hidden="true" class="absolute inset-0 -z-10 bg-linear-120 from-tgb12-tint1/20 via-transparent to-tgb12-tint2/20 opacity-70 transition-opacity duration-300 group-hover:opacity-100 motion-reduce:transition-none"></span>
      <span aria-hidden="true" class="absolute inset-0 -z-10 bg-white/0 transition-colors duration-300 group-hover:bg-white/10 motion-reduce:transition-none"></span>
      Get my pass
      <svg viewBox="0 0 20 20" width="17" height="17" aria-hidden="true" focusable="false" class="transition-transform duration-300 group-hover:translate-x-0.5 motion-reduce:transition-none"><path d="M4.5 10h11m-4.5-4.5L15.5 10 11 14.5" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>
    </button>
    <p class="mt-4 text-center text-[12.5px] text-tgb12-mut tabular-nums">Billed monthly &middot; first session within 7 days</p>
  </article>
  </div>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tgb12-bg: #eceefb;
  --color-tgb12-bg: oklch(0.951 0.018 279.1);
  --color-tgb12-blob1: #a78bfa;
  --color-tgb12-blob1: oklch(0.709 0.159 293.5);
  --color-tgb12-blob2: #f472b6;
  --color-tgb12-blob2: oklch(0.725 0.175 349.8);
  --color-tgb12-blob3: #fbbf24;
  --color-tgb12-blob3: oklch(0.837 0.164 84.4);
  --color-tgb12-blob4: #22d3ee;
  --color-tgb12-blob4: oklch(0.797 0.134 211.5);
  --color-tgb12-pane: #ffffff8c;
  --color-tgb12-pane: oklch(1 0 0 / 0.55);
  --color-tgb12-pane-solid: #ffffffeb;
  --color-tgb12-pane-solid: oklch(1 0 0 / 0.92);
  --color-tgb12-edge: #ffffffb3;
  --color-tgb12-edge: oklch(1 0 0 / 0.7);
  --color-tgb12-edge-hi: #ffffffe6;
  --color-tgb12-edge-hi: oklch(1 0 0 / 0.9);
  --color-tgb12-g1: #ffffffbf;
  --color-tgb12-g1: oklch(1 0 0 / 0.75);
  --color-tgb12-g2: #ffffff59;
  --color-tgb12-g2: oklch(1 0 0 / 0.35);
  --color-tgb12-g3: #ffffffa6;
  --color-tgb12-g3: oklch(1 0 0 / 0.65);
  --color-tgb12-tint1: #7c3aed;
  --color-tgb12-tint1: oklch(0.541 0.247 293);
  --color-tgb12-tint2: #db2777;
  --color-tgb12-tint2: oklch(0.592 0.218 0.6);
  --color-tgb12-ink: #1f1640;
  --color-tgb12-ink: oklch(0.238 0.077 289.1);
  --color-tgb12-mut: #463d68;
  --color-tgb12-mut: oklch(0.389 0.072 292.3);
  --color-tgb12-check: #6d28d9;
  --color-tgb12-check: oklch(0.491 0.241 292.6);
  --color-tgb12-ring: #5b21b6;
  --color-tgb12-ring: oklch(0.432 0.211 292.8);
  --font-tgb12-sans: 'Outfit', ui-sans-serif, system-ui, sans-serif;
  --font-tgb12-serif: 'DM Serif Display', Georgia, serif;
  --shadow-tgb12-card: 0 30px 70px -30px oklch(0.3 0.12 295 / 0.45);
  --shadow-tgb12-btn: 0 12px 30px -14px oklch(0.25 0.1 295 / 0.45);
  --shadow-tgb12-btn-hover: 0 18px 40px -16px oklch(0.25 0.1 295 / 0.55);
  --animate-tgb12-drift1: tgb12-drift1 14s ease-in-out infinite alternate;
  --animate-tgb12-drift2: tgb12-drift2 17s ease-in-out infinite alternate;
  --animate-tgb12-drift3: tgb12-drift3 15s ease-in-out infinite alternate;

  @keyframes tgb12-drift1 {
    from {
      translate: 0 0;
      scale: 1;
    }

    to {
      translate: 60px 44px;
      scale: 1.15;
    }
  }

  @keyframes tgb12-drift2 {
    from {
      translate: 0 0;
      scale: 1;
    }

    to {
      translate: -70px 30px;
      scale: 1.1;
    }
  }

  @keyframes tgb12-drift3 {
    from {
      translate: 0 0;
      scale: 1;
    }

    to {
      translate: 46px -52px;
      scale: 1.2;
    }
  }
}
/* Root rule: the full-bleed contract. */

.tgb-12 {
  width: 100%;
  min-height: 100svh;
}
/* Dark palette: the original's neon night; panes thin out and the ink turns white. */

@media (prefers-color-scheme: dark) {
  .tgb-12:not([data-theme="light"]) {
    --color-tgb12-bg: #1d1540;
    --color-tgb12-bg: oklch(0.234 0.078 287.3);
    --color-tgb12-bg: oklch(0.234 0.078 287.3);
    --color-tgb12-blob1: #8b5cf6;
    --color-tgb12-blob1: oklch(0.606 0.219 292.7);
    --color-tgb12-blob1: oklch(0.606 0.219 292.7);
    --color-tgb12-blob2: #ec4899;
    --color-tgb12-blob2: oklch(0.656 0.212 354.3);
    --color-tgb12-blob2: oklch(0.656 0.212 354.3);
    --color-tgb12-blob3: #f59e0b;
    --color-tgb12-blob3: oklch(0.769 0.165 70.1);
    --color-tgb12-blob3: oklch(0.769 0.165 70.1);
    --color-tgb12-blob4: #06b6d4;
    --color-tgb12-blob4: oklch(0.715 0.126 215.2);
    --color-tgb12-blob4: oklch(0.715 0.126 215.2);
    --color-tgb12-pane: #ffffff1f;
    --color-tgb12-pane: oklch(1 0 0 / 0.12);
    --color-tgb12-pane: oklch(1 0 0 / 0.12);
    --color-tgb12-pane-solid: #2b2160f2;
    --color-tgb12-pane-solid: oklch(0.3 0.107 285.2 / 0.95);
    --color-tgb12-pane-solid: oklch(0.3 0.107 285.2 / 0.95);
    --color-tgb12-edge: #ffffff47;
    --color-tgb12-edge: oklch(1 0 0 / 0.28);
    --color-tgb12-edge: oklch(1 0 0 / 0.28);
    --color-tgb12-edge-hi: #ffffff59;
    --color-tgb12-edge-hi: oklch(1 0 0 / 0.35);
    --color-tgb12-edge-hi: oklch(1 0 0 / 0.35);
    --color-tgb12-g1: #ffffff47;
    --color-tgb12-g1: oklch(1 0 0 / 0.28);
    --color-tgb12-g1: oklch(1 0 0 / 0.28);
    --color-tgb12-g2: #ffffff14;
    --color-tgb12-g2: oklch(1 0 0 / 0.08);
    --color-tgb12-g2: oklch(1 0 0 / 0.08);
    --color-tgb12-g3: #ffffff33;
    --color-tgb12-g3: oklch(1 0 0 / 0.2);
    --color-tgb12-g3: oklch(1 0 0 / 0.2);
    --color-tgb12-tint1: #a78bfa;
    --color-tgb12-tint1: oklch(0.709 0.159 293.5);
    --color-tgb12-tint1: oklch(0.709 0.159 293.5);
    --color-tgb12-tint2: #f472b6;
    --color-tgb12-tint2: oklch(0.725 0.175 349.8);
    --color-tgb12-tint2: oklch(0.725 0.175 349.8);
    --color-tgb12-ink: #ffffff;
    --color-tgb12-ink: oklch(1 0 0);
    --color-tgb12-ink: oklch(1 0 0);
    --color-tgb12-mut: #ece6ff;
    --color-tgb12-mut: oklch(0.937 0.034 296.7);
    --color-tgb12-mut: oklch(0.937 0.034 296.7);
    --color-tgb12-check: #f0e7ff;
    --color-tgb12-check: oklch(0.942 0.033 302.8);
    --color-tgb12-check: oklch(0.942 0.033 302.8);
    --color-tgb12-ring: #ffffff;
    --color-tgb12-ring: oklch(1 0 0);
    --color-tgb12-ring: oklch(1 0 0);
  }
}

.tgb-12[data-theme="dark"] {
  --color-tgb12-bg: #1d1540;
  --color-tgb12-bg: oklch(0.234 0.078 287.3);
  --color-tgb12-bg: oklch(0.234 0.078 287.3);
  --color-tgb12-blob1: #8b5cf6;
  --color-tgb12-blob1: oklch(0.606 0.219 292.7);
  --color-tgb12-blob1: oklch(0.606 0.219 292.7);
  --color-tgb12-blob2: #ec4899;
  --color-tgb12-blob2: oklch(0.656 0.212 354.3);
  --color-tgb12-blob2: oklch(0.656 0.212 354.3);
  --color-tgb12-blob3: #f59e0b;
  --color-tgb12-blob3: oklch(0.769 0.165 70.1);
  --color-tgb12-blob3: oklch(0.769 0.165 70.1);
  --color-tgb12-blob4: #06b6d4;
  --color-tgb12-blob4: oklch(0.715 0.126 215.2);
  --color-tgb12-blob4: oklch(0.715 0.126 215.2);
  --color-tgb12-pane: #ffffff1f;
  --color-tgb12-pane: oklch(1 0 0 / 0.12);
  --color-tgb12-pane: oklch(1 0 0 / 0.12);
  --color-tgb12-pane-solid: #2b2160f2;
  --color-tgb12-pane-solid: oklch(0.3 0.107 285.2 / 0.95);
  --color-tgb12-pane-solid: oklch(0.3 0.107 285.2 / 0.95);
  --color-tgb12-edge: #ffffff47;
  --color-tgb12-edge: oklch(1 0 0 / 0.28);
  --color-tgb12-edge: oklch(1 0 0 / 0.28);
  --color-tgb12-edge-hi: #ffffff59;
  --color-tgb12-edge-hi: oklch(1 0 0 / 0.35);
  --color-tgb12-edge-hi: oklch(1 0 0 / 0.35);
  --color-tgb12-g1: #ffffff47;
  --color-tgb12-g1: oklch(1 0 0 / 0.28);
  --color-tgb12-g1: oklch(1 0 0 / 0.28);
  --color-tgb12-g2: #ffffff14;
  --color-tgb12-g2: oklch(1 0 0 / 0.08);
  --color-tgb12-g2: oklch(1 0 0 / 0.08);
  --color-tgb12-g3: #ffffff33;
  --color-tgb12-g3: oklch(1 0 0 / 0.2);
  --color-tgb12-g3: oklch(1 0 0 / 0.2);
  --color-tgb12-tint1: #a78bfa;
  --color-tgb12-tint1: oklch(0.709 0.159 293.5);
  --color-tgb12-tint1: oklch(0.709 0.159 293.5);
  --color-tgb12-tint2: #f472b6;
  --color-tgb12-tint2: oklch(0.725 0.175 349.8);
  --color-tgb12-tint2: oklch(0.725 0.175 349.8);
  --color-tgb12-ink: #ffffff;
  --color-tgb12-ink: oklch(1 0 0);
  --color-tgb12-ink: oklch(1 0 0);
  --color-tgb12-mut: #ece6ff;
  --color-tgb12-mut: oklch(0.937 0.034 296.7);
  --color-tgb12-mut: oklch(0.937 0.034 296.7);
  --color-tgb12-check: #f0e7ff;
  --color-tgb12-check: oklch(0.942 0.033 302.8);
  --color-tgb12-check: oklch(0.942 0.033 302.8);
  --color-tgb12-ring: #ffffff;
  --color-tgb12-ring: oklch(1 0 0);
  --color-tgb12-ring: oklch(1 0 0);
}
```
