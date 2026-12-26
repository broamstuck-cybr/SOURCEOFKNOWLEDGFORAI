---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-profile-cards/tailwind-css-testimonial-card-with-star-rating-and-avatar/"
title: "Tailwind CSS Testimonial Card with Star Rating and Avatar"
section: "components"
category: "tailwind-css-profile-cards"
category_name: "Tailwind CSS Profile Cards"
description: "A single customer quote built to convert: an amber quote-mark tile, a 5.0 star row, the testimonial in an italic Newsreader serif with the key result…"
has_js: "false"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS Testimonial Card with Star Rating and Avatar
Source: https://codefronts.com/components/tailwind-css-profile-cards/tailwind-css-testimonial-card-with-star-rating-and-avatar/

A single customer quote built to convert: an amber quote-mark tile, a 5.0 star row, the testimonial in an italic Newsreader serif with the key result highlighter-marked, SVG stars that screen readers hear as &ldquo;Rated 5 out of 5&rdquo;, and a reviewer row with avatar, role and company logo &mdash; all in proper <figure> / <blockquote> / <figcaption> semantics.
## HTML
```html
<section class="tpc-17 w-full min-h-svh grid place-items-center bg-tpc17-bg bg-[radial-gradient(65%_55%_at_50%_0%,var(--color-tpc17-glow),transparent_72%)] px-4 py-14 font-tpc17-sans text-tpc17-ink antialiased sm:px-6" aria-label="Tailwind CSS testimonial card with star rating and avatar demo">
  <figure class="relative w-full max-w-[31rem] overflow-hidden rounded-[1.75rem] bg-tpc17-card px-6 pt-7 pb-6 shadow-tpc17-card ring-1 ring-tpc17-line transition duration-700 ease-[cubic-bezier(.16,1,.3,1)] starting:translate-y-3 starting:opacity-0 motion-reduce:transition-none sm:px-9 sm:pt-9 sm:pb-8">
    <div class="relative flex items-center justify-between gap-3">
      <span aria-hidden="true" class="grid size-11 place-items-center rounded-2xl bg-linear-to-br from-tpc17-acc2 to-tpc17-acc text-tpc17-on-acc shadow-tpc17-avatar"><svg viewBox="0 0 64 48" width="20" height="15"><path fill="currentColor" d="M0 48V30.6C0 13.7 8.4 3.5 25.2 0l2.9 6.2C19.6 8.7 15.1 13.7 14.6 21h12.6v27zm36.8 0V30.6C36.8 13.7 45.2 3.5 62 0l2 6.2C55.6 8.7 51.9 13.7 51.4 21H64v27z"/></svg></span>
      <p class="flex items-center gap-2"><span class="flex items-center gap-0.5 text-tpc17-star"><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" class="drop-shadow-[0_1px_0_var(--color-tpc17-card)]"><path fill="currentColor" d="M10 1.6l2.55 5.3 5.85.82-4.25 4.1 1.03 5.78L10 14.85 4.82 17.6l1.03-5.78L1.6 7.72l5.85-.82z"/></svg><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" class="drop-shadow-[0_1px_0_var(--color-tpc17-card)]"><path fill="currentColor" d="M10 1.6l2.55 5.3 5.85.82-4.25 4.1 1.03 5.78L10 14.85 4.82 17.6l1.03-5.78L1.6 7.72l5.85-.82z"/></svg><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" class="drop-shadow-[0_1px_0_var(--color-tpc17-card)]"><path fill="currentColor" d="M10 1.6l2.55 5.3 5.85.82-4.25 4.1 1.03 5.78L10 14.85 4.82 17.6l1.03-5.78L1.6 7.72l5.85-.82z"/></svg><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" class="drop-shadow-[0_1px_0_var(--color-tpc17-card)]"><path fill="currentColor" d="M10 1.6l2.55 5.3 5.85.82-4.25 4.1 1.03 5.78L10 14.85 4.82 17.6l1.03-5.78L1.6 7.72l5.85-.82z"/></svg><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" class="drop-shadow-[0_1px_0_var(--color-tpc17-card)]"><path fill="currentColor" d="M10 1.6l2.55 5.3 5.85.82-4.25 4.1 1.03 5.78L10 14.85 4.82 17.6l1.03-5.78L1.6 7.72l5.85-.82z"/></svg></span><span class="text-[13px] font-semibold tabular-nums"><span aria-hidden="true">5.0</span><span class="sr-only">Rated 5 out of 5</span></span></p>
    </div>

    <blockquote class="relative mt-5">
      <p class="font-tpc17-serif text-[1.3rem] leading-[1.5] tracking-[-0.005em] text-pretty italic sm:text-[1.45rem]">&ldquo;The onboarding flow they designed <mark class="rounded-[0.2em] bg-transparent bg-linear-to-t from-tpc17-mark from-45% to-transparent to-45% px-0.5 text-tpc17-ink not-italic box-decoration-clone font-medium">cut our drop-off by 40%</mark> in six weeks. Genuinely the best design partner we&rsquo;ve worked with.&rdquo;</p>
    </blockquote>

    <figcaption class="relative mt-7 flex items-center gap-3.5 border-t border-tpc17-line pt-5">
      <span role="img" aria-label="Hannah Park" class="grid size-12 shrink-0 place-items-center rounded-full bg-linear-to-br from-tpc17-acc2 to-tpc17-acc text-[15px] font-bold text-tpc17-on-acc shadow-tpc17-avatar ring-[3px] ring-tpc17-card">HP</span>
      <span class="min-w-0 flex-1">
        <cite class="block text-[15px] font-semibold tracking-[-0.01em] not-italic">Hannah Park</cite>
        <span class="mt-0.5 block truncate text-[13px] text-tpc17-mut">VP Product, Northwind</span>
      </span>
      <span class="flex shrink-0 items-center gap-2 rounded-xl bg-tpc17-sunk py-1.5 ps-1.5 pe-3 ring-1 ring-tpc17-line">
        <svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true" class="text-tpc17-logo"><rect width="24" height="24" rx="7" fill="currentColor"/><path d="M7.5 17V7l9 10V7" fill="none" stroke="var(--color-tpc17-card)" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>
        <span class="text-[13px] font-semibold tracking-[-0.01em] max-sm:sr-only">Northwind</span>
      </span>
    </figcaption>

    <p class="relative mt-5 flex flex-wrap items-center gap-x-2.5 gap-y-1.5 text-[12px] text-tpc17-mut tabular-nums"><span class="inline-flex items-center gap-1 rounded-full bg-tpc17-sunk px-2 py-0.5 font-semibold text-tpc17-acc-ink ring-1 ring-tpc17-line"><svg viewBox="0 0 20 20" width="12" height="12" aria-hidden="true"><path d="M5 10.5l3.2 3.2L15.5 6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>Verified client</span>SaaS onboarding redesign<span aria-hidden="true" class="max-sm:hidden">·</span><time datetime="2026-09-18">Sep 18, 2026</time></p>
  </figure>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tpc17-bg: #fbf5ec;
  --color-tpc17-bg: oklch(0.972 0.014 80);
  --color-tpc17-glow: #ffdfb5bf;
  --color-tpc17-glow: oklch(0.92 0.065 75 / 0.75);
  --color-tpc17-card: #fffdf9;
  --color-tpc17-card: oklch(0.995 0.006 85);
  --color-tpc17-sunk: #f8f3e9;
  --color-tpc17-sunk: oklch(0.965 0.014 80);
  --color-tpc17-ink: #161d2b;
  --color-tpc17-ink: oklch(0.23 0.03 265);
  --color-tpc17-mut: #535b6c;
  --color-tpc17-mut: oklch(0.47 0.03 265);
  --color-tpc17-line: #e7ded1;
  --color-tpc17-line: oklch(0.905 0.02 80);
  --color-tpc17-quote: #f6d9b2;
  --color-tpc17-quote: oklch(0.9 0.06 75);
  --color-tpc17-star: #ec940d;
  --color-tpc17-star: oklch(0.74 0.16 68);
  --color-tpc17-star-off: #e2d6c2;
  --color-tpc17-star-off: oklch(0.88 0.03 80);
  --color-tpc17-acc: #f3821d;
  --color-tpc17-acc: oklch(0.72 0.17 55);
  --color-tpc17-acc2: #fab72a;
  --color-tpc17-acc2: oklch(0.82 0.16 80);
  --color-tpc17-acc-ink: #994a00;
  --color-tpc17-acc-ink: oklch(0.5 0.13 55);
  --color-tpc17-mark: #ffd16bcc;
  --color-tpc17-mark: oklch(0.88 0.13 85 / 0.8);
  --color-tpc17-ring: #bb5d00;
  --color-tpc17-ring: oklch(0.58 0.15 55);
  --color-tpc17-logo: #1f2d4c;
  --color-tpc17-logo: oklch(0.3 0.06 265);
  --color-tpc17-on-acc: #291508;
  --color-tpc17-on-acc: oklch(0.22 0.04 50);
  --font-tpc17-sans: 'Hanken Grotesk', system-ui, sans-serif;
  --font-tpc17-serif: 'Newsreader', Georgia, serif;
  --shadow-tpc17-card: 0 1px 2px oklch(0.3 0.04 265 / 0.06), 0 30px 64px -30px oklch(0.35 0.06 265 / 0.38);
  --shadow-tpc17-avatar: 0 10px 24px -10px oklch(0.7 0.17 55 / 0.8);
}
/* Root rule: the full-bleed contract, stated in CSS as well as in the markup's utilities, so the
   stage is sized before the browser build compiles. */

.tpc-17 {
  width: 100%;
  min-height: 100svh;
}
/* Dark "midnight ink": navy card, gold stars brightened, the highlighter drops to a low-alpha amber so the ink stays readable. */

@media (prefers-color-scheme: dark) {
  .tpc-17:not([data-theme="light"]) {
    --color-tpc17-bg: #080c1a;
    --color-tpc17-bg: oklch(0.16 0.03 270);
    --color-tpc17-glow: #202b5199;
    --color-tpc17-glow: oklch(0.3 0.07 270 / 0.6);
    --color-tpc17-card: #111627;
    --color-tpc17-card: oklch(0.205 0.035 270);
    --color-tpc17-sunk: #181e32;
    --color-tpc17-sunk: oklch(0.24 0.04 270);
    --color-tpc17-ink: #f5f1e9;
    --color-tpc17-ink: oklch(0.96 0.012 85);
    --color-tpc17-mut: #a9b1c5;
    --color-tpc17-mut: oklch(0.76 0.03 270);
    --color-tpc17-line: #2b3248;
    --color-tpc17-line: oklch(0.32 0.04 270);
    --color-tpc17-quote: #273359;
    --color-tpc17-quote: oklch(0.33 0.07 270);
    --color-tpc17-star: #fdba2f;
    --color-tpc17-star: oklch(0.83 0.16 80);
    --color-tpc17-star-off: #3a4258;
    --color-tpc17-star-off: oklch(0.38 0.04 270);
    --color-tpc17-acc: #f3821d;
    --color-tpc17-acc: oklch(0.72 0.17 55);
    --color-tpc17-acc2: #fab72a;
    --color-tpc17-acc2: oklch(0.82 0.16 80);
    --color-tpc17-acc-ink: #fcc364;
    --color-tpc17-acc-ink: oklch(0.85 0.13 78);
    --color-tpc17-mark: #9f62008c;
    --color-tpc17-mark: oklch(0.55 0.13 72 / 0.55);
    --color-tpc17-ring: #f6b84d;
    --color-tpc17-ring: oklch(0.82 0.14 78);
    --color-tpc17-logo: #d0d7ec;
    --color-tpc17-logo: oklch(0.88 0.03 270);
    --color-tpc17-on-acc: #291508;
    --color-tpc17-on-acc: oklch(0.22 0.04 50);
  }
}

.tpc-17[data-theme="dark"] {
  --color-tpc17-bg: #080c1a;
  --color-tpc17-bg: oklch(0.16 0.03 270);
  --color-tpc17-glow: #202b5199;
  --color-tpc17-glow: oklch(0.3 0.07 270 / 0.6);
  --color-tpc17-card: #111627;
  --color-tpc17-card: oklch(0.205 0.035 270);
  --color-tpc17-sunk: #181e32;
  --color-tpc17-sunk: oklch(0.24 0.04 270);
  --color-tpc17-ink: #f5f1e9;
  --color-tpc17-ink: oklch(0.96 0.012 85);
  --color-tpc17-mut: #a9b1c5;
  --color-tpc17-mut: oklch(0.76 0.03 270);
  --color-tpc17-line: #2b3248;
  --color-tpc17-line: oklch(0.32 0.04 270);
  --color-tpc17-quote: #273359;
  --color-tpc17-quote: oklch(0.33 0.07 270);
  --color-tpc17-star: #fdba2f;
  --color-tpc17-star: oklch(0.83 0.16 80);
  --color-tpc17-star-off: #3a4258;
  --color-tpc17-star-off: oklch(0.38 0.04 270);
  --color-tpc17-acc: #f3821d;
  --color-tpc17-acc: oklch(0.72 0.17 55);
  --color-tpc17-acc2: #fab72a;
  --color-tpc17-acc2: oklch(0.82 0.16 80);
  --color-tpc17-acc-ink: #fcc364;
  --color-tpc17-acc-ink: oklch(0.85 0.13 78);
  --color-tpc17-mark: #9f62008c;
  --color-tpc17-mark: oklch(0.55 0.13 72 / 0.55);
  --color-tpc17-ring: #f6b84d;
  --color-tpc17-ring: oklch(0.82 0.14 78);
  --color-tpc17-logo: #d0d7ec;
  --color-tpc17-logo: oklch(0.88 0.03 270);
  --color-tpc17-on-acc: #291508;
  --color-tpc17-on-acc: oklch(0.22 0.04 50);
}
```
