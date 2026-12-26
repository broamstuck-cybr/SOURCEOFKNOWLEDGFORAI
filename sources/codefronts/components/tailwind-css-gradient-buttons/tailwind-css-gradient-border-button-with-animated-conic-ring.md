---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-gradient-border-button-with-animated-conic-ring/"
title: "Tailwind CSS Gradient Border Button with Animated Conic Ring"
section: "components"
category: "tailwind-css-gradient-buttons"
category_name: "Tailwind CSS Gradient Buttons"
description: "A team-invite card with two outline buttons whose borders are gradients: a static cyan&rarr;violet&rarr;pink ring on Copy link, and an Upgrade to Teams…"
has_js: "false"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS Gradient Border Button with Animated Conic Ring
Source: https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-gradient-border-button-with-animated-conic-ring/

A team-invite card with two outline buttons whose borders are gradients: a static cyan&rarr;violet&rarr;pink ring on Copy link, and an Upgrade to Teams button whose conic ring orbits continuously and speeds up on hover. Both use the double-background padding-box / border-box trick written as one arbitrary property, and the orbit angle is an @property-registered <angle> so it truly interpolates.
## HTML
```html
<section class="tgb-04 w-full min-h-svh grid place-items-center bg-tgb04-bg bg-[radial-gradient(60%_50%_at_85%_-5%,var(--color-tgb04-glow),transparent_65%),radial-gradient(55%_50%_at_5%_105%,var(--color-tgb04-glow2),transparent_65%)] px-5 py-14 font-tgb04-sans text-tgb04-ink antialiased" aria-label="Tailwind CSS gradient border button demo">
  <article class="w-full max-w-[29rem] rounded-3xl bg-tgb04-card p-6 shadow-tgb04-card ring-1 ring-tgb04-line sm:p-8">
    <div class="flex items-center justify-between gap-4">
      <div class="flex -space-x-2" aria-label="4 teammates already joined" role="img">
        <span class="grid size-9 place-items-center rounded-full bg-tgb04-a/15 text-tgb04-ink text-[12px] font-semibold ring-2 ring-tgb04-card">AK</span>
        <span class="grid size-9 place-items-center rounded-full bg-tgb04-b/15 text-tgb04-ink text-[12px] font-semibold ring-2 ring-tgb04-card">JM</span>
        <span class="grid size-9 place-items-center rounded-full bg-tgb04-c/15 text-tgb04-ink text-[12px] font-semibold ring-2 ring-tgb04-card">RS</span>
        <span class="grid size-9 place-items-center rounded-full bg-tgb04-sub text-tgb04-mut tabular-nums text-[12px] font-semibold ring-2 ring-tgb04-card">+4</span>
      </div>
      <span class="rounded-full bg-tgb04-b/10 px-2.5 py-1 font-tgb04-mono text-[11.5px] font-medium text-tgb04-acc-ink tabular-nums ring-1 ring-tgb04-b/20 ring-inset">3 of 5 seats</span>
    </div>
    <h2 class="mt-6 text-[clamp(22px,4vw,26px)] leading-[1.15] font-bold tracking-[-0.02em] text-balance">Invite your team to Northwind</h2>
    <p class="mt-2 text-[14.5px] leading-relaxed text-tgb04-mut text-pretty">Anyone with the link joins as an editor. Links expire after 7 days and can be revoked from Settings.</p>
    <label for="tgb-04-link" class="mt-6 block text-[12.5px] font-semibold text-tgb04-mut">Invite link</label>
    <div class="mt-2 flex gap-2.5">
      <input id="tgb-04-link" type="text" readonly value="northwind.app/join/7Q4-KX9" class="min-h-12 w-full min-w-0 flex-1 rounded-[14px] bg-tgb04-sub px-4 font-tgb04-mono text-[13.5px] text-tgb04-ink ring-1 ring-tgb04-line ring-inset focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tgb04-ring">
      <button type="button" class="inline-flex min-h-12 items-center justify-center gap-2 rounded-[14px] border-2 border-transparent text-[15px] font-semibold text-tgb04-ink transition-[translate,box-shadow] duration-250 ease-out hover:-translate-y-0.5 active:translate-y-0 focus-visible:outline-2 focus-visible:outline-offset-3 focus-visible:outline-tgb04-ring motion-reduce:transition-none motion-reduce:hover:translate-y-0 shrink-0 px-3.5 sm:px-4 [background:linear-gradient(var(--color-tgb04-card),var(--color-tgb04-card))_padding-box,linear-gradient(120deg,var(--color-tgb04-a),var(--color-tgb04-b)_55%,var(--color-tgb04-c))_border-box] hover:shadow-tgb04-glow"><svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false"><rect x="7" y="7" width="9.5" height="9.5" rx="2" fill="none" stroke="currentColor" stroke-width="1.7"/><path d="M13 4.5A1.5 1.5 0 0 0 11.5 3H5a2 2 0 0 0-2 2v6.5A1.5 1.5 0 0 0 4.5 13" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg><span class="max-[26rem]:sr-only">Copy link</span></button>
    </div>
    <div class="mt-6 border-t border-tgb04-line pt-6">
      <button type="button" class="inline-flex min-h-12 items-center justify-center gap-2 rounded-[14px] border-2 border-transparent text-[15px] font-semibold text-tgb04-ink transition-[translate,box-shadow] duration-250 ease-out hover:-translate-y-0.5 active:translate-y-0 focus-visible:outline-2 focus-visible:outline-offset-3 focus-visible:outline-tgb04-ring motion-reduce:transition-none motion-reduce:hover:translate-y-0 w-full px-6 [background:linear-gradient(var(--color-tgb04-card),var(--color-tgb04-card))_padding-box,conic-gradient(from_var(--tgb04-angle),var(--color-tgb04-a),var(--color-tgb04-b),var(--color-tgb04-c),var(--color-tgb04-a))_border-box] animate-tgb04-spin hover:shadow-tgb04-glow2 hover:[animation-duration:1.2s] focus-visible:[animation-duration:1.2s] motion-reduce:animate-none"><svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false" class="text-tgb04-b"><path d="M10 2.5l1.6 4.4 4.4 1.6-4.4 1.6L10 14.5l-1.6-4.4L4 8.5l4.4-1.6L10 2.5Zm5 10 .7 1.8 1.8.7-1.8.7-.7 1.8-.7-1.8-1.8-.7 1.8-.7.7-1.8Z" fill="currentColor"/></svg>Upgrade to Teams<span class="max-sm:hidden">&middot; unlimited seats</span></button>
      <p class="mt-3 text-center text-[12.5px] text-tgb04-mut">Static ring: <code class="font-tgb04-mono text-[11.5px] text-tgb04-acc-ink">background-clip</code> &middot; orbit: <code class="font-tgb04-mono text-[11.5px] text-tgb04-acc-ink">@property</code> conic</p>
    </div>
  </article>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tgb04-bg: #f4f5fb;
  --color-tgb04-bg: oklch(0.971 0.008 278.6);
  --color-tgb04-glow: #d9d0ff80;
  --color-tgb04-glow: oklch(0.88 0.065 293.8 / 0.5);
  --color-tgb04-glow2: #c4f1fa66;
  --color-tgb04-glow2: oklch(0.929 0.048 211.2 / 0.4);
  --color-tgb04-card: #ffffff;
  --color-tgb04-card: oklch(1 0 0);
  --color-tgb04-sub: #f6f7fc;
  --color-tgb04-sub: oklch(0.977 0.007 277.2);
  --color-tgb04-ink: #121633;
  --color-tgb04-ink: oklch(0.214 0.057 274.7);
  --color-tgb04-mut: #555c7a;
  --color-tgb04-mut: oklch(0.481 0.049 274.2);
  --color-tgb04-line: #e3e5f0;
  --color-tgb04-line: oklch(0.924 0.015 277.8);
  --color-tgb04-a: #0891b2;
  --color-tgb04-a: oklch(0.609 0.111 221.7);
  --color-tgb04-b: #7c3aed;
  --color-tgb04-b: oklch(0.541 0.247 293);
  --color-tgb04-c: #db2777;
  --color-tgb04-c: oklch(0.592 0.218 0.6);
  --color-tgb04-acc-ink: #5b21b6;
  --color-tgb04-acc-ink: oklch(0.432 0.211 292.8);
  --color-tgb04-ring: #7c3aed;
  --color-tgb04-ring: oklch(0.541 0.247 293);
  --font-tgb04-sans: 'Hanken Grotesk', system-ui, sans-serif;
  --font-tgb04-mono: 'Geist Mono', ui-monospace, monospace;
  --shadow-tgb04-card: 0 1px 2px oklch(0.3 0.06 280 / 0.06), 0 30px 60px -30px oklch(0.3 0.1 280 / 0.32);
  --shadow-tgb04-glow: 0 12px 30px -12px oklch(0.6 0.2 295 / 0.55);
  --shadow-tgb04-glow2: 0 14px 34px -10px oklch(0.65 0.2 350 / 0.55);
  --animate-tgb04-spin: tgb04-spin 3.5s linear infinite;

  @keyframes tgb04-spin {
    to {
      --tgb04-angle: 360deg;
    }
  }
}
/* Root rule: the full-bleed contract, stated in CSS as well as in the markup's utilities, so the
   stage is sized before the browser build compiles. */

.tgb-04 {
  width: 100%;
  min-height: 100svh;
}
/* @property is an at-rule utilities can't emit: it types --tgb04-angle as an <angle>, so the conic ring can rotate. */

@property --tgb04-angle {
  syntax: '<angle>';
  inherits: false;
  initial-value: 0deg;
}
/* Dark palette: the same tokens re-pointed, so every utility (and every /opacity modifier) follows. */

@media (prefers-color-scheme: dark) {
  .tgb-04:not([data-theme="light"]) {
    --color-tgb04-bg: #0b1020;
    --color-tgb04-bg: oklch(0.177 0.034 269.6);
    --color-tgb04-glow: #2d1f6b66;
    --color-tgb04-glow: oklch(0.309 0.125 284.8 / 0.4);
    --color-tgb04-glow2: #0b3b4a55;
    --color-tgb04-glow2: oklch(0.329 0.055 223.8 / 0.33);
    --color-tgb04-card: #111832;
    --color-tgb04-card: oklch(0.218 0.052 270.3);
    --color-tgb04-sub: #0d1329;
    --color-tgb04-sub: oklch(0.194 0.045 270.3);
    --color-tgb04-ink: #e7ecff;
    --color-tgb04-ink: oklch(0.945 0.026 274.1);
    --color-tgb04-mut: #9aa3c7;
    --color-tgb04-mut: oklch(0.721 0.053 274);
    --color-tgb04-line: #242c4d;
    --color-tgb04-line: oklch(0.303 0.061 272);
    --color-tgb04-a: #22d3ee;
    --color-tgb04-a: oklch(0.797 0.134 211.5);
    --color-tgb04-b: #a78bfa;
    --color-tgb04-b: oklch(0.709 0.159 293.5);
    --color-tgb04-c: #f472b6;
    --color-tgb04-c: oklch(0.725 0.175 349.8);
    --color-tgb04-acc-ink: #c4b5fd;
    --color-tgb04-acc-ink: oklch(0.811 0.101 293.6);
    --color-tgb04-ring: #67e8f9;
    --color-tgb04-ring: oklch(0.865 0.115 207.1);
  }
}

.tgb-04[data-theme="dark"] {
  --color-tgb04-bg: #0b1020;
  --color-tgb04-bg: oklch(0.177 0.034 269.6);
  --color-tgb04-glow: #2d1f6b66;
  --color-tgb04-glow: oklch(0.309 0.125 284.8 / 0.4);
  --color-tgb04-glow2: #0b3b4a55;
  --color-tgb04-glow2: oklch(0.329 0.055 223.8 / 0.33);
  --color-tgb04-card: #111832;
  --color-tgb04-card: oklch(0.218 0.052 270.3);
  --color-tgb04-sub: #0d1329;
  --color-tgb04-sub: oklch(0.194 0.045 270.3);
  --color-tgb04-ink: #e7ecff;
  --color-tgb04-ink: oklch(0.945 0.026 274.1);
  --color-tgb04-mut: #9aa3c7;
  --color-tgb04-mut: oklch(0.721 0.053 274);
  --color-tgb04-line: #242c4d;
  --color-tgb04-line: oklch(0.303 0.061 272);
  --color-tgb04-a: #22d3ee;
  --color-tgb04-a: oklch(0.797 0.134 211.5);
  --color-tgb04-b: #a78bfa;
  --color-tgb04-b: oklch(0.709 0.159 293.5);
  --color-tgb04-c: #f472b6;
  --color-tgb04-c: oklch(0.725 0.175 349.8);
  --color-tgb04-acc-ink: #c4b5fd;
  --color-tgb04-acc-ink: oklch(0.811 0.101 293.6);
  --color-tgb04-ring: #67e8f9;
  --color-tgb04-ring: oklch(0.865 0.115 207.1);
}
```
