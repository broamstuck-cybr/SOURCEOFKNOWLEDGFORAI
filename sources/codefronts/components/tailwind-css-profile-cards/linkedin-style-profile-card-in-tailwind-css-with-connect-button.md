---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-profile-cards/linkedin-style-profile-card-in-tailwind-css-with-connect-button/"
title: "LinkedIn Style Profile Card in Tailwind CSS with Connect Button"
section: "components"
category: "tailwind-css-profile-cards"
category_name: "Tailwind CSS Profile Cards"
description: "A calm, professional profile card in the LinkedIn mould: a short cover band, an avatar overlapping its edge, a verified name with pronouns and connection…"
has_js: "false"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: LinkedIn Style Profile Card in Tailwind CSS with Connect Button
Source: https://codefronts.com/components/tailwind-css-profile-cards/linkedin-style-profile-card-in-tailwind-css-with-connect-button/

A calm, professional profile card in the LinkedIn mould: a short cover band, an avatar overlapping its edge, a verified name with pronouns and connection degree, a two-line headline, location and contact link, follower counts, a mutual-connections strip with stacked avatars, and Connect / Message / More pill actions. It stays flat and typographic on purpose &mdash; depth comes from two layered shadows and ring-* borders &mdash; and its dark theme flips the primary button to a light-blue fill with dark text, the way the real thing does.
## HTML
```html
<section class="tpc-10 w-full min-h-svh grid place-items-center bg-tpc10-bg px-4 py-14 font-tpc10-sans text-tpc10-ink antialiased" aria-label="LinkedIn style profile card in Tailwind CSS with connect button demo">
  <article aria-labelledby="tpc-10-name" class="w-full max-w-[25rem] overflow-hidden rounded-2xl bg-tpc10-card shadow-tpc10-card ring-1 ring-tpc10-line transition-shadow duration-300 hover:shadow-tpc10-lift motion-reduce:transition-none">
    <div aria-hidden="true" class="relative h-24 bg-linear-to-r from-tpc10-acc to-tpc10-acc2">
      <svg class="absolute inset-0 size-full text-white/15" preserveAspectRatio="none" viewBox="0 0 400 96"><path d="M0 70 C80 40 140 90 220 60 S340 20 400 44 V96 H0z" fill="currentColor"/><path d="M0 84 C90 64 170 100 250 78 S360 52 400 66 V96 H0z" fill="currentColor"/></svg>
    </div>
    <div class="px-5 pb-5 sm:px-6">
      <div class="flex items-end justify-between gap-3">
        <div aria-hidden="true" class="relative -mt-11 grid size-[5.5rem] shrink-0 place-items-center rounded-full bg-linear-to-br from-tpc10-c2 to-tpc10-acc text-[28px] font-bold tracking-[-0.02em] text-white ring-4 ring-tpc10-card">RM</div>
        <p class="mb-1 inline-flex items-center gap-1.5 rounded-md px-1 text-[13px] font-semibold text-tpc10-ink"><span aria-hidden="true" class="grid size-6 place-items-center rounded-[6px] bg-tpc10-ink text-[11px] font-bold text-tpc10-card">V</span>Vertex</p>
      </div>
      <div class="mt-3">
        <h3 class="flex flex-wrap items-center gap-x-1.5 gap-y-0.5"><span id="tpc-10-name" class="text-[22px] leading-tight font-bold tracking-[-0.015em]">Robin Mercer</span><svg viewBox="0 0 20 20" width="18" height="18" role="img" aria-label="Verified" class="shrink-0 text-tpc10-mut"><path fill="currentColor" d="M10 1.8 16.5 4v5.2c0 4-2.7 7.3-6.5 8.9-3.8-1.6-6.5-4.9-6.5-8.9V4z"/><path d="m7 10 2.1 2.1L13.2 8" fill="none" stroke="var(--color-tpc10-card)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="text-[13.5px] font-normal text-tpc10-mut">(they/them) · 2nd</span></h3>
        <p class="mt-1.5 text-[15px] leading-snug text-pretty">Senior Staff Engineer at Vertex · Distributed systems, Rust and the occasional conference talk</p>
        <p class="mt-2 flex flex-wrap items-center gap-x-2 gap-y-1 text-[13.5px] text-tpc10-mut"><span class="inline-flex items-center gap-1"><svg viewBox="0 0 20 20" width="14" height="14" aria-hidden="true" focusable="false"><path fill="none" stroke="currentColor" stroke-width="1.6" d="M10 17.5s5.5-5 5.5-9.2a5.5 5.5 0 1 0-11 0c0 4.2 5.5 9.2 5.5 9.2z"/><circle cx="10" cy="8.3" r="2" fill="currentColor"/></svg>San Francisco Bay Area</span><span aria-hidden="true">·</span><a href="#" class="rounded font-semibold text-tpc10-acc-ink hover:underline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc10-ring">Contact info</a></p>
      </div>
      <dl class="mt-4 flex gap-5 text-[13.5px]">
        <div class="flex flex-row-reverse items-baseline gap-1"><dt class="text-tpc10-mut">followers</dt><dd class="font-semibold tabular-nums">12,480</dd></div>
        <div class="flex flex-row-reverse items-baseline gap-1"><dt class="text-tpc10-mut">connections</dt><dd class="font-semibold tabular-nums">500+</dd></div>
      </dl>
      <a href="#" class="group mt-4 flex items-center gap-3 rounded-xl bg-tpc10-tint p-2.5 ring-1 ring-tpc10-line transition-colors hover:ring-tpc10-acc/40 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc10-ring">
        <span class="flex shrink-0"><span aria-hidden="true" class="grid size-7 place-items-center rounded-full bg-tpc10-c1 text-[10px] font-bold text-white ring-2 ring-tpc10-card ">PS</span><span aria-hidden="true" class="grid size-7 place-items-center rounded-full bg-tpc10-c2 text-[10px] font-bold text-white ring-2 ring-tpc10-card -ml-1.5">DK</span><span aria-hidden="true" class="grid size-7 place-items-center rounded-full bg-tpc10-c3 text-[10px] font-bold text-white ring-2 ring-tpc10-card -ml-1.5">AO</span></span>
        <span class="text-[13px] leading-snug text-tpc10-mut"><b class="font-semibold text-tpc10-ink">Priya Shah</b>, <b class="font-semibold text-tpc10-ink">Daniel Kim</b> and <span class="tabular-nums">41</span> other mutual connections</span>
      </a>
      <div class="mt-5 flex items-center gap-2">
        <button type="button" class="inline-flex min-h-11 items-center justify-center gap-1.5 rounded-full px-5 text-[14.5px] font-semibold transition-[background-color,box-shadow,scale] duration-200 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc10-ring active:scale-[.98] motion-reduce:transition-none flex-1 bg-tpc10-btn text-tpc10-btn-ink shadow-tpc10-btn hover:bg-tpc10-btn-hover"><svg viewBox="0 0 20 20" width="17" height="17" aria-hidden="true" focusable="false"><circle cx="8" cy="7" r="3" fill="none" stroke="currentColor" stroke-width="1.7"/><path d="M2.5 16.5c.7-2.8 2.9-4.3 5.5-4.3s4.8 1.5 5.5 4.3M15.5 6v5M13 8.5h5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>Connect</button>
        <button type="button" class="inline-flex min-h-11 items-center justify-center gap-1.5 rounded-full px-5 text-[14.5px] font-semibold transition-[background-color,box-shadow,scale] duration-200 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc10-ring active:scale-[.98] motion-reduce:transition-none flex-1 text-tpc10-acc-ink ring-[1.5px] ring-tpc10-acc-ink ring-inset hover:bg-tpc10-tint">Message</button>
        <button type="button" aria-label="More actions for Robin Mercer" class="grid size-11 shrink-0 place-items-center rounded-full text-tpc10-mut ring-[1.5px] ring-tpc10-line ring-inset transition-colors duration-200 hover:bg-tpc10-tint hover:text-tpc10-ink focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc10-ring"><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" focusable="false"><circle cx="4.5" cy="10" r="1.6" fill="currentColor"/><circle cx="10" cy="10" r="1.6" fill="currentColor"/><circle cx="15.5" cy="10" r="1.6" fill="currentColor"/></svg></button>
      </div>
    </div>
  </article>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tpc10-bg: #ecf2f8;
  --color-tpc10-bg: oklch(0.958 0.01 245);
  --color-tpc10-card: #ffffff;
  --color-tpc10-card: oklch(1 0 0);
  --color-tpc10-ink: #151b21;
  --color-tpc10-ink: oklch(0.22 0.015 245);
  --color-tpc10-mut: #525c66;
  --color-tpc10-mut: oklch(0.47 0.02 245);
  --color-tpc10-line: #d9e1e7;
  --color-tpc10-line: oklch(0.905 0.012 245);
  --color-tpc10-acc: #0a6dbe;
  --color-tpc10-acc: oklch(0.53 0.15 251);
  --color-tpc10-acc2: #259ed6;
  --color-tpc10-acc2: oklch(0.66 0.13 235);
  --color-tpc10-acc-ink: #005eae;
  --color-tpc10-acc-ink: oklch(0.48 0.15 252);
  --color-tpc10-btn: #0064b5;
  --color-tpc10-btn: oklch(0.5 0.15 252);
  --color-tpc10-btn-hover: #004d96;
  --color-tpc10-btn-hover: oklch(0.42 0.14 252);
  --color-tpc10-btn-ink: #ffffff;
  --color-tpc10-btn-ink: oklch(1 0 0);
  --color-tpc10-tint: #e5f4ff;
  --color-tpc10-tint: oklch(0.96 0.025 245);
  --color-tpc10-c1: #ed9c55;
  --color-tpc10-c1: oklch(0.76 0.13 60);
  --color-tpc10-c2: #1b9388;
  --color-tpc10-c2: oklch(0.6 0.1 185);
  --color-tpc10-c3: #db6143;
  --color-tpc10-c3: oklch(0.64 0.16 35);
  --color-tpc10-ring: #0064b5;
  --color-tpc10-ring: oklch(0.5 0.15 252);
  --font-tpc10-sans: 'Hanken Grotesk', system-ui, sans-serif;
  --shadow-tpc10-card: 0 1px 2px oklch(0.25 0.03 250 / 0.06), 0 12px 32px -14px oklch(0.3 0.08 250 / 0.22);
  --shadow-tpc10-lift: 0 2px 4px oklch(0.25 0.03 250 / 0.06), 0 24px 52px -18px oklch(0.3 0.1 250 / 0.32);
  --shadow-tpc10-btn: 0 6px 14px -6px oklch(0.5 0.15 252 / 0.55);
}
/* Root rule: the full-bleed contract, stated in CSS as well as in the markup's utilities. */

.tpc-10 {
  width: 100%;
  min-height: 100svh;
}
/* Dark palette: the same tokens re-pointed, so every utility (and every /opacity modifier) follows. */

@media (prefers-color-scheme: dark) {
  .tpc-10:not([data-theme="light"]) {
    --color-tpc10-bg: #090f15;
    --color-tpc10-bg: oklch(0.165 0.016 250);
    --color-tpc10-card: #131a22;
    --color-tpc10-card: oklch(0.215 0.018 250);
    --color-tpc10-ink: #eff2f6;
    --color-tpc10-ink: oklch(0.96 0.006 245);
    --color-tpc10-mut: #a8b3bc;
    --color-tpc10-mut: oklch(0.76 0.018 245);
    --color-tpc10-line: #2b343d;
    --color-tpc10-line: oklch(0.32 0.02 250);
    --color-tpc10-acc: #328bd6;
    --color-tpc10-acc: oklch(0.62 0.14 248);
    --color-tpc10-acc2: #006c9d;
    --color-tpc10-acc2: oklch(0.5 0.12 235);
    --color-tpc10-acc-ink: #86c5fa;
    --color-tpc10-acc-ink: oklch(0.8 0.1 245);
    --color-tpc10-btn: #78bff9;
    --color-tpc10-btn: oklch(0.78 0.11 245);
    --color-tpc10-btn-hover: #99d1ff;
    --color-tpc10-btn-hover: oklch(0.84 0.09 245);
    --color-tpc10-btn-ink: #07121e;
    --color-tpc10-btn-ink: oklch(0.18 0.03 250);
    --color-tpc10-tint: #172839;
    --color-tpc10-tint: oklch(0.27 0.04 250);
    --color-tpc10-c1: #ed9c55;
    --color-tpc10-c1: oklch(0.76 0.13 60);
    --color-tpc10-c2: #26998e;
    --color-tpc10-c2: oklch(0.62 0.1 185);
    --color-tpc10-c3: #de6b4f;
    --color-tpc10-c3: oklch(0.66 0.15 35);
    --color-tpc10-ring: #7fc5ff;
    --color-tpc10-ring: oklch(0.8 0.11 245);
  }
}

.tpc-10[data-theme="dark"] {
  --color-tpc10-bg: #090f15;
  --color-tpc10-bg: oklch(0.165 0.016 250);
  --color-tpc10-card: #131a22;
  --color-tpc10-card: oklch(0.215 0.018 250);
  --color-tpc10-ink: #eff2f6;
  --color-tpc10-ink: oklch(0.96 0.006 245);
  --color-tpc10-mut: #a8b3bc;
  --color-tpc10-mut: oklch(0.76 0.018 245);
  --color-tpc10-line: #2b343d;
  --color-tpc10-line: oklch(0.32 0.02 250);
  --color-tpc10-acc: #328bd6;
  --color-tpc10-acc: oklch(0.62 0.14 248);
  --color-tpc10-acc2: #006c9d;
  --color-tpc10-acc2: oklch(0.5 0.12 235);
  --color-tpc10-acc-ink: #86c5fa;
  --color-tpc10-acc-ink: oklch(0.8 0.1 245);
  --color-tpc10-btn: #78bff9;
  --color-tpc10-btn: oklch(0.78 0.11 245);
  --color-tpc10-btn-hover: #99d1ff;
  --color-tpc10-btn-hover: oklch(0.84 0.09 245);
  --color-tpc10-btn-ink: #07121e;
  --color-tpc10-btn-ink: oklch(0.18 0.03 250);
  --color-tpc10-tint: #172839;
  --color-tpc10-tint: oklch(0.27 0.04 250);
  --color-tpc10-c1: #ed9c55;
  --color-tpc10-c1: oklch(0.76 0.13 60);
  --color-tpc10-c2: #26998e;
  --color-tpc10-c2: oklch(0.62 0.1 185);
  --color-tpc10-c3: #de6b4f;
  --color-tpc10-c3: oklch(0.66 0.15 35);
  --color-tpc10-ring: #7fc5ff;
  --color-tpc10-ring: oklch(0.8 0.11 245);
}
```
