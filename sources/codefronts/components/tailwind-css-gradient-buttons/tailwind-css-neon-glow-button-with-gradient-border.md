---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-neon-glow-button-with-gradient-border/"
title: "Tailwind CSS Neon Glow Button with Gradient Border"
section: "components"
category: "tailwind-css-gradient-buttons"
category_name: "Tailwind CSS Gradient Buttons"
description: "A late-night arcade Insert Coin button drawn as a neon tube: a magenta&rarr;cyan gradient border via the padding-box/border-box trick, a glowing monospaced…"
has_js: "false"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS Neon Glow Button with Gradient Border
Source: https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-neon-glow-button-with-gradient-border/

A late-night arcade Insert Coin button drawn as a neon tube: a magenta&rarr;cyan gradient border via the padding-box/border-box trick, a glowing monospaced label, and two blurred copies of the gradient &mdash; a tight halo and a wide ambient wash &mdash; breathing half a cycle apart so the light reads as live gas, not a fade loop.
## HTML
```html
<section class="tgb-11 isolate w-full min-h-svh grid place-items-center bg-tgb11-bg bg-[radial-gradient(90%_80%_at_50%_45%,transparent_40%,var(--color-tgb11-vignette)),linear-gradient(var(--color-tgb11-grid)_1px,transparent_1px),linear-gradient(90deg,var(--color-tgb11-grid2)_1px,transparent_1px)] bg-[length:100%_100%,34px_34px,34px_34px] bg-center px-4 py-14 font-tgb11-sans text-tgb11-ink antialiased" aria-label="Tailwind CSS neon glow button with gradient border demo">
  <div class="grid w-full max-w-[26rem] justify-items-center gap-10 text-center">
    <p class="font-tgb11-mono text-[13px] tracking-[0.3em] text-tgb11-mut uppercase">Night Arcade <b class="font-normal text-tgb11-sign [text-shadow:0_0_8px_color-mix(in_oklab,var(--color-tgb11-c)_70%,transparent),0_0_22px_color-mix(in_oklab,var(--color-tgb11-c)_40%,transparent)]">// open till 4am</b></p>
    <div class="group relative isolate transition-transform duration-250 ease-out hover:-translate-y-0.5 has-focus-visible:[--tgb11-hi:1] has-focus-visible:[--tgb11-lo:0.6] hover:[--tgb11-hi:1] hover:[--tgb11-lo:0.6] motion-reduce:transition-none motion-reduce:hover:translate-y-0">
      <span aria-hidden="true" class="pointer-events-none absolute -inset-0.5 -z-10 rounded-[20px] bg-linear-100 from-tgb11-b to-tgb11-c opacity-70 blur-[14px] animate-tgb11-breathe group-hover:[animation-duration:1.1s] group-has-focus-visible:[animation-duration:1.1s] motion-reduce:animate-none motion-reduce:opacity-60"></span>
      <span aria-hidden="true" class="pointer-events-none absolute -inset-x-4 -inset-y-3 -z-10 rounded-[28px] bg-linear-100 from-tgb11-b to-tgb11-c opacity-40 blur-[40px] animate-tgb11-breathe [animation-delay:-1.3s] group-hover:[animation-duration:1.1s] group-has-focus-visible:[animation-duration:1.1s] motion-reduce:animate-none motion-reduce:opacity-45"></span>
      <button type="button" class="relative min-h-16 rounded-[18px] border-2 shadow-[0_0_18px_-2px_color-mix(in_oklab,var(--color-tgb11-b)_55%,transparent),inset_0_0_14px_color-mix(in_oklab,var(--color-tgb11-b)_22%,transparent)] border-transparent px-10 font-tgb11-mono text-[19px] tracking-[0.24em] text-tgb11-tube-ink uppercase [background:linear-gradient(var(--color-tgb11-tube),var(--color-tgb11-tube))_padding-box,linear-gradient(100deg,var(--color-tgb11-b),var(--color-tgb11-c))_border-box] [text-shadow:0_0_10px_color-mix(in_oklab,var(--color-tgb11-a)_90%,transparent),0_0_30px_color-mix(in_oklab,var(--color-tgb11-b)_55%,transparent)] transition-[letter-spacing,scale] duration-300 ease-out hover:tracking-[0.34em] focus-visible:tracking-[0.34em] focus-visible:outline-3 focus-visible:outline-offset-6 focus-visible:outline-tgb11-ring active:scale-[.97] motion-reduce:transition-none motion-reduce:hover:tracking-[0.24em] sm:px-13">Insert Coin</button>
    </div>
    <dl class="grid w-full grid-cols-3 divide-x divide-tgb11-line rounded-2xl bg-tgb11-panel py-3.5 shadow-tgb11-panel ring-1 ring-tgb11-line backdrop-blur-sm">
      <div class="px-2"><dt class="font-tgb11-mono text-[11px] tracking-[0.18em] text-tgb11-mut uppercase">Credits</dt><dd class="mt-1 text-[20px] font-bold text-tgb11-score tabular-nums">03</dd></div>
      <div class="px-2"><dt class="font-tgb11-mono text-[11px] tracking-[0.18em] text-tgb11-mut uppercase">Hi-score</dt><dd class="mt-1 text-[20px] font-bold tabular-nums">128,540</dd></div>
      <div class="px-2"><dt class="font-tgb11-mono text-[11px] tracking-[0.18em] text-tgb11-mut uppercase">Player</dt><dd class="mt-1 text-[20px] font-bold tabular-nums">1P</dd></div>
    </dl>
    <p class="text-[13px] text-tgb11-mut text-balance">Two blurred copies of the border gradient breathe half a cycle apart. Hover or Tab to charge the tube.</p>
  </div>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tgb11-bg: #f6f2fc;
  --color-tgb11-bg: oklch(0.967 0.014 304.1);
  --color-tgb11-grid: #c026d31a;
  --color-tgb11-grid: oklch(0.591 0.257 322.9 / 0.1);
  --color-tgb11-grid2: #0891b21a;
  --color-tgb11-grid2: oklch(0.609 0.111 221.7 / 0.1);
  --color-tgb11-vignette: #ffffff00;
  --color-tgb11-vignette: oklch(1 0 0 / 0);
  --color-tgb11-panel: #fffffff2;
  --color-tgb11-panel: oklch(1 0 0 / 0.95);
  --color-tgb11-ink: #241533;
  --color-tgb11-ink: oklch(0.232 0.059 305.4);
  --color-tgb11-mut: #5f4b73;
  --color-tgb11-mut: oklch(0.45 0.068 306.7);
  --color-tgb11-line: #e4d6f0;
  --color-tgb11-line: oklch(0.895 0.038 309.6);
  --color-tgb11-sign: #0e7490;
  --color-tgb11-sign: oklch(0.52 0.094 223.1);
  --color-tgb11-score: #a21caf;
  --color-tgb11-score: oklch(0.518 0.226 323.9);
  --color-tgb11-a: #f0abfc;
  --color-tgb11-a: oklch(0.833 0.132 321.4);
  --color-tgb11-b: #e879f9;
  --color-tgb11-b: oklch(0.748 0.207 322.2);
  --color-tgb11-c: #22d3ee;
  --color-tgb11-c: oklch(0.797 0.134 211.5);
  --color-tgb11-tube: #140a22;
  --color-tgb11-tube: oklch(0.174 0.049 300.6);
  --color-tgb11-tube-ink: #fbe7ff;
  --color-tgb11-tube-ink: oklch(0.951 0.038 320.6);
  --color-tgb11-ring: #0891b2;
  --color-tgb11-ring: oklch(0.609 0.111 221.7);
  --font-tgb11-sans: 'Chakra Petch', ui-sans-serif, system-ui, sans-serif;
  --font-tgb11-mono: 'Share Tech Mono', ui-monospace, monospace;
  --shadow-tgb11-panel: 0 1px 2px oklch(0.25 0.06 310 / 0.06), 0 24px 50px -28px oklch(0.4 0.15 315 / 0.35);
  --animate-tgb11-breathe: tgb11-breathe 2.6s ease-in-out infinite;

  @keyframes tgb11-breathe {
    0%,
        100% {
      opacity: var(--tgb11-lo, 0.45);
      scale: 0.99;
    }

    50% {
      opacity: var(--tgb11-hi, 0.9);
      scale: 1.02;
    }
  }
}
/* Root rule: the full-bleed contract. */

.tgb-11 {
  width: 100%;
  min-height: 100svh;
}
/* Dark palette: the arcade after hours; the tube stays, the room goes black-violet. */

@media (prefers-color-scheme: dark) {
  .tgb-11:not([data-theme="light"]) {
    --color-tgb11-bg: #0b0414;
    --color-tgb11-bg: oklch(0.132 0.039 304.2);
    --color-tgb11-bg: oklch(0.132 0.039 304.2);
    --color-tgb11-grid: #e879f90f;
    --color-tgb11-grid: oklch(0.748 0.207 322.2 / 0.06);
    --color-tgb11-grid: oklch(0.748 0.207 322.2 / 0.06);
    --color-tgb11-grid2: #22d3ee0f;
    --color-tgb11-grid2: oklch(0.797 0.134 211.5 / 0.06);
    --color-tgb11-grid2: oklch(0.797 0.134 211.5 / 0.06);
    --color-tgb11-vignette: #00000099;
    --color-tgb11-vignette: oklch(0 0 0 / 0.6);
    --color-tgb11-vignette: oklch(0 0 0 / 0.6);
    --color-tgb11-panel: #13081fcc;
    --color-tgb11-panel: oklch(0.165 0.048 303.8 / 0.8);
    --color-tgb11-panel: oklch(0.165 0.048 303.8 / 0.8);
    --color-tgb11-ink: #f5e8ff;
    --color-tgb11-ink: oklch(0.948 0.034 310.7);
    --color-tgb11-ink: oklch(0.948 0.034 310.7);
    --color-tgb11-mut: #a58fba;
    --color-tgb11-mut: oklch(0.685 0.067 307.9);
    --color-tgb11-mut: oklch(0.685 0.067 307.9);
    --color-tgb11-line: #2e1a42;
    --color-tgb11-line: oklch(0.266 0.075 305);
    --color-tgb11-line: oklch(0.266 0.075 305);
    --color-tgb11-sign: #67e8f9;
    --color-tgb11-sign: oklch(0.865 0.115 207.1);
    --color-tgb11-sign: oklch(0.865 0.115 207.1);
    --color-tgb11-score: #f0abfc;
    --color-tgb11-score: oklch(0.833 0.132 321.4);
    --color-tgb11-score: oklch(0.833 0.132 321.4);
    --color-tgb11-tube: #0d0517;
    --color-tgb11-tube: oklch(0.141 0.041 303.5);
    --color-tgb11-tube: oklch(0.141 0.041 303.5);
    --color-tgb11-ring: #67e8f9;
    --color-tgb11-ring: oklch(0.865 0.115 207.1);
    --color-tgb11-ring: oklch(0.865 0.115 207.1);
  }
}

.tgb-11[data-theme="dark"] {
  --color-tgb11-bg: #0b0414;
  --color-tgb11-bg: oklch(0.132 0.039 304.2);
  --color-tgb11-bg: oklch(0.132 0.039 304.2);
  --color-tgb11-grid: #e879f90f;
  --color-tgb11-grid: oklch(0.748 0.207 322.2 / 0.06);
  --color-tgb11-grid: oklch(0.748 0.207 322.2 / 0.06);
  --color-tgb11-grid2: #22d3ee0f;
  --color-tgb11-grid2: oklch(0.797 0.134 211.5 / 0.06);
  --color-tgb11-grid2: oklch(0.797 0.134 211.5 / 0.06);
  --color-tgb11-vignette: #00000099;
  --color-tgb11-vignette: oklch(0 0 0 / 0.6);
  --color-tgb11-vignette: oklch(0 0 0 / 0.6);
  --color-tgb11-panel: #13081fcc;
  --color-tgb11-panel: oklch(0.165 0.048 303.8 / 0.8);
  --color-tgb11-panel: oklch(0.165 0.048 303.8 / 0.8);
  --color-tgb11-ink: #f5e8ff;
  --color-tgb11-ink: oklch(0.948 0.034 310.7);
  --color-tgb11-ink: oklch(0.948 0.034 310.7);
  --color-tgb11-mut: #a58fba;
  --color-tgb11-mut: oklch(0.685 0.067 307.9);
  --color-tgb11-mut: oklch(0.685 0.067 307.9);
  --color-tgb11-line: #2e1a42;
  --color-tgb11-line: oklch(0.266 0.075 305);
  --color-tgb11-line: oklch(0.266 0.075 305);
  --color-tgb11-sign: #67e8f9;
  --color-tgb11-sign: oklch(0.865 0.115 207.1);
  --color-tgb11-sign: oklch(0.865 0.115 207.1);
  --color-tgb11-score: #f0abfc;
  --color-tgb11-score: oklch(0.833 0.132 321.4);
  --color-tgb11-score: oklch(0.833 0.132 321.4);
  --color-tgb11-tube: #0d0517;
  --color-tgb11-tube: oklch(0.141 0.041 303.5);
  --color-tgb11-tube: oklch(0.141 0.041 303.5);
  --color-tgb11-ring: #67e8f9;
  --color-tgb11-ring: oklch(0.865 0.115 207.1);
  --color-tgb11-ring: oklch(0.865 0.115 207.1);
}
```
