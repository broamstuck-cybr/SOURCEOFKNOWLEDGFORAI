---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-profile-cards/tailwind-css-bento-grid-profile-card-with-stats-and-skills/"
title: "Tailwind CSS Bento Grid Profile Card with Stats and Skills"
section: "components"
category: "tailwind-css-profile-cards"
category_name: "Tailwind CSS Profile Cards"
description: "An asymmetric bento-box profile where identity, bio, stats, skills, local time and calls to action each own a tile of one four-column grid."
has_js: "false"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS Bento Grid Profile Card with Stats and Skills
Source: https://codefronts.com/components/tailwind-css-profile-cards/tailwind-css-bento-grid-profile-card-with-stats-and-skills/

An asymmetric bento-box profile where identity, bio, stats, skills, local time and calls to action each own a tile of one four-column grid. A @container query &mdash; not a viewport breakpoint &mdash; folds it to two columns when the card gets narrow, so it reflows correctly in a sidebar, a modal or a phone.
## HTML
```html
<section class="tpc-01 w-full min-h-svh grid place-items-center bg-tpc01-bg bg-[radial-gradient(65%_50%_at_50%_0%,var(--color-tpc01-glow),transparent_72%)] px-4 py-14 font-tpc01-sans text-tpc01-ink antialiased sm:px-6" aria-label="Tailwind CSS bento grid profile card demo">
  <div class="@container w-full max-w-[36rem]">
    <article aria-labelledby="tpc-01-name" class="grid grid-cols-4 auto-rows-[minmax(4.5rem,auto)] gap-3 @max-[30rem]:grid-cols-2">
      <header class="relative col-span-2 row-span-2 flex flex-col justify-between gap-6 overflow-hidden rounded-[22px] bg-tpc01-hero p-5 shadow-tpc01-tile ring-1 ring-tpc01-line transition-[translate,box-shadow] duration-300 ease-[cubic-bezier(.2,.8,.2,1)] hover:-translate-y-1 hover:shadow-tpc01-lift motion-reduce:transition-none motion-reduce:hover:translate-y-0">
        <span aria-hidden="true" class="pointer-events-none absolute -top-20 -right-16 size-52 rounded-full bg-tpc01-acc/25 blur-3xl"></span>
        <span aria-hidden="true" class="pointer-events-none absolute -bottom-24 -left-10 size-44 rounded-full bg-tpc01-cyan/15 blur-3xl"></span>
        <div class="relative size-[4.75rem]">
          <span aria-hidden="true" class="absolute -inset-[3px] rounded-full bg-[conic-gradient(from_180deg,var(--color-tpc01-acc),var(--color-tpc01-cyan),var(--color-tpc01-pink),var(--color-tpc01-acc))] animate-tpc01-spin motion-reduce:animate-none"></span>
          <span aria-hidden="true" class="absolute inset-[2px] grid place-items-center rounded-full bg-tpc01-card font-tpc01-display text-[1.5rem] font-bold tracking-[0.01em] text-tpc01-ink">AR</span>
        </div>
        <div class="relative">
          <h2 id="tpc-01-name" class="font-tpc01-display text-[1.5rem] leading-tight font-bold tracking-[-0.02em] text-balance">Ava Reyes</h2>
          <p class="mt-1 text-[14px] text-tpc01-mut text-pretty">Lead Product Designer at Fieldnote</p>
          <p class="mt-3.5 inline-flex items-center gap-2 rounded-full bg-tpc01-ok/12 px-2.5 py-1 text-[12px] font-semibold text-tpc01-ok-ink ring-1 ring-tpc01-ok/25 ring-inset"><span aria-hidden="true" class="relative flex size-2"><span class="absolute inset-0 rounded-full bg-tpc01-ok animate-tpc01-ping motion-reduce:animate-none"></span><span class="relative size-2 rounded-full bg-tpc01-ok"></span></span>Available for Q1 projects</p>
        </div>
      </header>
      <div class="col-span-2 rounded-[20px] bg-tpc01-card p-4 shadow-tpc01-tile ring-1 ring-tpc01-line transition-[translate,box-shadow] duration-300 ease-[cubic-bezier(.2,.8,.2,1)] hover:-translate-y-1 hover:shadow-tpc01-lift motion-reduce:transition-none motion-reduce:hover:translate-y-0 sm:p-5">
        <h3 class="text-[11px] font-semibold tracking-[0.16em] text-tpc01-mut uppercase">About</h3>
        <p class="mt-2 text-[14px] leading-relaxed text-tpc01-ink text-pretty">Designing calm interfaces for dense data. Previously design systems at a fintech scale-up; now building tools for makers.</p>
      </div>
      <dl class="flex flex-col-reverse justify-center rounded-[20px] bg-tpc01-card p-4 shadow-tpc01-tile ring-1 ring-tpc01-line transition-[translate,box-shadow] duration-300 ease-[cubic-bezier(.2,.8,.2,1)] hover:-translate-y-1 hover:shadow-tpc01-lift motion-reduce:transition-none motion-reduce:hover:translate-y-0 sm:p-5">
        <dt class="mt-1.5 text-[12.5px] text-tpc01-mut">Projects shipped</dt>
        <dd class="font-tpc01-display text-[1.875rem] leading-none font-bold tracking-[-0.02em] tabular-nums">128</dd>
      </dl>
      <dl class="flex flex-col-reverse justify-center rounded-[20px] bg-tpc01-card p-4 shadow-tpc01-tile ring-1 ring-tpc01-line transition-[translate,box-shadow] duration-300 ease-[cubic-bezier(.2,.8,.2,1)] hover:-translate-y-1 hover:shadow-tpc01-lift motion-reduce:transition-none motion-reduce:hover:translate-y-0 sm:p-5">
        <dt class="mt-1.5 text-[12.5px] text-tpc01-mut">Client rating</dt>
        <dd class="flex items-center gap-1.5"><span class="bg-linear-to-r from-tpc01-acc to-tpc01-pink bg-clip-text pe-0.5 font-tpc01-display text-[1.875rem] leading-none font-bold tracking-[-0.02em] text-transparent tabular-nums">4.9</span><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" focusable="false" class="text-tpc01-star"><path fill="currentColor" d="M10 1.8l2.47 5.18 5.68.68-4.2 3.9 1.1 5.62L10 14.4l-5.05 2.78 1.1-5.62-4.2-3.9 5.68-.68z"/></svg><span class="sr-only">out of 5</span></dd>
      </dl>
      <div class="col-span-2 rounded-[20px] bg-tpc01-card p-4 shadow-tpc01-tile ring-1 ring-tpc01-line transition-[translate,box-shadow] duration-300 ease-[cubic-bezier(.2,.8,.2,1)] hover:-translate-y-1 hover:shadow-tpc01-lift motion-reduce:transition-none motion-reduce:hover:translate-y-0 sm:p-5">
        <h3 class="text-[11px] font-semibold tracking-[0.16em] text-tpc01-mut uppercase">Toolkit</h3>
        <ul class="mt-2.5 flex flex-wrap gap-1.5" aria-label="Skills">
          <li class="rounded-lg bg-tpc01-acc/8 px-2.5 py-1 text-[12.5px] font-medium text-tpc01-acc-ink ring-1 ring-tpc01-acc/18 ring-inset">Figma</li>
          <li class="rounded-lg bg-tpc01-acc/8 px-2.5 py-1 text-[12.5px] font-medium text-tpc01-acc-ink ring-1 ring-tpc01-acc/18 ring-inset">Design systems</li>
          <li class="rounded-lg bg-tpc01-acc/8 px-2.5 py-1 text-[12.5px] font-medium text-tpc01-acc-ink ring-1 ring-tpc01-acc/18 ring-inset">Prototyping</li>
          <li class="rounded-lg bg-tpc01-acc/8 px-2.5 py-1 text-[12.5px] font-medium text-tpc01-acc-ink ring-1 ring-tpc01-acc/18 ring-inset">Motion</li>
          <li class="rounded-lg bg-tpc01-acc/8 px-2.5 py-1 text-[12.5px] font-medium text-tpc01-acc-ink ring-1 ring-tpc01-acc/18 ring-inset">Accessibility</li>
        </ul>
      </div>
      <div class="flex flex-col justify-center rounded-[20px] bg-tpc01-card p-4 shadow-tpc01-tile ring-1 ring-tpc01-line transition-[translate,box-shadow] duration-300 ease-[cubic-bezier(.2,.8,.2,1)] hover:-translate-y-1 hover:shadow-tpc01-lift motion-reduce:transition-none motion-reduce:hover:translate-y-0 sm:p-5">
        <h3 class="text-[11px] font-semibold tracking-[0.16em] text-tpc01-mut uppercase">Local</h3>
        <p class="mt-1.5 font-tpc01-mono text-[1.25rem] leading-none font-semibold tabular-nums"><time datetime="09:41">09:41</time></p>
        <p class="mt-1.5 text-[12px] text-tpc01-mut">Lisbon · WET</p>
      </div>
      <div class="flex flex-col justify-center rounded-[20px] bg-tpc01-card p-4 shadow-tpc01-tile ring-1 ring-tpc01-line transition-[translate,box-shadow] duration-300 ease-[cubic-bezier(.2,.8,.2,1)] hover:-translate-y-1 hover:shadow-tpc01-lift motion-reduce:transition-none motion-reduce:hover:translate-y-0 sm:p-5">
        <h3 class="text-[11px] font-semibold tracking-[0.16em] text-tpc01-mut uppercase">Replies</h3>
        <p class="mt-1.5 font-tpc01-mono text-[1.25rem] leading-none font-semibold tabular-nums">~2h</p>
        <p class="mt-1.5 text-[12px] text-tpc01-mut">Median response</p>
      </div>
      <div class="col-span-4 flex items-center gap-2 rounded-[20px] bg-tpc01-card p-2 shadow-tpc01-tile ring-1 ring-tpc01-line @max-[30rem]:col-span-2">
        <button type="button" class="inline-flex min-h-11 flex-1 items-center justify-center gap-2 rounded-[14px] bg-linear-to-br from-tpc01-btn to-tpc01-btn2 px-4 text-[14px] font-semibold text-white shadow-tpc01-btn transition-[filter,scale] duration-200 hover:brightness-110 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc01-ring active:scale-[0.97] motion-reduce:transition-none"><svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false"><path d="M10 4.5v11M4.5 10h11" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"/></svg>Follow</button>
        <button type="button" class="inline-flex min-h-11 flex-1 items-center justify-center gap-2 rounded-[14px] px-4 text-[14px] font-semibold text-tpc01-ink ring-1 ring-tpc01-line transition-[background-color,scale] duration-200 ring-inset hover:bg-tpc01-acc/8 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc01-ring active:scale-[0.97] motion-reduce:transition-none"><svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false"><path d="M4 5.5A1.5 1.5 0 0 1 5.5 4h9A1.5 1.5 0 0 1 16 5.5v6a1.5 1.5 0 0 1-1.5 1.5H9l-3.5 3v-3h0A1.5 1.5 0 0 1 4 11.5z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>Message</button>
        <button type="button" aria-label="Share Ava Reyes's profile" class="inline-grid size-11 shrink-0 place-items-center rounded-[14px] text-tpc01-mut ring-1 ring-tpc01-line transition-colors duration-200 ring-inset hover:bg-tpc01-acc/8 hover:text-tpc01-acc-ink focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc01-ring motion-reduce:transition-none"><svg viewBox="0 0 20 20" width="17" height="17" aria-hidden="true" focusable="false"><path d="M10 12.5V3.5M6.5 7 10 3.5 13.5 7M5 10.5v4A1.5 1.5 0 0 0 6.5 16h7a1.5 1.5 0 0 0 1.5-1.5v-4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
      </div>
    </article>
  </div>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tpc01-bg: #f3f3fa;
  --color-tpc01-bg: oklch(0.966 0.009 286.2);
  --color-tpc01-glow: #d9d4ffcc;
  --color-tpc01-glow: oklch(0.888 0.059 290.5 / 0.8);
  --color-tpc01-card: #ffffff;
  --color-tpc01-card: oklch(1 0 0);
  --color-tpc01-hero: #f1efff;
  --color-tpc01-hero: oklch(0.958 0.021 291.7);
  --color-tpc01-ink: #17162b;
  --color-tpc01-ink: oklch(0.213 0.041 284.5);
  --color-tpc01-mut: #57566f;
  --color-tpc01-mut: oklch(0.464 0.04 286.5);
  --color-tpc01-line: #e3e2f0;
  --color-tpc01-line: oklch(0.918 0.019 289.3);
  --color-tpc01-acc: #5b4cf0;
  --color-tpc01-acc: oklch(0.538 0.234 279.1);
  --color-tpc01-acc-ink: #4636d0;
  --color-tpc01-acc-ink: oklch(0.462 0.223 277.8);
  --color-tpc01-cyan: #1fb3d1;
  --color-tpc01-cyan: oklch(0.708 0.121 216.2);
  --color-tpc01-pink: #e5539b;
  --color-tpc01-pink: oklch(0.657 0.193 353.2);
  --color-tpc01-btn: #5443e6;
  --color-tpc01-btn: oklch(0.511 0.233 278.9);
  --color-tpc01-btn2: #7a3ff0;
  --color-tpc01-btn2: oklch(0.547 0.245 291.3);
  --color-tpc01-ok: #12a150;
  --color-tpc01-ok: oklch(0.622 0.163 151);
  --color-tpc01-ok-ink: #0a7238;
  --color-tpc01-ok-ink: oklch(0.485 0.125 151.5);
  --color-tpc01-star: #e59a12;
  --color-tpc01-star: oklch(0.743 0.154 73.5);
  --color-tpc01-ring: #5b4cf0;
  --color-tpc01-ring: oklch(0.538 0.234 279.1);
  --color-tpc01-shade: #2a226e38;
  --color-tpc01-shade: oklch(0.314 0.126 281.1 / 0.22);
  --font-tpc01-display: 'Bricolage Grotesque', system-ui, sans-serif;
  --font-tpc01-sans: 'Figtree', system-ui, sans-serif;
  --font-tpc01-mono: 'JetBrains Mono', ui-monospace, monospace;
  --shadow-tpc01-tile: 0 1px 2px var(--color-tpc01-shade), 0 14px 34px -18px var(--color-tpc01-shade);
  --shadow-tpc01-lift: 0 2px 4px var(--color-tpc01-shade), 0 26px 48px -20px oklch(0.5 0.22 280 / 0.45);
  --shadow-tpc01-btn: 0 10px 24px -10px oklch(0.5 0.24 285 / 0.7), inset 0 1px 0 oklch(1 0 0 / 0.25);
  --animate-tpc01-spin: tpc01-spin 9s linear infinite;
  --animate-tpc01-ping: tpc01-ping 2.2s cubic-bezier(0, 0, 0.2, 1) infinite;

  @keyframes tpc01-spin {
    to {
      rotate: 360deg;
    }
  }

  @keyframes tpc01-ping {
    75%,
        100% {
      scale: 2.4;
      opacity: 0;
    }
  }
}
/* Root rule: the full-bleed contract, stated in CSS as well as in the markup's utilities. */

.tpc-01 {
  width: 100%;
  min-height: 100svh;
}
/* Dark palette: the same tokens re-pointed, so every utility (and every /opacity modifier) follows. */

@media (prefers-color-scheme: dark) {
  .tpc-01:not([data-theme="light"]) {
    --color-tpc01-bg: #0b0b14;
    --color-tpc01-bg: oklch(0.155 0.019 283.9);
    --color-tpc01-glow: #2b2470aa;
    --color-tpc01-glow: oklch(0.32 0.126 280.7 / 0.67);
    --color-tpc01-card: #15151f;
    --color-tpc01-card: oklch(0.201 0.02 284.5);
    --color-tpc01-hero: #1c1a33;
    --color-tpc01-hero: oklch(0.234 0.047 285.8);
    --color-tpc01-ink: #f3f2fa;
    --color-tpc01-ink: oklch(0.964 0.011 292);
    --color-tpc01-mut: #a9a8c4;
    --color-tpc01-mut: oklch(0.742 0.04 287);
    --color-tpc01-line: #2a2940;
    --color-tpc01-line: oklch(0.293 0.042 285.5);
    --color-tpc01-acc: #8b7dff;
    --color-tpc01-acc: oklch(0.664 0.186 285);
    --color-tpc01-acc-ink: #c4bcff;
    --color-tpc01-acc-ink: oklch(0.825 0.094 289.7);
    --color-tpc01-cyan: #4fd3ec;
    --color-tpc01-cyan: oklch(0.805 0.118 212.6);
    --color-tpc01-pink: #f07ab5;
    --color-tpc01-pink: oklch(0.731 0.159 350.5);
    --color-tpc01-ok: #3ddc84;
    --color-tpc01-ok: oklch(0.793 0.18 154);
    --color-tpc01-ok-ink: #8debb4;
    --color-tpc01-ok-ink: oklch(0.867 0.119 157.1);
    --color-tpc01-star: #ffc44d;
    --color-tpc01-star: oklch(0.853 0.148 81.7);
    --color-tpc01-ring: #a99fff;
    --color-tpc01-ring: oklch(0.749 0.136 287.4);
    --color-tpc01-shade: #000000b3;
    --color-tpc01-shade: oklch(0 0 0 / 0.7);
  }
}

.tpc-01[data-theme="dark"] {
  --color-tpc01-bg: #0b0b14;
  --color-tpc01-bg: oklch(0.155 0.019 283.9);
  --color-tpc01-glow: #2b2470aa;
  --color-tpc01-glow: oklch(0.32 0.126 280.7 / 0.67);
  --color-tpc01-card: #15151f;
  --color-tpc01-card: oklch(0.201 0.02 284.5);
  --color-tpc01-hero: #1c1a33;
  --color-tpc01-hero: oklch(0.234 0.047 285.8);
  --color-tpc01-ink: #f3f2fa;
  --color-tpc01-ink: oklch(0.964 0.011 292);
  --color-tpc01-mut: #a9a8c4;
  --color-tpc01-mut: oklch(0.742 0.04 287);
  --color-tpc01-line: #2a2940;
  --color-tpc01-line: oklch(0.293 0.042 285.5);
  --color-tpc01-acc: #8b7dff;
  --color-tpc01-acc: oklch(0.664 0.186 285);
  --color-tpc01-acc-ink: #c4bcff;
  --color-tpc01-acc-ink: oklch(0.825 0.094 289.7);
  --color-tpc01-cyan: #4fd3ec;
  --color-tpc01-cyan: oklch(0.805 0.118 212.6);
  --color-tpc01-pink: #f07ab5;
  --color-tpc01-pink: oklch(0.731 0.159 350.5);
  --color-tpc01-ok: #3ddc84;
  --color-tpc01-ok: oklch(0.793 0.18 154);
  --color-tpc01-ok-ink: #8debb4;
  --color-tpc01-ok-ink: oklch(0.867 0.119 157.1);
  --color-tpc01-star: #ffc44d;
  --color-tpc01-star: oklch(0.853 0.148 81.7);
  --color-tpc01-ring: #a99fff;
  --color-tpc01-ring: oklch(0.749 0.136 287.4);
  --color-tpc01-shade: #000000b3;
  --color-tpc01-shade: oklch(0 0 0 / 0.7);
}
```
