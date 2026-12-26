---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-gradient-button-with-glow-shadow-on-hover/"
title: "Tailwind CSS Gradient Button with Glow Shadow on Hover"
section: "components"
category: "tailwind-css-gradient-buttons"
category_name: "Tailwind CSS Gradient Buttons"
description: "A pricing-page upgrade button whose rose&rarr;fuchsia&rarr;violet gradient is echoed by a blurred copy of itself underneath, so the glow is hue-matched to…"
has_js: "false"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS Gradient Button with Glow Shadow on Hover
Source: https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-gradient-button-with-glow-shadow-on-hover/

A pricing-page upgrade button whose rose&rarr;fuchsia&rarr;violet gradient is echoed by a blurred copy of itself underneath, so the glow is hue-matched to the button instead of a flat grey drop shadow. The glow is a sibling <span> lit by peer-hover:, which keeps it behind the button even while the button lifts &mdash; the stacking-context trap the CSS original fell into.
## HTML
```html
<section class="tgb-01 w-full min-h-svh grid place-items-center bg-tgb01-bg bg-[radial-gradient(60%_50%_at_50%_0%,var(--color-tgb01-glow),transparent_70%)] px-5 py-14 font-tgb01-sans text-tgb01-ink antialiased" aria-label="Tailwind CSS gradient button with glow shadow demo">
  <div class="grid w-full max-w-[50rem] gap-9">
    <header class="mx-auto max-w-[34rem] text-center">
      <p class="text-[12px] font-semibold tracking-[0.16em] text-tgb01-acc-ink uppercase">Pricing</p>
      <h2 class="mt-2 font-tgb01-display text-[clamp(28px,4.6vw,40px)] leading-[1.05] font-bold tracking-[-0.025em] text-balance">One workspace for every draft, review and handoff</h2>
      <p class="mt-3 text-[15px] leading-relaxed text-tgb01-mut text-pretty">Start free, upgrade when your team does. Prices in USD, billed yearly.</p>
    </header>
    <div class="grid items-stretch gap-5 md:grid-cols-2">
      <article class="flex flex-col rounded-3xl bg-tgb01-card p-7 shadow-tgb01-card ring-1 ring-tgb01-line sm:p-8">
        <h3 class="font-tgb01-display text-[20px] font-semibold tracking-[-0.015em]">Starter</h3>
        <p class="mt-1 text-[14px] text-tgb01-mut">For solo makers shipping side projects.</p>
        <p class="mt-6 flex items-baseline gap-1.5"><span class="font-tgb01-display text-[44px] leading-none font-bold tracking-[-0.03em] tabular-nums">$0</span><span class="text-[14px] text-tgb01-mut">/ month</span></p>
        <p class="mt-2 text-[13px] text-tgb01-mut">Free forever, no card required</p>
        <ul class="mt-6 grid gap-3 text-[14px]">
          <li class="flex gap-2.5"><svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false" class="mt-0.5 shrink-0 text-tgb01-mut"><path d="m5 10.5 3 3 7-7" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg><span>3 active projects</span></li>
          <li class="flex gap-2.5"><svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false" class="mt-0.5 shrink-0 text-tgb01-mut"><path d="m5 10.5 3 3 7-7" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg><span>2 GB of file storage</span></li>
          <li class="flex gap-2.5"><svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false" class="mt-0.5 shrink-0 text-tgb01-mut"><path d="m5 10.5 3 3 7-7" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg><span>Community support</span></li>
        </ul>
        <div class="mt-auto pt-8">
          <button type="button" class="inline-flex min-h-12 w-full items-center justify-center rounded-2xl bg-tgb01-sub px-6 text-[15px] font-semibold text-tgb01-ink ring-1 ring-tgb01-line transition-colors duration-200 hover:bg-tgb01-line focus-visible:outline-2 focus-visible:outline-offset-3 focus-visible:outline-tgb01-ring motion-reduce:transition-none">Start with Starter</button>
        </div>
      </article>
      <article class="relative flex flex-col rounded-3xl bg-tgb01-card p-7 shadow-tgb01-pro max-md:order-first ring-1 ring-tgb01-b/30 sm:p-8">
        <span aria-hidden="true" class="absolute inset-x-10 -top-px h-px bg-linear-to-r from-transparent via-tgb01-b to-transparent"></span>
        <div class="flex items-center justify-between gap-3">
          <h3 class="font-tgb01-display text-[20px] font-semibold tracking-[-0.015em]">Pro Workspace</h3>
          <span class="rounded-full bg-tgb01-b/10 px-2.5 py-1 text-[11px] font-bold tracking-[0.12em] text-tgb01-acc-ink uppercase ring-1 ring-tgb01-b/20 ring-inset">Most popular</span>
        </div>
        <p class="mt-1 text-[14px] text-tgb01-mut">For teams of up to 25 who ship weekly.</p>
        <p class="mt-6 flex items-baseline gap-1.5"><span class="font-tgb01-display text-[44px] leading-none font-bold tracking-[-0.03em] tabular-nums">$24</span><span class="text-[14px] text-tgb01-mut">/ seat / month</span></p>
        <p class="mt-2 text-[13px] text-tgb01-mut tabular-nums">$288 billed yearly &middot; <b class="font-semibold text-tgb01-acc-ink">save 20%</b></p>
        <ul class="mt-6 grid gap-3 text-[14px]">
          <li class="flex gap-2.5"><svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false" class="mt-0.5 shrink-0 text-tgb01-b"><path d="m5 10.5 3 3 7-7" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg><span>Unlimited projects and version history</span></li>
          <li class="flex gap-2.5"><svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false" class="mt-0.5 shrink-0 text-tgb01-b"><path d="m5 10.5 3 3 7-7" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg><span>100 GB storage with branch previews</span></li>
          <li class="flex gap-2.5"><svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false" class="mt-0.5 shrink-0 text-tgb01-b"><path d="m5 10.5 3 3 7-7" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg><span>SSO, audit log and priority support</span></li>
        </ul>
        <div class="mt-auto pt-8">
          <div class="relative isolate">
            <button type="button" class="peer group/btn inline-flex min-h-12 w-full items-center justify-center gap-2 rounded-2xl bg-linear-120 from-tgb01-a via-tgb01-b via-55% to-tgb01-c px-6 text-[15.5px] font-semibold tracking-[-0.005em] text-white shadow-tgb01-btn transition-[translate,scale,box-shadow] duration-450 ease-[cubic-bezier(.34,1.56,.64,1)] hover:-translate-y-0.5 hover:shadow-tgb01-btn-hover active:translate-y-0 active:scale-[.985] focus-visible:outline-2 focus-visible:outline-offset-3 focus-visible:outline-tgb01-ring motion-reduce:transition-none motion-reduce:hover:translate-y-0">Upgrade to Pro<svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false" class="transition-transform duration-300 group-hover/btn:translate-x-0.5 motion-reduce:transition-none"><path d="M4 10h11m-4.5-4.5L15 10l-4.5 4.5" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
            <span aria-hidden="true" class="pointer-events-none absolute inset-x-1 top-2 -bottom-2.5 -z-10 rounded-2xl bg-linear-120 from-tgb01-a via-tgb01-b to-tgb01-c opacity-55 blur-[22px] transition-[opacity,scale] duration-450 ease-out peer-hover:scale-x-105 peer-hover:opacity-90 peer-focus-visible:opacity-90 motion-reduce:transition-none"></span>
          </div>
          <p class="mt-4 text-center text-[12.5px] text-tgb01-mut">14-day free trial &middot; cancel anytime</p>
        </div>
      </article>
    </div>
  </div>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tgb01-bg: #fbf5f3;
  --color-tgb01-bg: oklch(0.974 0.007 39.5);
  --color-tgb01-glow: #ffd3e2b3;
  --color-tgb01-glow: oklch(0.909 0.053 355.7 / 0.7);
  --color-tgb01-card: #ffffff;
  --color-tgb01-card: oklch(1 0 0);
  --color-tgb01-sub: #f7f1f5;
  --color-tgb01-sub: oklch(0.964 0.008 337.4);
  --color-tgb01-ink: #22182c;
  --color-tgb01-ink: oklch(0.231 0.04 306.5);
  --color-tgb01-mut: #5f5270;
  --color-tgb01-mut: oklch(0.463 0.05 304.3);
  --color-tgb01-line: #ebe0ea;
  --color-tgb01-line: oklch(0.918 0.018 328.5);
  --color-tgb01-a: #e11d48;
  --color-tgb01-a: oklch(0.586 0.222 17.6);
  --color-tgb01-b: #c026d3;
  --color-tgb01-b: oklch(0.591 0.257 322.9);
  --color-tgb01-c: #7c3aed;
  --color-tgb01-c: oklch(0.541 0.247 293);
  --color-tgb01-acc-ink: #9d1a8c;
  --color-tgb01-acc-ink: oklch(0.488 0.2 334.5);
  --color-tgb01-ring: #a21caf;
  --color-tgb01-ring: oklch(0.518 0.226 323.9);
  --font-tgb01-sans: 'Figtree', system-ui, sans-serif;
  --font-tgb01-display: 'Bricolage Grotesque', 'Figtree', system-ui, sans-serif;
  --shadow-tgb01-card: 0 1px 2px oklch(0.3 0.08 330 / 0.06), 0 24px 48px -28px oklch(0.35 0.12 320 / 0.28);
  --shadow-tgb01-pro: 0 1px 2px oklch(0.3 0.08 330 / 0.08), 0 34px 70px -32px oklch(0.5 0.22 320 / 0.45);
  --shadow-tgb01-btn: 0 10px 28px -8px oklch(0.55 0.25 320 / 0.5), 0 4px 10px -4px oklch(0.6 0.22 15 / 0.4), inset 0 1px 0 oklch(1 0 0 / 0.25);
  --shadow-tgb01-btn-hover: 0 18px 40px -10px oklch(0.55 0.25 320 / 0.6), 0 8px 16px -6px oklch(0.6 0.22 15 / 0.5), inset 0 1px 0 oklch(1 0 0 / 0.3);
}
/* Root rule: the full-bleed contract, stated in CSS as well as in the markup's utilities, so the
   stage is sized before the browser build compiles. */

.tgb-01 {
  width: 100%;
  min-height: 100svh;
}
/* Dark palette: the same tokens re-pointed, so every utility (and every /opacity modifier) follows. */

@media (prefers-color-scheme: dark) {
  .tgb-01:not([data-theme="light"]) {
    --color-tgb01-bg: #110b17;
    --color-tgb01-bg: oklch(0.164 0.026 306.6);
    --color-tgb01-glow: #5b1d5a66;
    --color-tgb01-glow: oklch(0.353 0.121 328.4 / 0.4);
    --color-tgb01-card: #1a1322;
    --color-tgb01-card: oklch(0.203 0.031 305.2);
    --color-tgb01-sub: #241b2e;
    --color-tgb01-sub: oklch(0.242 0.037 305.5);
    --color-tgb01-ink: #f7eff9;
    --color-tgb01-ink: oklch(0.961 0.016 319.4);
    --color-tgb01-mut: #b8a8c6;
    --color-tgb01-mut: oklch(0.755 0.046 309.2);
    --color-tgb01-line: #352a44;
    --color-tgb01-line: oklch(0.309 0.048 303.1);
    --color-tgb01-a: #e11d48;
    --color-tgb01-a: oklch(0.586 0.222 17.6);
    --color-tgb01-b: #c026d3;
    --color-tgb01-b: oklch(0.591 0.257 322.9);
    --color-tgb01-c: #7c3aed;
    --color-tgb01-c: oklch(0.541 0.247 293);
    --color-tgb01-acc-ink: #f0a6f6;
    --color-tgb01-acc-ink: oklch(0.822 0.135 324.1);
    --color-tgb01-ring: #e879f9;
    --color-tgb01-ring: oklch(0.748 0.207 322.2);
  }
}

.tgb-01[data-theme="dark"] {
  --color-tgb01-bg: #110b17;
  --color-tgb01-bg: oklch(0.164 0.026 306.6);
  --color-tgb01-glow: #5b1d5a66;
  --color-tgb01-glow: oklch(0.353 0.121 328.4 / 0.4);
  --color-tgb01-card: #1a1322;
  --color-tgb01-card: oklch(0.203 0.031 305.2);
  --color-tgb01-sub: #241b2e;
  --color-tgb01-sub: oklch(0.242 0.037 305.5);
  --color-tgb01-ink: #f7eff9;
  --color-tgb01-ink: oklch(0.961 0.016 319.4);
  --color-tgb01-mut: #b8a8c6;
  --color-tgb01-mut: oklch(0.755 0.046 309.2);
  --color-tgb01-line: #352a44;
  --color-tgb01-line: oklch(0.309 0.048 303.1);
  --color-tgb01-a: #e11d48;
  --color-tgb01-a: oklch(0.586 0.222 17.6);
  --color-tgb01-b: #c026d3;
  --color-tgb01-b: oklch(0.591 0.257 322.9);
  --color-tgb01-c: #7c3aed;
  --color-tgb01-c: oklch(0.541 0.247 293);
  --color-tgb01-acc-ink: #f0a6f6;
  --color-tgb01-acc-ink: oklch(0.822 0.135 324.1);
  --color-tgb01-ring: #e879f9;
  --color-tgb01-ring: oklch(0.748 0.207 322.2);
}
```
