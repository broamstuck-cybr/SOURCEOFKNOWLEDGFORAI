---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-profile-cards/tailwind-css-3d-flip-profile-card-on-hover-with-bio-back-face/"
title: "Tailwind CSS 3D Flip Profile Card on Hover with Bio Back Face"
section: "components"
category: "tailwind-css-profile-cards"
category_name: "Tailwind CSS Profile Cards"
description: "A profile card that turns over in 3D to reveal a quote, links and stats on its back face &mdash; built from v4's native 3D utilities: perspective-[1400px],…"
has_js: "false"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS 3D Flip Profile Card on Hover with Bio Back Face
Source: https://codefronts.com/components/tailwind-css-profile-cards/tailwind-css-3d-flip-profile-card-on-hover-with-bio-back-face/

A profile card that turns over in 3D to reveal a quote, links and stats on its back face &mdash; built from v4's native 3D utilities: perspective-[1400px], transform-3d, backface-hidden and rotate-y-180. Hover flips it on mouse devices, a hidden checkbox flips it on tap or Space, and tabbing into the back's links flips it automatically, so the hidden face is never unreachable.
## HTML
```html
<section class="tpc-03 w-full min-h-svh grid place-items-center bg-tpc03-bg bg-[radial-gradient(60%_50%_at_50%_20%,var(--color-tpc03-glow),transparent_70%)] px-4 py-14 font-tpc03-sans antialiased" aria-label="Tailwind CSS 3D flip profile card demo">
  <div class="grid w-full justify-items-center gap-6">
    <div class="group/flip relative h-[25.5rem] w-full max-w-[20rem] perspective-[1400px]">
      <input id="tpc-03-flip" type="checkbox" class="peer sr-only" aria-label="Show the back of Elena Vasquez's card">
      <div class="relative size-full transition-transform duration-900 ease-[cubic-bezier(.2,.8,.2,1)] transform-3d group-hover/flip:rotate-y-180 group-has-[[data-back]:focus-within]/flip:rotate-y-180 peer-checked:rotate-y-180 motion-reduce:transition-none">
        <article aria-labelledby="tpc-03-name" class="absolute inset-0 flex flex-col items-center justify-center gap-4 overflow-hidden rounded-[28px] bg-linear-to-b from-tpc03-front1 to-tpc03-front2 p-7 text-center text-tpc03-front-ink shadow-tpc03-card ring-1 ring-tpc03-line backface-hidden">
          <span aria-hidden="true" class="pointer-events-none absolute -top-24 left-1/2 size-64 -translate-x-1/2 rounded-full bg-tpc03-r4/20 blur-3xl"></span>
          <div class="relative size-28">
            <span aria-hidden="true" class="absolute inset-0 rounded-full bg-[conic-gradient(from_0deg,var(--color-tpc03-r1),var(--color-tpc03-r2),var(--color-tpc03-r3),var(--color-tpc03-r4),var(--color-tpc03-r1))] animate-tpc03-spin motion-reduce:animate-none"></span>
            <span aria-hidden="true" class="absolute inset-1 grid place-items-center rounded-full bg-tpc03-front1 font-tpc03-serif text-[2rem] font-semibold tracking-[-0.01em]">EV</span>
            <span aria-hidden="true" class="absolute right-1.5 bottom-1.5 size-4 rounded-full bg-tpc03-r3 ring-[3px] ring-tpc03-front1"></span>
          </div>
          <div>
            <h2 id="tpc-03-name" class="font-tpc03-serif text-[1.75rem] leading-tight font-semibold tracking-[-0.015em]">Elena Vasquez</h2>
            <p class="mt-1 text-[14px] text-tpc03-front-mut">Motion Designer · Mexico City</p>
          </div>
          <ul class="flex flex-wrap justify-center gap-1.5" aria-label="Tools">
            <li class="rounded-full bg-tpc03-chip/10 px-2.5 py-1 text-[12px] font-semibold text-tpc03-chip-ink ring-1 ring-tpc03-chip/20 ring-inset">After Effects</li>
            <li class="rounded-full bg-tpc03-chip/10 px-2.5 py-1 text-[12px] font-semibold text-tpc03-chip-ink ring-1 ring-tpc03-chip/20 ring-inset">Rive</li>
            <li class="rounded-full bg-tpc03-chip/10 px-2.5 py-1 text-[12px] font-semibold text-tpc03-chip-ink ring-1 ring-tpc03-chip/20 ring-inset">Lottie</li>
          </ul>
          <label for="tpc-03-flip" class="mt-2 inline-flex min-h-11 cursor-pointer items-center gap-2 rounded-full px-4 text-[12px] font-semibold tracking-[0.12em] text-tpc03-front-mut uppercase ring-1 ring-tpc03-line transition-colors duration-200 hover:bg-tpc03-chip/8 hover:text-tpc03-front-ink group-has-[#tpc-03-flip:focus-visible]/flip:outline-2 group-has-[#tpc-03-flip:focus-visible]/flip:outline-offset-2 group-has-[#tpc-03-flip:focus-visible]/flip:outline-tpc03-ring motion-reduce:transition-none"><svg viewBox="0 0 20 20" width="15" height="15" aria-hidden="true" focusable="false"><path d="M15.5 8.5A6 6 0 0 0 4.7 6.2M4.5 3v3.5H8M4.5 11.5a6 6 0 0 0 10.8 2.3M15.5 17v-3.5H12" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>Hover or tap to flip</label>
        </article>
        <div data-back class="absolute inset-0 flex rotate-y-180 flex-col justify-center gap-5 overflow-hidden rounded-[28px] bg-linear-to-br from-tpc03-back1 to-tpc03-back2 p-7 text-tpc03-back-ink shadow-tpc03-card ring-1 ring-white/10 backface-hidden">
          <span aria-hidden="true" class="pointer-events-none absolute -top-20 -right-20 size-56 rounded-full bg-tpc03-mint/15 blur-3xl"></span>
          <blockquote class="relative">
            <p class="font-tpc03-serif text-[1.3rem] leading-snug italic text-balance">&ldquo;Motion is meaning. Every ease curve is a decision.&rdquo;</p>
            <footer class="mt-2 text-[12.5px] text-tpc03-back-mut">Elena, on her process</footer>
          </blockquote>
          <ul class="relative grid gap-2" aria-label="Elena Vasquez's links">
            <li><a href="#" class="flex min-h-11 items-center justify-between rounded-xl bg-white/8 px-4 text-[14px] font-semibold ring-1 ring-white/12 transition-[background-color,translate] duration-200 ring-inset hover:translate-x-1 hover:bg-white/15 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc03-mint motion-reduce:transition-none motion-reduce:hover:translate-x-0">Portfolio<svg viewBox="0 0 20 20" width="15" height="15" aria-hidden="true" focusable="false"><path d="M7 13l6-6M8 7h5v5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg></a></li>
            <li><a href="#" class="flex min-h-11 items-center justify-between rounded-xl bg-white/8 px-4 text-[14px] font-semibold ring-1 ring-white/12 transition-[background-color,translate] duration-200 ring-inset hover:translate-x-1 hover:bg-white/15 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc03-mint motion-reduce:transition-none motion-reduce:hover:translate-x-0">Dribbble<svg viewBox="0 0 20 20" width="15" height="15" aria-hidden="true" focusable="false"><path d="M7 13l6-6M8 7h5v5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg></a></li>
            <li><a href="#" class="flex min-h-11 items-center justify-between rounded-xl bg-white/8 px-4 text-[14px] font-semibold ring-1 ring-white/12 transition-[background-color,translate] duration-200 ring-inset hover:translate-x-1 hover:bg-white/15 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc03-mint motion-reduce:transition-none motion-reduce:hover:translate-x-0">Email Elena<svg viewBox="0 0 20 20" width="15" height="15" aria-hidden="true" focusable="false"><path d="M7 13l6-6M8 7h5v5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg></a></li>
          </ul>
          <div class="relative flex items-center justify-between gap-3">
            <dl class="flex gap-5 text-[12.5px] text-tpc03-back-mut">
              <div class="flex flex-col-reverse"><dt>years</dt><dd class="text-[1.1rem] font-bold text-tpc03-mint tabular-nums">7</dd></div>
              <div class="flex flex-col-reverse"><dt>shots</dt><dd class="text-[1.1rem] font-bold text-tpc03-mint tabular-nums">210</dd></div>
              <div class="flex flex-col-reverse"><dt>clients</dt><dd class="text-[1.1rem] font-bold text-tpc03-mint tabular-nums">38</dd></div>
            </dl>
            <label for="tpc-03-flip" class="inline-flex min-h-11 cursor-pointer items-center gap-1.5 rounded-full px-3 text-[12.5px] font-semibold text-tpc03-back-ink ring-1 ring-white/20 transition-colors duration-200 hover:bg-white/10 group-has-[#tpc-03-flip:focus-visible]/flip:outline-2 group-has-[#tpc-03-flip:focus-visible]/flip:outline-offset-2 group-has-[#tpc-03-flip:focus-visible]/flip:outline-tpc03-mint motion-reduce:transition-none"><svg viewBox="0 0 20 20" width="14" height="14" aria-hidden="true" focusable="false"><path d="M8 6 4 10l4 4M4.5 10H16" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>Flip back</label>
          </div>
        </div>
      </div>
    </div>
    <p class="max-w-[20rem] text-center text-[13px] text-tpc03-front-mut text-balance">Hover with a mouse, tap on touch, or press <kbd class="rounded-md bg-tpc03-front1 px-1.5 py-0.5 font-sans text-[12px] font-semibold text-tpc03-front-ink ring-1 ring-tpc03-line">Space</kbd> on the focused toggle.</p>
  </div>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tpc03-bg: #f6f1f6;
  --color-tpc03-bg: oklch(0.963 0.008 325.6);
  --color-tpc03-glow: #e9d5ffcc;
  --color-tpc03-glow: oklch(0.902 0.06 306.7 / 0.8);
  --color-tpc03-front1: #ffffff;
  --color-tpc03-front1: oklch(1 0 0);
  --color-tpc03-front2: #f2eafe;
  --color-tpc03-front2: oklch(0.949 0.028 303.9);
  --color-tpc03-front-ink: #23153a;
  --color-tpc03-front-ink: oklch(0.236 0.069 298.4);
  --color-tpc03-front-mut: #5e5073;
  --color-tpc03-front-mut: oklch(0.459 0.058 302.5);
  --color-tpc03-line: #e3d6f2;
  --color-tpc03-line: oklch(0.895 0.04 306.5);
  --color-tpc03-chip: #7c3aed;
  --color-tpc03-chip: oklch(0.541 0.247 293);
  --color-tpc03-chip-ink: #5b21b6;
  --color-tpc03-chip-ink: oklch(0.432 0.211 292.8);
  --color-tpc03-back1: #0c4a4a;
  --color-tpc03-back1: oklch(0.373 0.059 194.9);
  --color-tpc03-back2: #12665f;
  --color-tpc03-back2: oklch(0.462 0.076 186.3);
  --color-tpc03-back-ink: #effffa;
  --color-tpc03-back-ink: oklch(0.987 0.018 175.3);
  --color-tpc03-back-mut: #b4e4da;
  --color-tpc03-back-mut: oklch(0.882 0.051 180.9);
  --color-tpc03-mint: #6dffd9;
  --color-tpc03-mint: oklch(0.91 0.137 173.2);
  --color-tpc03-r1: #ff5c8a;
  --color-tpc03-r1: oklch(0.701 0.2 6.6);
  --color-tpc03-r2: #ffbe5c;
  --color-tpc03-r2: oklch(0.843 0.136 75.2);
  --color-tpc03-r3: #3fe0bd;
  --color-tpc03-r3: oklch(0.817 0.14 174.5);
  --color-tpc03-r4: #8a5cff;
  --color-tpc03-r4: oklch(0.611 0.229 291);
  --color-tpc03-ring: #7c3aed;
  --color-tpc03-ring: oklch(0.541 0.247 293);
  --color-tpc03-shade: #3b1a6a40;
  --color-tpc03-shade: oklch(0.316 0.131 297.1 / 0.25);
  --font-tpc03-serif: 'Fraunces', Georgia, serif;
  --font-tpc03-sans: 'Manrope', system-ui, sans-serif;
  --shadow-tpc03-card: 0 1px 2px var(--color-tpc03-shade), 0 34px 70px -30px var(--color-tpc03-shade);
  --animate-tpc03-spin: tpc03-spin 7s linear infinite;

  @keyframes tpc03-spin {
    to {
      rotate: 360deg;
    }
  }
}

.tpc-03 {
  width: 100%;
  min-height: 100svh;
}

@media (prefers-color-scheme: dark) {
  .tpc-03:not([data-theme="light"]) {
    --color-tpc03-bg: #0a0712;
    --color-tpc03-bg: oklch(0.14 0.025 296.6);
    --color-tpc03-glow: #3b1a6a99;
    --color-tpc03-glow: oklch(0.316 0.131 297.1 / 0.6);
    --color-tpc03-front1: #1d1233;
    --color-tpc03-front1: oklch(0.217 0.063 296.1);
    --color-tpc03-front2: #3a1d6e;
    --color-tpc03-front2: oklch(0.322 0.132 294.2);
    --color-tpc03-front-ink: #f6f0ff;
    --color-tpc03-front-ink: oklch(0.964 0.021 304);
    --color-tpc03-front-mut: #c6b8de;
    --color-tpc03-front-mut: oklch(0.806 0.055 302);
    --color-tpc03-line: #ffffff1f;
    --color-tpc03-line: oklch(1 0 0 / 0.12);
    --color-tpc03-chip: #c4a3ff;
    --color-tpc03-chip: oklch(0.779 0.132 299.9);
    --color-tpc03-chip-ink: #dccbff;
    --color-tpc03-chip-ink: oklch(0.873 0.073 299.8);
    --color-tpc03-back1: #08262a;
    --color-tpc03-back1: oklch(0.249 0.035 207.5);
    --color-tpc03-back2: #0f4d4d;
    --color-tpc03-back2: oklch(0.383 0.06 195);
    --color-tpc03-ring: #c9b0ff;
    --color-tpc03-ring: oklch(0.807 0.112 298.4);
    --color-tpc03-shade: #000000c2;
    --color-tpc03-shade: oklch(0 0 0 / 0.76);
  }
}

.tpc-03[data-theme="dark"] {
  --color-tpc03-bg: #0a0712;
  --color-tpc03-bg: oklch(0.14 0.025 296.6);
  --color-tpc03-glow: #3b1a6a99;
  --color-tpc03-glow: oklch(0.316 0.131 297.1 / 0.6);
  --color-tpc03-front1: #1d1233;
  --color-tpc03-front1: oklch(0.217 0.063 296.1);
  --color-tpc03-front2: #3a1d6e;
  --color-tpc03-front2: oklch(0.322 0.132 294.2);
  --color-tpc03-front-ink: #f6f0ff;
  --color-tpc03-front-ink: oklch(0.964 0.021 304);
  --color-tpc03-front-mut: #c6b8de;
  --color-tpc03-front-mut: oklch(0.806 0.055 302);
  --color-tpc03-line: #ffffff1f;
  --color-tpc03-line: oklch(1 0 0 / 0.12);
  --color-tpc03-chip: #c4a3ff;
  --color-tpc03-chip: oklch(0.779 0.132 299.9);
  --color-tpc03-chip-ink: #dccbff;
  --color-tpc03-chip-ink: oklch(0.873 0.073 299.8);
  --color-tpc03-back1: #08262a;
  --color-tpc03-back1: oklch(0.249 0.035 207.5);
  --color-tpc03-back2: #0f4d4d;
  --color-tpc03-back2: oklch(0.383 0.06 195);
  --color-tpc03-ring: #c9b0ff;
  --color-tpc03-ring: oklch(0.807 0.112 298.4);
  --color-tpc03-shade: #000000c2;
  --color-tpc03-shade: oklch(0 0 0 / 0.76);
}
```
