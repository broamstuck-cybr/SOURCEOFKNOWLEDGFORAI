---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-outline-button-with-gradient-fill-on-hover/"
title: "Tailwind CSS Outline Button with Gradient Fill on Hover"
section: "components"
category: "tailwind-css-gradient-buttons"
category_name: "Tailwind CSS Gradient Buttons"
description: "An editorial ghost button that is gradient three times over &mdash; border, label and arrow all carry the teal&rarr;emerald&rarr;lime recipe &mdash; and…"
has_js: "false"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS Outline Button with Gradient Fill on Hover
Source: https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-outline-button-with-gradient-fill-on-hover/

An editorial ghost button that is gradient three times over &mdash; border, label and arrow all carry the teal&rarr;emerald&rarr;lime recipe &mdash; and floods with the full gradient on hover as a fill unrolls upward with origin-bottom scale-y-0 group-hover:scale-y-100. The label flips from clipped gradient text to solid only once the fill is mostly up, so legibility never dips mid-transition.
## HTML
```html
<section class="tgb-05 w-full min-h-svh grid place-items-center bg-tgb05-paper px-5 py-14 font-tgb05-sans text-tgb05-ink antialiased" aria-label="Tailwind CSS outline button with gradient fill on hover demo">
  <article class="w-full max-w-[34rem]">
    <div aria-hidden="true" class="h-36 overflow-hidden rounded-2xl ring-1 ring-tgb05-line sm:h-44">
      <svg viewBox="0 0 540 176" preserveAspectRatio="xMidYMid slice" width="540" height="176" class="size-full" focusable="false">
        <defs>
          <pattern id="tgb-05-sprouts" width="40" height="54" patternUnits="userSpaceOnUse">
            <path d="M20 42V30" class="stroke-tgb05-b" stroke-width="2" stroke-linecap="round" fill="none"/>
            <path d="M20 32c-6 0-9-4-9-9 5 0 9 3 9 9Zm0-2c0-6 4-10 10-10 0 6-4 10-10 10Z" class="fill-tgb05-a"/>
          </pattern>
          <linearGradient id="tgb-05-sky" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0" class="[stop-color:var(--color-tgb05-a)]" stop-opacity=".18"/>
            <stop offset="1" class="[stop-color:var(--color-tgb05-c)]" stop-opacity=".22"/>
          </linearGradient>
        </defs>
        <rect width="540" height="176" class="fill-tgb05-cover"/>
        <rect width="540" height="176" fill="url(#tgb-05-sky)"/>
        <g class="fill-tgb05-b/12"><rect x="-20" y="14" width="580" height="38" rx="19"/><rect x="-20" y="68" width="580" height="38" rx="19"/><rect x="-20" y="122" width="580" height="38" rx="19"/></g>
        <rect width="540" height="176" fill="url(#tgb-05-sprouts)" opacity=".85"/>
      </svg>
    </div>
    <div class="mt-7 border-t-[3px] border-tgb05-ink pt-6">
      <p class="text-[11.5px] font-bold tracking-[0.2em] text-tgb05-kicker uppercase">Field Notes &middot; Issue 07</p>
      <h2 class="mt-3 font-tgb05-serif text-[clamp(28px,5vw,36px)] leading-[1.12] font-semibold tracking-[-0.015em] text-balance">The quiet return of the kitchen garden</h2>
      <p class="mt-3 font-tgb05-serif text-[17px] leading-[1.65] text-tgb05-mut text-pretty">Twelve growers on why small plots, old seeds and slow seasons are winning back a generation raised on same-day delivery.</p>
      <div class="mt-5 flex items-center gap-3 text-[13px] text-tgb05-mut">
        <span aria-hidden="true" class="grid size-9 place-items-center rounded-full bg-tgb05-b/12 text-[12px] font-bold text-tgb05-kicker ring-1 ring-tgb05-b/20">MO</span>
        <p><span class="font-semibold text-tgb05-ink">Maya Okafor</span> &middot; <span class="tabular-nums">9 min read</span> &middot; <time datetime="2026-10-24">Oct 24</time></p>
      </div>
      <div class="mt-7 flex flex-wrap items-center gap-3">
        <button type="button" class="group/g relative isolate inline-flex min-h-12 items-center gap-2 overflow-hidden rounded-[10px] border-2 border-transparent px-6 text-[15px] font-semibold [background:linear-gradient(var(--color-tgb05-paper),var(--color-tgb05-paper))_padding-box,linear-gradient(100deg,var(--color-tgb05-a),var(--color-tgb05-b)_55%,var(--color-tgb05-c))_border-box] transition-shadow duration-300 hover:shadow-tgb05-btn focus-visible:shadow-tgb05-btn focus-visible:outline-2 focus-visible:outline-offset-3 focus-visible:outline-tgb05-ring motion-reduce:transition-none">
          <span aria-hidden="true" class="absolute inset-0 -z-10 origin-bottom scale-y-0 bg-linear-100 from-tgb05-a via-tgb05-b via-55% to-tgb05-c transition-transform duration-380 ease-[cubic-bezier(.65,0,.35,1)] group-hover/g:scale-y-100 group-focus-visible/g:scale-y-100 group-active/g:brightness-95 motion-reduce:transition-none"></span>
          <span class="bg-linear-100 from-tgb05-a via-tgb05-b via-55% to-tgb05-c bg-clip-text text-transparent transition-colors duration-300 group-hover/g:text-tgb05-on group-hover/g:delay-100 group-focus-visible/g:text-tgb05-on motion-reduce:transition-none">Read the story</span>
          <svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false" class="text-tgb05-c transition-[color,translate] duration-300 group-hover/g:translate-x-0.5 group-hover/g:text-tgb05-on group-hover/g:delay-100 group-focus-visible/g:text-tgb05-on motion-reduce:transition-none"><path d="M4 10h11m-4.5-4.5L15 10l-4.5 4.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>
        </button>
        <button type="button" class="inline-flex min-h-12 items-center gap-2 rounded-[10px] px-3 text-[15px] font-semibold text-tgb05-mut underline decoration-tgb05-line decoration-2 underline-offset-[5px] transition-colors duration-200 hover:text-tgb05-ink hover:decoration-tgb05-b focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tgb05-ring motion-reduce:transition-none"><svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false"><path d="M6 3.5h8a1 1 0 0 1 1 1V17l-5-3.2L5 17V4.5a1 1 0 0 1 1-1Z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>Save for later</button>
      </div>
    </div>
  </article>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tgb05-paper: #f6f8f3;
  --color-tgb05-paper: oklch(0.976 0.007 124.4);
  --color-tgb05-cover: #e7efe3;
  --color-tgb05-cover: oklch(0.943 0.018 134.9);
  --color-tgb05-ink: #16261f;
  --color-tgb05-ink: oklch(0.252 0.025 165.3);
  --color-tgb05-mut: #4e5f57;
  --color-tgb05-mut: oklch(0.469 0.024 165.2);
  --color-tgb05-line: #d9e1d6;
  --color-tgb05-line: oklch(0.901 0.017 137);
  --color-tgb05-a: #0f766e;
  --color-tgb05-a: oklch(0.511 0.086 186.4);
  --color-tgb05-b: #047857;
  --color-tgb05-b: oklch(0.508 0.105 165.6);
  --color-tgb05-c: #4d7c0f;
  --color-tgb05-c: oklch(0.532 0.141 131.6);
  --color-tgb05-on: #ffffff;
  --color-tgb05-on: oklch(1 0 0);
  --color-tgb05-kicker: #0f6b4f;
  --color-tgb05-kicker: oklch(0.47 0.093 166.3);
  --color-tgb05-ring: #047857;
  --color-tgb05-ring: oklch(0.508 0.105 165.6);
  --font-tgb05-sans: 'Schibsted Grotesk', system-ui, sans-serif;
  --font-tgb05-serif: 'Newsreader', Georgia, serif;
  --shadow-tgb05-btn: 0 12px 26px -12px oklch(0.5 0.1 170 / 0.55);
}
/* Root rule: the full-bleed contract, stated in CSS as well as in the markup's utilities, so the
   stage is sized before the browser build compiles. */

.tgb-05 {
  width: 100%;
  min-height: 100svh;
}
/* Dark palette: the same tokens re-pointed, so every utility (and every /opacity modifier) follows. */

@media (prefers-color-scheme: dark) {
  .tgb-05:not([data-theme="light"]) {
    --color-tgb05-paper: #0d1512;
    --color-tgb05-paper: oklch(0.186 0.014 169.8);
    --color-tgb05-cover: #13201b;
    --color-tgb05-cover: oklch(0.23 0.021 168.6);
    --color-tgb05-ink: #e9f2ec;
    --color-tgb05-ink: oklch(0.953 0.012 157);
    --color-tgb05-mut: #9db3a7;
    --color-tgb05-mut: oklch(0.746 0.03 161.8);
    --color-tgb05-line: #23332c;
    --color-tgb05-line: oklch(0.304 0.025 166);
    --color-tgb05-a: #2dd4bf;
    --color-tgb05-a: oklch(0.785 0.133 181.9);
    --color-tgb05-b: #34d399;
    --color-tgb05-b: oklch(0.773 0.153 163.2);
    --color-tgb05-c: #a3e635;
    --color-tgb05-c: oklch(0.849 0.207 128.8);
    --color-tgb05-on: #052e22;
    --color-tgb05-on: oklch(0.27 0.05 168.8);
    --color-tgb05-kicker: #6ee7b7;
    --color-tgb05-kicker: oklch(0.845 0.13 165);
    --color-tgb05-ring: #6ee7b7;
    --color-tgb05-ring: oklch(0.845 0.13 165);
  }
}

.tgb-05[data-theme="dark"] {
  --color-tgb05-paper: #0d1512;
  --color-tgb05-paper: oklch(0.186 0.014 169.8);
  --color-tgb05-cover: #13201b;
  --color-tgb05-cover: oklch(0.23 0.021 168.6);
  --color-tgb05-ink: #e9f2ec;
  --color-tgb05-ink: oklch(0.953 0.012 157);
  --color-tgb05-mut: #9db3a7;
  --color-tgb05-mut: oklch(0.746 0.03 161.8);
  --color-tgb05-line: #23332c;
  --color-tgb05-line: oklch(0.304 0.025 166);
  --color-tgb05-a: #2dd4bf;
  --color-tgb05-a: oklch(0.785 0.133 181.9);
  --color-tgb05-b: #34d399;
  --color-tgb05-b: oklch(0.773 0.153 163.2);
  --color-tgb05-c: #a3e635;
  --color-tgb05-c: oklch(0.849 0.207 128.8);
  --color-tgb05-on: #052e22;
  --color-tgb05-on: oklch(0.27 0.05 168.8);
  --color-tgb05-kicker: #6ee7b7;
  --color-tgb05-kicker: oklch(0.845 0.13 165);
  --color-tgb05-ring: #6ee7b7;
  --color-tgb05-ring: oklch(0.845 0.13 165);
}
```
