---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-pulse-animation-button-with-breathing-gradient/"
title: "Tailwind CSS Pulse Animation Button with Breathing Gradient"
section: "components"
category: "tailwind-css-gradient-buttons"
category_name: "Tailwind CSS Gradient Buttons"
description: "A mindfulness-app CTA that breathes on a five-second cycle: the pill inhales to scale 1.045, its teal&rarr;indigo&rarr;orchid gradient drifts across an…"
has_js: "false"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS Pulse Animation Button with Breathing Gradient
Source: https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-pulse-animation-button-with-breathing-gradient/

A mindfulness-app CTA that breathes on a five-second cycle: the pill inhales to scale 1.045, its teal&rarr;indigo&rarr;orchid gradient drifts across an oversized background, the coloured shadow swells and settles &mdash; and an Inhale / Exhale cue underneath runs on the same clock. Hover or keyboard focus holds the breath with [animation-play-state:paused]. Zero JavaScript.
## HTML
```html
<section class="tgb-03 w-full min-h-svh grid place-items-center bg-tgb03-bg bg-[radial-gradient(60%_70%_at_15%_0%,var(--color-tgb03-glow),transparent_60%),radial-gradient(60%_70%_at_100%_100%,var(--color-tgb03-glow2),transparent_60%)] px-5 py-14 font-tgb03-sans text-tgb03-ink antialiased" aria-label="Tailwind CSS pulse animation button with breathing gradient demo">
  <article class="w-full max-w-[27rem] overflow-hidden rounded-[28px] bg-tgb03-card text-center shadow-tgb03-card ring-1 ring-tgb03-line">
    <div class="px-6 pt-8 pb-7 sm:px-9">
      <p class="inline-flex items-center gap-2 text-[11.5px] font-bold tracking-[0.16em] text-tgb03-acc-ink uppercase"><span aria-hidden="true" class="size-2 rounded-full bg-tgb03-a animate-tgb03-dot motion-reduce:animate-none"></span>Evening wind-down</p>
      <h2 class="mt-3 font-tgb03-serif text-[clamp(28px,5vw,34px)] leading-[1.08] font-semibold tracking-[-0.02em] text-balance">Interfaces that breathe</h2>
      <p class="mx-auto mt-3 max-w-[22rem] text-[14.5px] leading-relaxed text-tgb03-mut text-pretty">Box breathing, four counts each way. Ten quiet minutes before you close the laptop.</p>
      <ul class="mt-5 flex flex-wrap justify-center gap-2 text-[12.5px] font-medium" aria-label="Session details">
        <li class="rounded-full bg-tgb03-sub px-3 py-1 tabular-nums ring-1 ring-tgb03-line">10 min</li>
        <li class="rounded-full bg-tgb03-sub px-3 py-1 ring-1 ring-tgb03-line">Box breathing</li>
        <li class="rounded-full bg-tgb03-sub px-3 py-1 ring-1 ring-tgb03-line">Guided audio</li>
      </ul>
      <div class="group/breath mt-9 grid justify-items-center gap-4">
        <button type="button" aria-describedby="tgb-03-hint" class="inline-flex min-h-13 w-full max-w-[17.5rem] items-center justify-center gap-2.5 rounded-full bg-linear-135 from-tgb03-a via-tgb03-b via-55% to-tgb03-c bg-[length:200%_200%] px-7 text-[15.5px] font-bold whitespace-nowrap text-white shadow-tgb03-btn animate-tgb03-breathe hover:[animation-play-state:paused] focus-visible:[animation-play-state:paused] focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-tgb03-ring motion-reduce:animate-none"><svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false"><path d="M6.5 4.8v10.4a.6.6 0 0 0 .92.5l8.1-5.2a.6.6 0 0 0 0-1L7.42 4.3a.6.6 0 0 0-.92.5Z" fill="currentColor"/></svg>Start your practice</button>
        <p aria-hidden="true" class="relative h-5 w-28 text-[12px] font-bold tracking-[0.2em] text-tgb03-acc-ink uppercase">
          <span class="absolute inset-0 animate-tgb03-in group-has-[button:hover]/breath:[animation-play-state:paused] group-has-[button:focus-visible]/breath:[animation-play-state:paused] motion-reduce:animate-none">Inhale</span>
          <span class="absolute inset-0 opacity-0 animate-tgb03-out group-has-[button:hover]/breath:[animation-play-state:paused] group-has-[button:focus-visible]/breath:[animation-play-state:paused] motion-reduce:hidden motion-reduce:animate-none">Exhale</span>
        </p>
      </div>
    </div>
    <div class="flex flex-wrap items-center justify-between gap-x-4 gap-y-1.5 border-t border-tgb03-line bg-tgb03-sub px-6 py-4 max-sm:flex-col sm:px-9">
      <p class="flex items-center gap-2.5 text-[12.5px] text-tgb03-mut"><span class="font-semibold text-tgb03-ink tabular-nums">12-day streak</span><span aria-hidden="true" class="flex gap-1"><span class="size-2 rounded-full bg-tgb03-a"></span><span class="size-2 rounded-full bg-tgb03-a"></span><span class="size-2 rounded-full bg-tgb03-a"></span><span class="size-2 rounded-full bg-tgb03-a"></span><span class="size-2 rounded-full bg-tgb03-a"></span><span class="size-2 rounded-full bg-tgb03-line"></span><span class="size-2 rounded-full bg-tgb03-line"></span></span></p>
      <p id="tgb-03-hint" class="text-[12.5px] text-tgb03-mut">Hover or focus to hold the breath</p>
    </div>
  </article>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tgb03-bg: #f4f1ea;
  --color-tgb03-bg: oklch(0.959 0.01 87.5);
  --color-tgb03-glow: #b6ebdc80;
  --color-tgb03-glow: oklch(0.899 0.058 175.7 / 0.5);
  --color-tgb03-glow2: #f1c9f566;
  --color-tgb03-glow2: oklch(0.884 0.073 323.3 / 0.4);
  --color-tgb03-card: #fffdf9;
  --color-tgb03-card: oklch(0.994 0.006 84.6);
  --color-tgb03-sub: #f8f5ee;
  --color-tgb03-sub: oklch(0.971 0.01 87.5);
  --color-tgb03-ink: #1c2733;
  --color-tgb03-ink: oklch(0.268 0.027 251);
  --color-tgb03-mut: #556273;
  --color-tgb03-mut: oklch(0.492 0.032 255.2);
  --color-tgb03-line: #e6e0d4;
  --color-tgb03-line: oklch(0.908 0.017 84.6);
  --color-tgb03-a: #0f766e;
  --color-tgb03-a: oklch(0.511 0.086 186.4);
  --color-tgb03-b: #5048e5;
  --color-tgb03-b: oklch(0.514 0.228 277);
  --color-tgb03-c: #a21caf;
  --color-tgb03-c: oklch(0.518 0.226 323.9);
  --color-tgb03-acc-ink: #0f6b63;
  --color-tgb03-acc-ink: oklch(0.477 0.08 185.6);
  --color-tgb03-ring: #4338ca;
  --color-tgb03-ring: oklch(0.457 0.215 277);
  --font-tgb03-sans: 'Manrope', system-ui, sans-serif;
  --font-tgb03-serif: 'Fraunces', Georgia, serif;
  --shadow-tgb03-card: 0 1px 2px oklch(0.3 0.03 200 / 0.06), 0 30px 60px -30px oklch(0.3 0.05 200 / 0.3);
  --shadow-tgb03-btn: 0 14px 32px -12px oklch(0.5 0.2 275 / 0.45), inset 0 1px 0 oklch(1 0 0 / 0.25);
  --animate-tgb03-breathe: tgb03-breathe 5s cubic-bezier(0.45, 0, 0.55, 1) infinite;
  --animate-tgb03-in: tgb03-in 5s cubic-bezier(0.45, 0, 0.55, 1) infinite;
  --animate-tgb03-out: tgb03-out 5s cubic-bezier(0.45, 0, 0.55, 1) infinite;
  --animate-tgb03-dot: tgb03-dot 5s ease-in-out infinite;

  @keyframes tgb03-breathe {
    0%,
        100% {
      scale: 1;
      background-position: 0% 50%;
      filter: hue-rotate(0deg) saturate(1);
      box-shadow: 0 14px 32px -12px oklch(0.5 0.2 275 / 0.45), inset 0 1px 0 oklch(1 0 0 / 0.25);
    }

    50% {
      scale: 1.045;
      background-position: 100% 50%;
      filter: hue-rotate(24deg) saturate(1.08);
      box-shadow: 0 24px 48px -14px oklch(0.55 0.22 320 / 0.5), inset 0 1px 0 oklch(1 0 0 / 0.3);
    }
  }

  @keyframes tgb03-in {
    0%,
        42%,
        100% {
      opacity: 1;
      translate: 0 0;
    }

    50%,
        92% {
      opacity: 0;
      translate: 0 -4px;
    }
  }

  @keyframes tgb03-out {
    0%,
        42%,
        100% {
      opacity: 0;
      translate: 0 4px;
    }

    50%,
        92% {
      opacity: 1;
      translate: 0 0;
    }
  }

  @keyframes tgb03-dot {
    0%,
        100% {
      scale: 1;
      opacity: 0.75;
    }

    50% {
      scale: 1.4;
      opacity: 1;
    }
  }
}
/* Root rule: the full-bleed contract, stated in CSS as well as in the markup's utilities, so the
   stage is sized before the browser build compiles. */

.tgb-03 {
  width: 100%;
  min-height: 100svh;
}
/* Dark palette: the same tokens re-pointed, so every utility (and every /opacity modifier) follows. */

@media (prefers-color-scheme: dark) {
  .tgb-03:not([data-theme="light"]) {
    --color-tgb03-bg: #0b1215;
    --color-tgb03-bg: oklch(0.176 0.012 226.1);
    --color-tgb03-glow: #0f4a4266;
    --color-tgb03-glow: oklch(0.37 0.06 181.8 / 0.4);
    --color-tgb03-glow2: #4a1d5244;
    --color-tgb03-glow2: oklch(0.322 0.103 321.4 / 0.27);
    --color-tgb03-card: #121b1f;
    --color-tgb03-card: oklch(0.215 0.015 227);
    --color-tgb03-sub: #0f171a;
    --color-tgb03-sub: oklch(0.198 0.013 222.9);
    --color-tgb03-ink: #edf3f1;
    --color-tgb03-ink: oklch(0.959 0.007 174.4);
    --color-tgb03-mut: #9fb0b2;
    --color-tgb03-mut: oklch(0.745 0.019 205.3);
    --color-tgb03-line: #263338;
    --color-tgb03-line: oklch(0.311 0.02 223.4);
    --color-tgb03-a: #0f766e;
    --color-tgb03-a: oklch(0.511 0.086 186.4);
    --color-tgb03-b: #5048e5;
    --color-tgb03-b: oklch(0.514 0.228 277);
    --color-tgb03-c: #a21caf;
    --color-tgb03-c: oklch(0.518 0.226 323.9);
    --color-tgb03-acc-ink: #5eead4;
    --color-tgb03-acc-ink: oklch(0.855 0.125 181.1);
    --color-tgb03-ring: #a5b4fc;
    --color-tgb03-ring: oklch(0.785 0.104 274.7);
  }
}

.tgb-03[data-theme="dark"] {
  --color-tgb03-bg: #0b1215;
  --color-tgb03-bg: oklch(0.176 0.012 226.1);
  --color-tgb03-glow: #0f4a4266;
  --color-tgb03-glow: oklch(0.37 0.06 181.8 / 0.4);
  --color-tgb03-glow2: #4a1d5244;
  --color-tgb03-glow2: oklch(0.322 0.103 321.4 / 0.27);
  --color-tgb03-card: #121b1f;
  --color-tgb03-card: oklch(0.215 0.015 227);
  --color-tgb03-sub: #0f171a;
  --color-tgb03-sub: oklch(0.198 0.013 222.9);
  --color-tgb03-ink: #edf3f1;
  --color-tgb03-ink: oklch(0.959 0.007 174.4);
  --color-tgb03-mut: #9fb0b2;
  --color-tgb03-mut: oklch(0.745 0.019 205.3);
  --color-tgb03-line: #263338;
  --color-tgb03-line: oklch(0.311 0.02 223.4);
  --color-tgb03-a: #0f766e;
  --color-tgb03-a: oklch(0.511 0.086 186.4);
  --color-tgb03-b: #5048e5;
  --color-tgb03-b: oklch(0.514 0.228 277);
  --color-tgb03-c: #a21caf;
  --color-tgb03-c: oklch(0.518 0.226 323.9);
  --color-tgb03-acc-ink: #5eead4;
  --color-tgb03-acc-ink: oklch(0.855 0.125 181.1);
  --color-tgb03-ring: #a5b4fc;
  --color-tgb03-ring: oklch(0.785 0.104 274.7);
}
```
