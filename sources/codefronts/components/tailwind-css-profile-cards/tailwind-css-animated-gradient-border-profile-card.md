---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-profile-cards/tailwind-css-animated-gradient-border-profile-card/"
title: "Tailwind CSS Animated Gradient Border Profile Card"
section: "components"
category: "tailwind-css-profile-cards"
category_name: "Tailwind CSS Profile Cards"
description: "A creator profile wrapped in an Instagram-style rotating gradient border &mdash; done the modern way: a conic-gradient painted into a transparent border with…"
has_js: "false"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS Animated Gradient Border Profile Card
Source: https://codefronts.com/components/tailwind-css-profile-cards/tailwind-css-animated-gradient-border-profile-card/

A creator profile wrapped in an Instagram-style rotating gradient border &mdash; done the modern way: a conic-gradient painted into a transparent border with border-box / padding-box backgrounds, its start angle an animated @property. No oversized spinning pseudo-element, no overflow:hidden, no wasted paint. A matching story ring circles the avatar and a CSS-only Subscribe toggle flips to &ldquo;Subscribed&rdquo;.
## HTML
```html
<section class="tpc-13 w-full min-h-svh grid place-items-center bg-tpc13-bg bg-[radial-gradient(60%_50%_at_50%_0%,var(--color-tpc13-glow),transparent_70%)] px-5 py-14 font-tpc13-sans text-tpc13-ink antialiased" aria-label="Animated gradient border profile card demo">
  <div class="relative isolate w-full max-w-[22rem]">
    <span aria-hidden="true" class="pointer-events-none absolute -inset-1 -z-10 rounded-[32px] bg-[conic-gradient(from_var(--tpc13-a),var(--color-tpc13-c1),var(--color-tpc13-c2),var(--color-tpc13-c3),var(--color-tpc13-c4),var(--color-tpc13-c5),var(--color-tpc13-c1))] opacity-45 blur-2xl animate-tpc13-spin motion-reduce:animate-none"></span>
    <article class="rounded-[28px] border-2 border-transparent p-6 shadow-tpc13-card [background:linear-gradient(var(--color-tpc13-card),var(--color-tpc13-card))_padding-box,conic-gradient(from_var(--tpc13-a),var(--color-tpc13-c1),var(--color-tpc13-c2),var(--color-tpc13-c3),var(--color-tpc13-c4),var(--color-tpc13-c5),var(--color-tpc13-c1))_border-box] animate-tpc13-spin motion-reduce:animate-none sm:p-7" aria-labelledby="tpc-13-name">
      <div class="flex items-start justify-between gap-4">
        <div class="grid size-[5.25rem] shrink-0 place-items-center rounded-full border-[3px] border-transparent [background:linear-gradient(var(--color-tpc13-card),var(--color-tpc13-card))_padding-box,conic-gradient(from_var(--tpc13-a),var(--color-tpc13-c1),var(--color-tpc13-c2),var(--color-tpc13-c3),var(--color-tpc13-c4),var(--color-tpc13-c1))_border-box] animate-tpc13-spin motion-reduce:animate-none">
          <div class="grid size-[4.5rem] place-items-center rounded-full bg-linear-135 from-tpc13-c3 to-tpc13-c2 text-[22px] font-bold tracking-[-0.02em] text-white" role="img" aria-label="Iris Zhang">IZ</div>
        </div>
        <p class="mt-1 inline-flex items-center gap-1.5 rounded-full bg-tpc13-chip px-2.5 py-1 text-[11.5px] font-semibold text-tpc13-acc-ink ring-1 ring-tpc13-c3/20"><span aria-hidden="true" class="size-1.5 rounded-full bg-tpc13-c3"></span>Live Thu 6pm</p>
      </div>
      <div class="mt-4 flex items-center gap-1.5">
        <h3 id="tpc-13-name" class="text-[22px] leading-tight font-bold tracking-[-0.025em]">Iris Zhang</h3>
        <svg viewBox="0 0 20 20" width="18" height="18" role="img" aria-label="Verified creator" class="shrink-0 text-tpc13-c5"><path d="M10 1.8l2.2 1.6 2.7-.1.8 2.6 2.2 1.6-.9 2.5.9 2.5-2.2 1.6-.8 2.6-2.7-.1L10 18.2l-2.2-1.6-2.7.1-.8-2.6-2.2-1.6.9-2.5-.9-2.5 2.2-1.6.8-2.6 2.7.1z" fill="currentColor"/><path d="M6.8 10.2l2.2 2.2 4.3-4.6" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>
      </div>
      <p class="mt-0.5 text-[13.5px] text-tpc13-mut">@iris.designs &middot; Design educator</p>
      <p class="mt-3.5 text-[14px] leading-relaxed text-tpc13-ink/85 text-pretty">Daily typography and layout tips for 240k makers. New lesson every weekday, sponsored by curiosity.</p>
      <dl class="mt-5 grid grid-cols-3 divide-x divide-tpc13-line rounded-2xl bg-tpc13-chip py-3 text-center ring-1 ring-tpc13-line">
        <div class="grid gap-0.5"><dt class="order-2 text-[11.5px] text-tpc13-mut">Followers</dt><dd class="text-[17px] font-bold tabular-nums">240k</dd></div>
        <div class="grid gap-0.5"><dt class="order-2 text-[11.5px] text-tpc13-mut">Lessons</dt><dd class="text-[17px] font-bold tabular-nums">1,284</dd></div>
        <div class="grid gap-0.5"><dt class="order-2 text-[11.5px] text-tpc13-mut">Avg. likes</dt><dd class="text-[17px] font-bold tabular-nums">18.6k</dd></div>
      </dl>
      <div class="mt-5 flex items-center gap-3">
        <label class="group/sub relative inline-flex min-h-12 flex-1 cursor-pointer items-center justify-center gap-2 rounded-2xl bg-linear-135 from-tpc13-acc to-tpc13-acc2 px-5 text-[14.5px] font-semibold text-white shadow-tpc13-cta transition-[filter,scale,background-color,color,box-shadow] duration-200 hover:brightness-110 active:scale-[.97] has-checked:bg-none has-checked:bg-tpc13-chip has-checked:text-tpc13-ink has-checked:shadow-none has-checked:ring-1 has-checked:ring-tpc13-line has-focus-visible:outline-2 has-focus-visible:outline-offset-3 has-focus-visible:outline-tpc13-c3 motion-reduce:transition-none motion-reduce:active:scale-100">
          <input type="checkbox" class="sr-only" aria-label="Subscribe to Iris Zhang">
          <svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false" class="group-has-checked/sub:hidden"><path d="M10 4.5v11M4.5 10h11" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
          <svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false" class="hidden text-tpc13-c3 group-has-checked/sub:block"><path d="M4.5 10.5l3.5 3.5 7.5-8" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>
          <span aria-hidden="true" class="group-has-checked/sub:hidden">Subscribe</span><span aria-hidden="true" class="hidden group-has-checked/sub:inline">Subscribed</span>
        </label>
        <a href="#tpc-13-name" aria-label="Turn on live notifications" class="grid size-12 shrink-0 place-items-center rounded-2xl bg-tpc13-chip text-tpc13-ink ring-1 ring-tpc13-line transition-colors duration-200 hover:text-tpc13-acc-ink focus-visible:outline-2 focus-visible:outline-offset-3 focus-visible:outline-tpc13-c3"><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" focusable="false"><path d="M5.5 13.5V9a4.5 4.5 0 0 1 9 0v4.5l1.5 1.5H4zM8.3 17a2 2 0 0 0 3.4 0" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
      </div>
    </article>
  </div>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tpc13-bg: #fbf4f2;
  --color-tpc13-bg: oklch(0.972 0.008 37);
  --color-tpc13-glow: #fa7e1e2e;
  --color-tpc13-glow: oklch(0.723 0.179 51 / 0.18);
  --color-tpc13-card: #ffffff;
  --color-tpc13-card: oklch(1 0 0);
  --color-tpc13-ink: #1e1424;
  --color-tpc13-ink: oklch(0.212 0.034 312);
  --color-tpc13-mut: #64566a;
  --color-tpc13-mut: oklch(0.474 0.036 316);
  --color-tpc13-line: #efe3ea;
  --color-tpc13-line: oklch(0.927 0.016 341);
  --color-tpc13-chip: #fbf1f5;
  --color-tpc13-chip: oklch(0.967 0.012 351);
  --color-tpc13-c1: #feda75;
  --color-tpc13-c1: oklch(0.899 0.127 90);
  --color-tpc13-c2: #fa7e1e;
  --color-tpc13-c2: oklch(0.723 0.179 51);
  --color-tpc13-c3: #d62976;
  --color-tpc13-c3: oklch(0.584 0.212 0);
  --color-tpc13-c4: #962fbf;
  --color-tpc13-c4: oklch(0.525 0.218 314);
  --color-tpc13-c5: #4f5bd5;
  --color-tpc13-c5: oklch(0.532 0.186 274);
  --color-tpc13-acc: #be185d;
  --color-tpc13-acc: oklch(0.525 0.199 4);
  --color-tpc13-acc2: #c2410c;
  --color-tpc13-acc2: oklch(0.553 0.174 38);
  --color-tpc13-acc-ink: #b0174f;
  --color-tpc13-acc-ink: oklch(0.495 0.185 7);
  --font-tpc13-sans: 'Sora', system-ui, sans-serif;
  --shadow-tpc13-card: 0 1px 2px #1e14240f, 0 30px 60px -28px #962fbf59;
  --shadow-tpc13-cta: 0 10px 22px -10px #d62976, inset 0 1px 0 #ffffff47;
  --animate-tpc13-spin: tpc13-spin 6s linear infinite;

  @keyframes tpc13-spin {
    to {
      --tpc13-a: 360deg;
    }
  }
}
/* @property is an at-rule utilities can't emit: it types --tpc13-a as an <angle> so the conic border can turn. */

@property --tpc13-a {
  syntax: "<angle>";
  inherits: false;
  initial-value: 0deg;
}
/* Root rule: the full-bleed contract, stated in CSS as well as in the markup's utilities. */

.tpc-13 {
  width: 100%;
  min-height: 100svh;
}

@media (prefers-color-scheme: dark) {
  .tpc-13:not([data-theme="light"]) {
    --color-tpc13-bg: #0f0d14;
    --color-tpc13-bg: oklch(0.165 0.015 298);
    --color-tpc13-glow: #962fbf33;
    --color-tpc13-glow: oklch(0.525 0.218 314 / 0.2);
    --color-tpc13-card: #17131f;
    --color-tpc13-card: oklch(0.198 0.024 299);
    --color-tpc13-ink: #faf6ff;
    --color-tpc13-ink: oklch(0.979 0.013 306);
    --color-tpc13-mut: #b5aac2;
    --color-tpc13-mut: oklch(0.755 0.036 306);
    --color-tpc13-line: #2c2438;
    --color-tpc13-line: oklch(0.279 0.038 302);
    --color-tpc13-chip: #221b2d;
    --color-tpc13-chip: oklch(0.239 0.035 302);
    --color-tpc13-acc-ink: #ff8fc0;
    --color-tpc13-acc-ink: oklch(0.784 0.145 353);
  }
}

.tpc-13[data-theme="dark"] {
  --color-tpc13-bg: #0f0d14;
  --color-tpc13-bg: oklch(0.165 0.015 298);
  --color-tpc13-glow: #962fbf33;
  --color-tpc13-glow: oklch(0.525 0.218 314 / 0.2);
  --color-tpc13-card: #17131f;
  --color-tpc13-card: oklch(0.198 0.024 299);
  --color-tpc13-ink: #faf6ff;
  --color-tpc13-ink: oklch(0.979 0.013 306);
  --color-tpc13-mut: #b5aac2;
  --color-tpc13-mut: oklch(0.755 0.036 306);
  --color-tpc13-line: #2c2438;
  --color-tpc13-line: oklch(0.279 0.038 302);
  --color-tpc13-chip: #221b2d;
  --color-tpc13-chip: oklch(0.239 0.035 302);
  --color-tpc13-acc-ink: #ff8fc0;
  --color-tpc13-acc-ink: oklch(0.784 0.145 353);
}
```
