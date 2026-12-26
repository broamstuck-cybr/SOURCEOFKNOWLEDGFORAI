---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-profile-cards/tailwind-css-glassmorphism-profile-card-with-frosted-glass-blur/"
title: "Tailwind CSS Glassmorphism Profile Card with Frosted Glass Blur"
section: "components"
category: "tailwind-css-profile-cards"
category_name: "Tailwind CSS Profile Cards"
description: "A frosted-glass profile card floating over drifting colour orbs: backdrop-blur-lg backdrop-saturate-150 on a translucent panel, a 1px light-catching gradient…"
has_js: "false"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS Glassmorphism Profile Card with Frosted Glass Blur
Source: https://codefronts.com/components/tailwind-css-profile-cards/tailwind-css-glassmorphism-profile-card-with-frosted-glass-blur/

A frosted-glass profile card floating over drifting colour orbs: backdrop-blur-lg backdrop-saturate-150 on a translucent panel, a 1px light-catching gradient rim, an SVG grain layer minted as a custom @utility, and a zero-JS Save star built from a hidden checkbox and peer-checked:. Pastel daylight glass in light mode, deep-space glass in dark.
## HTML
```html
<section class="tpc-02 relative isolate w-full min-h-svh grid place-items-center overflow-hidden bg-tpc02-bg bg-[radial-gradient(40rem_28rem_at_12%_8%,var(--color-tpc02-orb1),transparent_62%),radial-gradient(36rem_30rem_at_92%_92%,var(--color-tpc02-orb2),transparent_62%),radial-gradient(26rem_22rem_at_88%_12%,var(--color-tpc02-orb3),transparent_62%)] px-4 py-16 font-tpc02-sans text-tpc02-ink antialiased" aria-label="Tailwind CSS glassmorphism profile card demo">
  <div class="relative w-full max-w-[22.5rem]">
    <span aria-hidden="true" class="pointer-events-none absolute -top-10 -right-16 size-60 rounded-full bg-[radial-gradient(circle,var(--color-tpc02-orb-hot),transparent_68%)] blur-xl animate-tpc02-float motion-reduce:animate-none"></span>
    <span aria-hidden="true" class="pointer-events-none absolute -bottom-10 -left-16 size-52 rounded-full bg-[radial-gradient(circle,var(--color-tpc02-orb-cool),transparent_68%)] blur-xl animate-tpc02-drift motion-reduce:animate-none"></span>
    <article aria-labelledby="tpc-02-name" class="relative rounded-[28px] bg-linear-to-br from-tpc02-rim1 via-tpc02-rim2 to-tpc02-rim1/30 p-px shadow-tpc02-card">
      <div class="relative overflow-hidden rounded-[27px] bg-tpc02-glass p-6 backdrop-blur-lg backdrop-saturate-150 sm:p-7">
        <span aria-hidden="true" class="tpc02-grain pointer-events-none absolute inset-0 opacity-40 mix-blend-overlay"></span>
        <span aria-hidden="true" class="pointer-events-none absolute inset-x-8 top-0 h-px bg-linear-to-r from-transparent via-white/80 to-transparent"></span>
        <div class="relative">
          <div class="flex items-start justify-between">
            <div aria-hidden="true" class="grid size-16 place-items-center rounded-[20px] bg-linear-to-br from-tpc02-av1 to-tpc02-av2 text-[1.35rem] font-bold tracking-[0.02em] text-white shadow-tpc02-av">NK</div>
            <span class="inline-flex items-center gap-1.5 rounded-lg bg-tpc02-chip px-2.5 py-1 font-tpc02-mono text-[10.5px] font-medium tracking-[0.16em] text-tpc02-ink ring-1 ring-tpc02-line ring-inset"><svg viewBox="0 0 16 16" width="11" height="11" aria-hidden="true" focusable="false" class="text-tpc02-spark"><path fill="currentColor" d="M8 1l1.6 4.4L14 7l-4.4 1.6L8 13l-1.6-4.4L2 7l4.4-1.6z"/></svg>PRO</span>
          </div>
          <h2 id="tpc-02-name" class="mt-5 flex items-center gap-1.5 text-[1.5rem] leading-tight font-semibold tracking-[-0.02em]">Noor Kapadia <svg viewBox="0 0 20 20" width="18" height="18" role="img" aria-label="Verified" class="shrink-0 text-tpc02-verify"><path fill="currentColor" d="M10 1.5l2.2 1.6 2.7-.1.8 2.6 2.2 1.6-.9 2.6.9 2.6-2.2 1.6-.8 2.6-2.7-.1L10 18.5l-2.2-1.6-2.7.1-.8-2.6-2.2-1.6.9-2.6-.9-2.6 2.2-1.6.8-2.6 2.7.1z"/><path d="M6.8 10.2l2.1 2.1 4.3-4.4" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></h2>
          <p class="mt-1 text-[14px] text-tpc02-mut">Frontend Architect · Berlin</p>
          <p class="mt-4 text-[14.5px] leading-relaxed text-tpc02-ink/90 text-pretty">Building spatial interfaces with the web platform. Obsessed with depth, light and the 8&nbsp;px grid.</p>
          <dl class="mt-5 grid grid-cols-3 divide-x divide-tpc02-line rounded-2xl bg-tpc02-chip py-3 ring-1 ring-tpc02-line ring-inset">
            <div class="flex flex-col-reverse items-center gap-0.5"><dt class="text-[11.5px] text-tpc02-mut">Followers</dt><dd class="text-[1.125rem] font-semibold tabular-nums">12.4k</dd></div>
            <div class="flex flex-col-reverse items-center gap-0.5"><dt class="text-[11.5px] text-tpc02-mut">Posts</dt><dd class="text-[1.125rem] font-semibold tabular-nums">340</dd></div>
            <div class="flex flex-col-reverse items-center gap-0.5"><dt class="text-[11.5px] text-tpc02-mut">Positive</dt><dd class="text-[1.125rem] font-semibold tabular-nums">98%</dd></div>
          </dl>
          <div class="mt-5 flex items-center gap-3">
            <div aria-hidden="true" class="flex -space-x-1.5">
              <span class="grid size-8 place-items-center rounded-full bg-linear-to-br from-[#f59e0b] to-[#ef4444] text-[9.5px] font-bold text-white ring-2 ring-tpc02-rim1">LM</span>
              <span class="grid size-8 place-items-center rounded-full bg-linear-to-br from-[#10b981] to-[#0e7490] text-[9.5px] font-bold text-white ring-2 ring-tpc02-rim1">KO</span>
              <span class="grid size-8 place-items-center rounded-full bg-linear-to-br from-[#6366f1] to-[#a21caf] text-[9.5px] font-bold text-white ring-2 ring-tpc02-rim1">RJ</span>
            </div>
            <p class="text-[12.5px] text-tpc02-mut text-pretty">Followed by <b class="font-semibold text-tpc02-ink">Lena</b>, <b class="font-semibold text-tpc02-ink">Kai</b> and 18 others you know</p>
          </div>
          <div class="mt-6 flex gap-2.5">
            <button type="button" class="inline-flex min-h-11 flex-1 items-center justify-center gap-2 rounded-[14px] bg-linear-to-br from-tpc02-acc2 to-tpc02-acc px-4 text-[14.5px] font-semibold text-white shadow-tpc02-btn transition-[filter,scale] duration-200 hover:brightness-110 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc02-ring active:scale-[0.97] motion-reduce:transition-none"><svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false"><path d="M13 16v-1.5a3 3 0 0 0-3-3H6a3 3 0 0 0-3 3V16M8 8.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5ZM16 7v4M18 9h-4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>Connect</button>
            <label class="relative grid size-11 shrink-0 cursor-pointer place-items-center rounded-[14px] bg-tpc02-chip text-tpc02-mut ring-1 ring-tpc02-line transition-colors duration-200 ring-inset hover:bg-tpc02-chip-hi hover:text-tpc02-ink has-[:checked]:bg-tpc02-star/15 has-[:checked]:ring-tpc02-star/45 has-[:focus-visible]:outline-2 has-[:focus-visible]:outline-offset-2 has-[:focus-visible]:outline-tpc02-ring motion-reduce:transition-none">
              <input type="checkbox" class="peer sr-only" aria-label="Save Noor Kapadia to your list">
              <svg viewBox="0 0 20 20" width="19" height="19" aria-hidden="true" focusable="false" class="fill-transparent transition-[fill,color,scale] duration-300 ease-[cubic-bezier(.3,1.6,.5,1)] peer-checked:scale-110 peer-checked:fill-tpc02-star peer-checked:text-tpc02-star motion-reduce:transition-none"><path d="M10 2.2l2.4 5 5.5.7-4 3.8 1 5.4L10 14.4l-4.9 2.7 1-5.4-4-3.8 5.5-.7z" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></svg>
            </label>
          </div>
        </div>
      </div>
    </article>
  </div>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tpc02-bg: #eceefa;
  --color-tpc02-bg: oklch(0.951 0.016 278.5);
  --color-tpc02-orb1: #c9b8ffd9;
  --color-tpc02-orb1: oklch(0.822 0.1 295.1 / 0.85);
  --color-tpc02-orb2: #a5ecf8d9;
  --color-tpc02-orb2: oklch(0.9 0.072 209.1 / 0.85);
  --color-tpc02-orb3: #ffd0e8cc;
  --color-tpc02-orb3: oklch(0.905 0.061 346.3 / 0.8);
  --color-tpc02-orb-hot: #8b5cf6cc;
  --color-tpc02-orb-hot: oklch(0.606 0.219 292.7 / 0.8);
  --color-tpc02-spark: #6c4cff;
  --color-tpc02-spark: oklch(0.564 0.249 283.1);
  --color-tpc02-orb-cool: #22b8e0bf;
  --color-tpc02-orb-cool: oklch(0.727 0.128 221.9 / 0.75);
  --color-tpc02-glass: #ffffff6b;
  --color-tpc02-glass: oklch(1 0 0 / 0.42);
  --color-tpc02-rim1: #ffffffeb;
  --color-tpc02-rim1: oklch(1 0 0 / 0.92);
  --color-tpc02-rim2: #ffffff40;
  --color-tpc02-rim2: oklch(1 0 0 / 0.25);
  --color-tpc02-ink: #161733;
  --color-tpc02-ink: oklch(0.221 0.054 279.5);
  --color-tpc02-mut: #464a6a;
  --color-tpc02-mut: oklch(0.419 0.054 278.3);
  --color-tpc02-line: #1617331f;
  --color-tpc02-line: oklch(0.221 0.054 279.5 / 0.12);
  --color-tpc02-chip: #ffffff99;
  --color-tpc02-chip: oklch(1 0 0 / 0.6);
  --color-tpc02-chip-hi: #ffffffe0;
  --color-tpc02-chip-hi: oklch(1 0 0 / 0.88);
  --color-tpc02-acc: #6c4cff;
  --color-tpc02-acc: oklch(0.564 0.249 283.1);
  --color-tpc02-acc2: #8f5bff;
  --color-tpc02-acc2: oklch(0.615 0.231 292.9);
  --color-tpc02-av1: #6c4cff;
  --color-tpc02-av1: oklch(0.564 0.249 283.1);
  --color-tpc02-av2: #1d8fc4;
  --color-tpc02-av2: oklch(0.615 0.123 235.4);
  --color-tpc02-verify: #1d8fc4;
  --color-tpc02-verify: oklch(0.615 0.123 235.4);
  --color-tpc02-star: #e5940a;
  --color-tpc02-star: oklch(0.732 0.156 70.4);
  --color-tpc02-ring: #5b3df5;
  --color-tpc02-ring: oklch(0.522 0.255 280.3);
  --font-tpc02-sans: 'Outfit', system-ui, sans-serif;
  --font-tpc02-mono: 'DM Mono', ui-monospace, monospace;
  --shadow-tpc02-card: 0 1px 1px oklch(0.3 0.08 280 / 0.06), 0 30px 70px -28px oklch(0.35 0.15 285 / 0.45);
  --shadow-tpc02-btn: 0 10px 24px -10px oklch(0.5 0.25 285 / 0.75), inset 0 1px 0 oklch(1 0 0 / 0.3);
  --shadow-tpc02-av: 0 10px 26px -10px oklch(0.6 0.15 230 / 0.8), inset 0 1px 0 oklch(1 0 0 / 0.4);
  --animate-tpc02-float: tpc02-float 8s ease-in-out infinite;
  --animate-tpc02-drift: tpc02-drift 11s ease-in-out infinite;

  @keyframes tpc02-float {
    0%,
        100% {
      translate: 0 0;
    }

    50% {
      translate: -26px 22px;
    }
  }

  @keyframes tpc02-drift {
    0%,
        100% {
      translate: 0 0;
    }

    50% {
      translate: 30px -18px;
    }
  }
}
/* SVG grain as a scoped utility: data-URIs with quotes are awkward inside arbitrary values. */

@utility tpc02-grain {
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='140' height='140'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='2' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)' opacity='0.55'/%3E%3C/svg%3E");
}

.tpc-02 {
  width: 100%;
  min-height: 100svh;
}

@media (prefers-color-scheme: dark) {
  .tpc-02:not([data-theme="light"]) {
    --color-tpc02-bg: #07070f;
    --color-tpc02-bg: oklch(0.133 0.018 283.6);
    --color-tpc02-orb1: #4a2499cc;
    --color-tpc02-orb1: oklch(0.389 0.176 290.6 / 0.8);
    --color-tpc02-orb2: #0e5a6bcc;
    --color-tpc02-orb2: oklch(0.433 0.073 217.6 / 0.8);
    --color-tpc02-orb3: #5c1a4599;
    --color-tpc02-orb3: oklch(0.34 0.109 344.4 / 0.6);
    --color-tpc02-orb-hot: #8a6bffa6;
    --color-tpc02-orb-hot: oklch(0.634 0.21 288.6 / 0.65);
    --color-tpc02-orb-cool: #22b5e08c;
    --color-tpc02-orb-cool: oklch(0.72 0.129 224 / 0.55);
    --color-tpc02-glass: #b4a5ff14;
    --color-tpc02-glass: oklch(0.769 0.127 290.7 / 0.08);
    --color-tpc02-spark: #c0b2ff;
    --color-tpc02-spark: oklch(0.803 0.108 292.1);
    --color-tpc02-rim1: #ffffff4d;
    --color-tpc02-rim1: oklch(1 0 0 / 0.3);
    --color-tpc02-rim2: #ffffff0d;
    --color-tpc02-rim2: oklch(1 0 0 / 0.05);
    --color-tpc02-ink: #f5f7ff;
    --color-tpc02-ink: oklch(0.977 0.011 274.9);
    --color-tpc02-mut: #bcc0dc;
    --color-tpc02-mut: oklch(0.814 0.04 279);
    --color-tpc02-line: #ffffff24;
    --color-tpc02-line: oklch(1 0 0 / 0.14);
    --color-tpc02-chip: #ffffff12;
    --color-tpc02-chip: oklch(1 0 0 / 0.07);
    --color-tpc02-chip-hi: #ffffff26;
    --color-tpc02-chip-hi: oklch(1 0 0 / 0.15);
    --color-tpc02-verify: #5fd0f5;
    --color-tpc02-verify: oklch(0.806 0.114 222.6);
    --color-tpc02-star: #ffc95c;
    --color-tpc02-star: oklch(0.864 0.139 82.5);
    --color-tpc02-ring: #c0b2ff;
    --color-tpc02-ring: oklch(0.803 0.108 292.1);
  }
}

.tpc-02[data-theme="dark"] {
  --color-tpc02-bg: #07070f;
  --color-tpc02-bg: oklch(0.133 0.018 283.6);
  --color-tpc02-orb1: #4a2499cc;
  --color-tpc02-orb1: oklch(0.389 0.176 290.6 / 0.8);
  --color-tpc02-orb2: #0e5a6bcc;
  --color-tpc02-orb2: oklch(0.433 0.073 217.6 / 0.8);
  --color-tpc02-orb3: #5c1a4599;
  --color-tpc02-orb3: oklch(0.34 0.109 344.4 / 0.6);
  --color-tpc02-orb-hot: #8a6bffa6;
  --color-tpc02-orb-hot: oklch(0.634 0.21 288.6 / 0.65);
  --color-tpc02-orb-cool: #22b5e08c;
  --color-tpc02-orb-cool: oklch(0.72 0.129 224 / 0.55);
  --color-tpc02-glass: #b4a5ff14;
  --color-tpc02-glass: oklch(0.769 0.127 290.7 / 0.08);
  --color-tpc02-spark: #c0b2ff;
  --color-tpc02-spark: oklch(0.803 0.108 292.1);
  --color-tpc02-rim1: #ffffff4d;
  --color-tpc02-rim1: oklch(1 0 0 / 0.3);
  --color-tpc02-rim2: #ffffff0d;
  --color-tpc02-rim2: oklch(1 0 0 / 0.05);
  --color-tpc02-ink: #f5f7ff;
  --color-tpc02-ink: oklch(0.977 0.011 274.9);
  --color-tpc02-mut: #bcc0dc;
  --color-tpc02-mut: oklch(0.814 0.04 279);
  --color-tpc02-line: #ffffff24;
  --color-tpc02-line: oklch(1 0 0 / 0.14);
  --color-tpc02-chip: #ffffff12;
  --color-tpc02-chip: oklch(1 0 0 / 0.07);
  --color-tpc02-chip-hi: #ffffff26;
  --color-tpc02-chip-hi: oklch(1 0 0 / 0.15);
  --color-tpc02-verify: #5fd0f5;
  --color-tpc02-verify: oklch(0.806 0.114 222.6);
  --color-tpc02-star: #ffc95c;
  --color-tpc02-star: oklch(0.864 0.139 82.5);
  --color-tpc02-ring: #c0b2ff;
  --color-tpc02-ring: oklch(0.803 0.108 292.1);
}
```
