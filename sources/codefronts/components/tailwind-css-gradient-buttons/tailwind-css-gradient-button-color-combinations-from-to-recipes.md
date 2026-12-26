---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-gradient-button-color-combinations-from-to-recipes/"
title: "Tailwind CSS Gradient Button Color Combinations (from / to Recipes)"
section: "components"
category: "tailwind-css-gradient-buttons"
category_name: "Tailwind CSS Gradient Buttons"
description: "A design-system specimen sheet of four copy-paste Tailwind gradient button recipes &mdash; Iris, Ocean, Mint and Ember &mdash; each one a single class…"
has_js: "false"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS Gradient Button Color Combinations (from / to Recipes)
Source: https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-gradient-button-color-combinations-from-to-recipes/

A design-system specimen sheet of four copy-paste Tailwind gradient button recipes &mdash; Iris, Ocean, Mint and Ember &mdash; each one a single class string: a from-*/to-* pair, a hue-matched coloured shadow and a hover that deepens one shade. Because v4 registers the gradient stop variables as typed <color> properties, the hover eases between shades instead of snapping &mdash; no ::before crossfade layer required.
## HTML
```html
<section class="tgb-18 w-full min-h-svh grid place-items-center bg-tgb18-bg bg-[radial-gradient(70%_50%_at_50%_0%,var(--color-tgb18-glow),transparent_70%)] px-4 py-14 font-tgb18-sans text-tgb18-ink antialiased sm:px-6" aria-label="Tailwind CSS gradient button color combinations demo">
  <div class="grid w-full max-w-[46rem] gap-8">
    <header class="grid justify-items-center gap-3 text-center">
      <p class="inline-flex items-center gap-2 rounded-full bg-tgb18-card px-3 py-1 text-[12px] font-medium text-tgb18-mut ring-1 ring-tgb18-line"><span aria-hidden="true" class="size-1.5 rounded-full bg-linear-to-r from-indigo-600 to-violet-600"></span>Design system · Buttons</p>
      <h2 class="text-[clamp(26px,4.4vw,36px)] leading-[1.1] font-semibold tracking-[-0.03em] text-balance">Four gradient recipes, one class string each</h2>
      <p class="max-w-[34rem] text-[15px] leading-relaxed text-tgb18-mut text-pretty">A from/to pair, a hue-matched shadow and a hover that eases one shade deeper. Every stop clears 4.5:1 against white text.</p>
    </header>

    <div class="overflow-hidden rounded-2xl bg-tgb18-card shadow-tgb18-card ring-1 ring-tgb18-line">
      <div class="flex flex-wrap items-center justify-between gap-3 border-b border-tgb18-line bg-tgb18-head px-5 py-3.5 sm:px-6">
        <p class="text-[13.5px] font-semibold">Gradient recipes <span class="ms-1.5 font-normal text-tgb18-mut tabular-nums">4 variants</span></p>
        <code class="rounded-md bg-tgb18-chip px-2 py-1 font-tgb18-mono text-[11.5px] text-tgb18-mut ring-1 ring-tgb18-line ring-inset">bg-linear-to-r</code>
      </div>

      <ul role="list" class="grid gap-px bg-tgb18-line sm:grid-cols-2">
        <li class="grid justify-items-center gap-4 bg-tgb18-card px-5 py-8">
          <button type="button" class="inline-flex min-h-11 items-center gap-2 rounded-[10px] bg-linear-to-r from-indigo-600 to-violet-600 px-5 text-[14px] font-semibold text-white shadow-lg shadow-indigo-600/35 inset-shadow-[0_1px_0_rgb(255_255_255/0.22)] transition-[--tw-gradient-from,--tw-gradient-to,translate,box-shadow,scale] duration-300 ease-out hover:-translate-y-0.5 hover:from-indigo-700 hover:to-violet-700 hover:shadow-xl hover:shadow-indigo-600/45 focus-visible:outline-2 focus-visible:outline-offset-3 focus-visible:outline-indigo-600 active:translate-y-0 active:scale-[.98] motion-reduce:transition-none motion-reduce:hover:translate-y-0">
            <svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false"><path d="M10 2.5 3.5 6v8l6.5 3.5 6.5-3.5V6L10 2.5Zm0 0v15M3.5 6 10 9.5 16.5 6" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>
            Deploy project
          </button>
          <p class="flex items-center gap-2 text-center font-tgb18-mono text-[11.5px] leading-relaxed text-tgb18-mut"><span aria-hidden="true" class="flex -space-x-1"><span class="size-3 rounded-full bg-indigo-600 ring-2 ring-tgb18-card"></span><span class="size-3 rounded-full bg-violet-600 ring-2 ring-tgb18-card"></span></span>from-indigo-600 to-violet-600</p>
        </li>
        <li class="grid justify-items-center gap-4 bg-tgb18-card px-5 py-8">
          <button type="button" class="inline-flex min-h-11 items-center gap-2 rounded-[10px] bg-linear-to-r from-cyan-700 to-blue-600 px-5 text-[14px] font-semibold text-white shadow-lg shadow-cyan-700/35 inset-shadow-[0_1px_0_rgb(255_255_255/0.22)] transition-[--tw-gradient-from,--tw-gradient-to,translate,box-shadow,scale] duration-300 ease-out hover:-translate-y-0.5 hover:from-cyan-800 hover:to-blue-700 hover:shadow-xl hover:shadow-cyan-700/45 focus-visible:outline-2 focus-visible:outline-offset-3 focus-visible:outline-cyan-700 active:translate-y-0 active:scale-[.98] motion-reduce:transition-none motion-reduce:hover:translate-y-0">
            <svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false"><path d="M7.5 9a3 3 0 1 0 0-6 3 3 0 0 0 0 6Zm-5 8c0-2.8 2.2-5 5-5s5 2.2 5 5M15 7v6m-3-3h6" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>
            Invite your team
          </button>
          <p class="flex items-center gap-2 text-center font-tgb18-mono text-[11.5px] leading-relaxed text-tgb18-mut"><span aria-hidden="true" class="flex -space-x-1"><span class="size-3 rounded-full bg-cyan-700 ring-2 ring-tgb18-card"></span><span class="size-3 rounded-full bg-blue-600 ring-2 ring-tgb18-card"></span></span>from-cyan-700 to-blue-600</p>
        </li>
        <li class="grid justify-items-center gap-4 bg-tgb18-card px-5 py-8">
          <button type="button" class="inline-flex min-h-11 items-center gap-2 rounded-[10px] bg-linear-to-r from-emerald-700 to-teal-700 px-5 text-[14px] font-semibold text-white shadow-lg shadow-emerald-700/35 inset-shadow-[0_1px_0_rgb(255_255_255/0.22)] transition-[--tw-gradient-from,--tw-gradient-to,translate,box-shadow,scale] duration-300 ease-out hover:-translate-y-0.5 hover:from-emerald-800 hover:to-teal-800 hover:shadow-xl hover:shadow-emerald-700/45 focus-visible:outline-2 focus-visible:outline-offset-3 focus-visible:outline-emerald-700 active:translate-y-0 active:scale-[.98] motion-reduce:transition-none motion-reduce:hover:translate-y-0">
            <svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false"><path d="M2.5 6.5A1.5 1.5 0 0 1 4 5h12a1.5 1.5 0 0 1 1.5 1.5v7A1.5 1.5 0 0 1 16 15H4a1.5 1.5 0 0 1-1.5-1.5v-7ZM2.5 8.5h15M5.5 12h3" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>
            Enable billing
          </button>
          <p class="flex items-center gap-2 text-center font-tgb18-mono text-[11.5px] leading-relaxed text-tgb18-mut"><span aria-hidden="true" class="flex -space-x-1"><span class="size-3 rounded-full bg-emerald-700 ring-2 ring-tgb18-card"></span><span class="size-3 rounded-full bg-teal-700 ring-2 ring-tgb18-card"></span></span>from-emerald-700 to-teal-700</p>
        </li>
        <li class="grid justify-items-center gap-4 bg-tgb18-card px-5 py-8">
          <button type="button" class="inline-flex min-h-11 items-center gap-2 rounded-[10px] bg-linear-to-r from-rose-600 to-orange-700 px-5 text-[14px] font-semibold text-white shadow-lg shadow-rose-600/35 inset-shadow-[0_1px_0_rgb(255_255_255/0.22)] transition-[--tw-gradient-from,--tw-gradient-to,translate,box-shadow,scale] duration-300 ease-out hover:-translate-y-0.5 hover:from-rose-700 hover:to-orange-800 hover:shadow-xl hover:shadow-rose-600/45 focus-visible:outline-2 focus-visible:outline-offset-3 focus-visible:outline-rose-600 active:translate-y-0 active:scale-[.98] motion-reduce:transition-none motion-reduce:hover:translate-y-0">
            <svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false"><path d="M11 2.5 4.5 11H10l-1 6.5L15.5 9H10l1-6.5Z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>
            Upgrade to Pro
          </button>
          <p class="flex items-center gap-2 text-center font-tgb18-mono text-[11.5px] leading-relaxed text-tgb18-mut"><span aria-hidden="true" class="flex -space-x-1"><span class="size-3 rounded-full bg-rose-600 ring-2 ring-tgb18-card"></span><span class="size-3 rounded-full bg-orange-700 ring-2 ring-tgb18-card"></span></span>from-rose-600 to-orange-700</p>
        </li>
      </ul>

      <p class="flex flex-wrap items-center gap-x-4 gap-y-1.5 border-t border-tgb18-line bg-tgb18-head px-5 py-3 font-tgb18-mono text-[11.5px] text-tgb18-mut sm:px-6"><span>hover: one step deeper</span><span aria-hidden="true" class="max-sm:hidden">·</span><span>shadow-*/35 → /45</span><span aria-hidden="true" class="max-sm:hidden">·</span><span>ease 300ms</span></p>
    </div>
  </div>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tgb18-bg: #f6f7fb;
  --color-tgb18-bg: oklch(0.977 0.005 275);
  --color-tgb18-glow: #dfe3ffcc;
  --color-tgb18-glow: oklch(0.921 0.038 279.2 / 0.8);
  --color-tgb18-card: #ffffff;
  --color-tgb18-card: oklch(1 0 0);
  --color-tgb18-head: #f8f9fc;
  --color-tgb18-head: oklch(0.982 0.004 271.4);
  --color-tgb18-ink: #0f172a;
  --color-tgb18-ink: oklch(0.208 0.04 265.8);
  --color-tgb18-mut: #556070;
  --color-tgb18-mut: oklch(0.486 0.029 257.7);
  --color-tgb18-line: #e3e7ef;
  --color-tgb18-line: oklch(0.927 0.012 264.5);
  --color-tgb18-chip: #eef1f7;
  --color-tgb18-chip: oklch(0.958 0.009 264.5);
  --font-tgb18-sans: 'Geist', ui-sans-serif, system-ui, sans-serif;
  --font-tgb18-mono: 'Geist Mono', ui-monospace, SFMono-Regular, monospace;
  --shadow-tgb18-card: 0 1px 2px oklch(0.3 0.03 265 / 0.06), 0 28px 60px -30px oklch(0.35 0.08 270 / 0.3);
}
/* Root rule: the full-bleed contract, stated in CSS as well as in the markup's utilities. */

.tgb-18 {
  width: 100%;
  min-height: 100svh;
}
/* Dark palette: the same tokens re-pointed, so every utility (and every /opacity modifier) follows. */

@media (prefers-color-scheme: dark) {
  .tgb-18:not([data-theme="light"]) {
    --color-tgb18-bg: #080b14;
    --color-tgb18-bg: oklch(0.151 0.02 269.2);
    --color-tgb18-glow: #232a5a99;
    --color-tgb18-glow: oklch(0.307 0.086 274 / 0.6);
    --color-tgb18-card: #0f1422;
    --color-tgb18-card: oklch(0.194 0.03 268.6);
    --color-tgb18-head: #131929;
    --color-tgb18-head: oklch(0.216 0.033 267.9);
    --color-tgb18-ink: #eef1f8;
    --color-tgb18-ink: oklch(0.958 0.01 267.4);
    --color-tgb18-mut: #9aa4b8;
    --color-tgb18-mut: oklch(0.717 0.031 264.4);
    --color-tgb18-line: #222a3c;
    --color-tgb18-line: oklch(0.286 0.035 265.7);
    --color-tgb18-chip: #1a2133;
    --color-tgb18-chip: oklch(0.25 0.036 267.5);
  }
}

.tgb-18[data-theme="dark"] {
  --color-tgb18-bg: #080b14;
  --color-tgb18-bg: oklch(0.151 0.02 269.2);
  --color-tgb18-glow: #232a5a99;
  --color-tgb18-glow: oklch(0.307 0.086 274 / 0.6);
  --color-tgb18-card: #0f1422;
  --color-tgb18-card: oklch(0.194 0.03 268.6);
  --color-tgb18-head: #131929;
  --color-tgb18-head: oklch(0.216 0.033 267.9);
  --color-tgb18-ink: #eef1f8;
  --color-tgb18-ink: oklch(0.958 0.01 267.4);
  --color-tgb18-mut: #9aa4b8;
  --color-tgb18-mut: oklch(0.717 0.031 264.4);
  --color-tgb18-line: #222a3c;
  --color-tgb18-line: oklch(0.286 0.035 265.7);
  --color-tgb18-chip: #1a2133;
  --color-tgb18-chip: oklch(0.25 0.036 267.5);
}
```
