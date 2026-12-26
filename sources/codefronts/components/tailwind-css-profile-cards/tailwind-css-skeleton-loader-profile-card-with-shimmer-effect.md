---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-profile-cards/tailwind-css-skeleton-loader-profile-card-with-shimmer-effect/"
title: "Tailwind CSS Skeleton Loader Profile Card with Shimmer Effect"
section: "components"
category: "tailwind-css-profile-cards"
category_name: "Tailwind CSS Profile Cards"
description: "The loading state of a profile card, built so the swap to real data moves nothing: every grey block is sized to the exact line, chip, stat and button it…"
has_js: "false"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS Skeleton Loader Profile Card with Shimmer Effect
Source: https://codefronts.com/components/tailwind-css-profile-cards/tailwind-css-skeleton-loader-profile-card-with-shimmer-effect/

The loading state of a profile card, built so the swap to real data moves nothing: every grey block is sized to the exact line, chip, stat and button it stands in for, and the loaded twin sits beside it to prove the point. A shimmer sweep runs on each block's ::after through after:animate-tpc06-shimmer, staggered row by row with after:[animation-delay:…] so light cascades down the card instead of flashing all at once &mdash; and role="status" aria-busy="true" tells screen readers what the grey shapes can't.
## HTML
```html
<section class="tpc-06 w-full min-h-svh grid place-items-center bg-tpc06-bg bg-[radial-gradient(60%_50%_at_50%_0%,var(--color-tpc06-glow),transparent_70%)] px-4 py-14 font-tpc06-sans text-tpc06-ink antialiased" aria-label="Tailwind CSS skeleton loader profile card with shimmer effect demo">
  <div class="grid w-full max-w-[46rem] gap-8">
    <header class="grid justify-items-center gap-2 text-center">
      <p class="rounded-full bg-tpc06-acc/8 px-3 py-1 font-tpc06-mono text-[11px] font-medium tracking-[0.12em] text-tpc06-acc-ink uppercase ring-1 ring-tpc06-acc/15 ring-inset">Loading state</p>
      <h2 class="text-[clamp(24px,4vw,30px)] leading-tight font-bold tracking-[-0.02em] text-balance">The skeleton is the card, minus the data</h2>
      <p class="max-w-[34rem] text-[14px] leading-relaxed text-tpc06-mut text-pretty">Every placeholder is sized to the content it stands in for, so the swap to real data moves nothing.</p>
    </header>
    <div class="grid justify-items-center gap-6 sm:grid-cols-2 sm:items-start">
      <div class="w-full max-w-[21rem]">
        <p class="mb-3 flex items-center justify-between gap-3 px-1 text-[12px] font-medium text-tpc06-mut"><span class="inline-flex items-center gap-2"><span aria-hidden="true" class="size-2 rounded-full bg-tpc06-acc animate-tpc06-pulse motion-reduce:animate-none"></span>Skeleton</span><span class="font-tpc06-mono text-[11px] tabular-nums">fetching…</span></p>
        <article role="status" aria-busy="true" aria-live="polite" class="w-full max-w-[21rem] rounded-[22px] bg-tpc06-card p-6 shadow-tpc06-card ring-1 ring-tpc06-line">
          <span class="sr-only">Loading profile…</span>
          <div aria-hidden="true">
            <div class="flex items-center gap-4">
              <div class="size-[72px] shrink-0 rounded-full relative overflow-hidden bg-tpc06-skel after:absolute after:inset-0 after:-translate-x-full after:bg-linear-to-r after:from-transparent after:via-tpc06-hi after:to-transparent after:animate-tpc06-shimmer motion-reduce:after:animate-none"></div>
              <div class="grid flex-1 gap-2.5">
                <div class="h-4 w-[72%] rounded-md relative overflow-hidden bg-tpc06-skel after:absolute after:inset-0 after:-translate-x-full after:bg-linear-to-r after:from-transparent after:via-tpc06-hi after:to-transparent after:animate-tpc06-shimmer motion-reduce:after:animate-none"></div>
                <div class="h-3 w-[48%] rounded-md relative overflow-hidden bg-tpc06-skel after:absolute after:inset-0 after:-translate-x-full after:bg-linear-to-r after:from-transparent after:via-tpc06-hi after:to-transparent after:animate-tpc06-shimmer motion-reduce:after:animate-none"></div>
              </div>
            </div>
            <div class="mt-5 grid h-16 content-center gap-2">
              <div class="h-3 w-full rounded relative overflow-hidden bg-tpc06-skel after:absolute after:inset-0 after:-translate-x-full after:bg-linear-to-r after:from-transparent after:via-tpc06-hi after:to-transparent after:animate-tpc06-shimmer after:[animation-delay:90ms] motion-reduce:after:animate-none"></div>
              <div class="h-3 w-[94%] rounded relative overflow-hidden bg-tpc06-skel after:absolute after:inset-0 after:-translate-x-full after:bg-linear-to-r after:from-transparent after:via-tpc06-hi after:to-transparent after:animate-tpc06-shimmer after:[animation-delay:90ms] motion-reduce:after:animate-none"></div>
              <div class="h-3 w-[62%] rounded relative overflow-hidden bg-tpc06-skel after:absolute after:inset-0 after:-translate-x-full after:bg-linear-to-r after:from-transparent after:via-tpc06-hi after:to-transparent after:animate-tpc06-shimmer after:[animation-delay:90ms] motion-reduce:after:animate-none"></div>
            </div>
            <div class="mt-5 flex gap-2">
              <div class="h-[26px] w-14 rounded-lg relative overflow-hidden bg-tpc06-skel after:absolute after:inset-0 after:-translate-x-full after:bg-linear-to-r after:from-transparent after:via-tpc06-hi after:to-transparent after:animate-tpc06-shimmer after:[animation-delay:180ms] motion-reduce:after:animate-none"></div>
              <div class="h-[26px] w-[6.5rem] rounded-lg relative overflow-hidden bg-tpc06-skel after:absolute after:inset-0 after:-translate-x-full after:bg-linear-to-r after:from-transparent after:via-tpc06-hi after:to-transparent after:animate-tpc06-shimmer after:[animation-delay:180ms] motion-reduce:after:animate-none"></div>
              <div class="h-[26px] w-[5.5rem] rounded-lg relative overflow-hidden bg-tpc06-skel after:absolute after:inset-0 after:-translate-x-full after:bg-linear-to-r after:from-transparent after:via-tpc06-hi after:to-transparent after:animate-tpc06-shimmer after:[animation-delay:180ms] motion-reduce:after:animate-none"></div>
            </div>
            <div class="mt-5 grid grid-cols-3 divide-x divide-tpc06-line rounded-xl ring-1 ring-tpc06-line">
              <div class="grid h-[62px] content-center justify-items-center gap-1.5"><div class="h-4 w-8 rounded relative overflow-hidden bg-tpc06-skel after:absolute after:inset-0 after:-translate-x-full after:bg-linear-to-r after:from-transparent after:via-tpc06-hi after:to-transparent after:animate-tpc06-shimmer after:[animation-delay:270ms] motion-reduce:after:animate-none"></div><div class="h-2.5 w-12 rounded relative overflow-hidden bg-tpc06-skel after:absolute after:inset-0 after:-translate-x-full after:bg-linear-to-r after:from-transparent after:via-tpc06-hi after:to-transparent after:animate-tpc06-shimmer after:[animation-delay:270ms] motion-reduce:after:animate-none"></div></div>
              <div class="grid h-[62px] content-center justify-items-center gap-1.5"><div class="h-4 w-10 rounded relative overflow-hidden bg-tpc06-skel after:absolute after:inset-0 after:-translate-x-full after:bg-linear-to-r after:from-transparent after:via-tpc06-hi after:to-transparent after:animate-tpc06-shimmer after:[animation-delay:270ms] motion-reduce:after:animate-none"></div><div class="h-2.5 w-14 rounded relative overflow-hidden bg-tpc06-skel after:absolute after:inset-0 after:-translate-x-full after:bg-linear-to-r after:from-transparent after:via-tpc06-hi after:to-transparent after:animate-tpc06-shimmer after:[animation-delay:270ms] motion-reduce:after:animate-none"></div></div>
              <div class="grid h-[62px] content-center justify-items-center gap-1.5"><div class="h-4 w-8 rounded relative overflow-hidden bg-tpc06-skel after:absolute after:inset-0 after:-translate-x-full after:bg-linear-to-r after:from-transparent after:via-tpc06-hi after:to-transparent after:animate-tpc06-shimmer after:[animation-delay:270ms] motion-reduce:after:animate-none"></div><div class="h-2.5 w-11 rounded relative overflow-hidden bg-tpc06-skel after:absolute after:inset-0 after:-translate-x-full after:bg-linear-to-r after:from-transparent after:via-tpc06-hi after:to-transparent after:animate-tpc06-shimmer after:[animation-delay:270ms] motion-reduce:after:animate-none"></div></div>
            </div>
            <div class="mt-5 flex gap-2.5">
              <div class="h-11 flex-1 rounded-xl relative overflow-hidden bg-tpc06-skel after:absolute after:inset-0 after:-translate-x-full after:bg-linear-to-r after:from-transparent after:via-tpc06-hi after:to-transparent after:animate-tpc06-shimmer after:[animation-delay:360ms] motion-reduce:after:animate-none"></div>
              <div class="size-11 shrink-0 rounded-xl relative overflow-hidden bg-tpc06-skel after:absolute after:inset-0 after:-translate-x-full after:bg-linear-to-r after:from-transparent after:via-tpc06-hi after:to-transparent after:animate-tpc06-shimmer after:[animation-delay:360ms] motion-reduce:after:animate-none"></div>
            </div>
          </div>
        </article>
      </div>
      <div class="w-full max-w-[21rem]">
        <p class="mb-3 flex items-center justify-between gap-3 px-1 text-[12px] font-medium text-tpc06-mut"><span class="inline-flex items-center gap-2"><span aria-hidden="true" class="size-2 rounded-full bg-tpc06-ok"></span>Loaded</span><span class="font-tpc06-mono text-[11px] tabular-nums">CLS 0.00</span></p>
        <article aria-label="Loaded profile: Lena Okafor" class="w-full max-w-[21rem] rounded-[22px] bg-tpc06-card p-6 shadow-tpc06-card ring-1 ring-tpc06-line animate-tpc06-in motion-reduce:animate-none">
          <div class="flex items-center gap-4">
            <div class="relative size-[72px] shrink-0">
              <img src="https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=144&h=144&fit=crop&crop=faces" width="72" height="72" alt="Lena Okafor" class="size-full rounded-full bg-linear-to-br from-tpc06-acc to-tpc06-acc2 object-cover text-transparent ring-2 ring-tpc06-card">
              <span aria-hidden="true" class="absolute right-0.5 bottom-0.5 size-3.5 rounded-full bg-tpc06-ok ring-[3px] ring-tpc06-card"></span>
            </div>
            <div class="min-w-0">
              <h3 class="truncate text-[17px] leading-5 font-bold tracking-[-0.015em]">Lena Okafor</h3>
              <p class="mt-1 truncate text-[13px] leading-4 text-tpc06-mut">Staff Product Designer</p>
            </div>
          </div>
          <p class="mt-5 line-clamp-3 h-[64px] text-[13.5px] leading-[1.38rem] text-tpc06-mut text-pretty">Leads the design system at Northwind. Writes about motion, density and the craft of empty states.</p>
          <ul class="mt-5 flex gap-2 text-[12px] font-medium" aria-label="Skills">
            <li class="inline-flex h-[26px] w-14 items-center justify-center rounded-lg bg-tpc06-acc/8 text-tpc06-acc-ink ring-1 ring-tpc06-acc/15 ring-inset">Figma</li>
            <li class="inline-flex h-[26px] w-[6.5rem] items-center justify-center rounded-lg bg-tpc06-acc/8 text-tpc06-acc-ink ring-1 ring-tpc06-acc/15 ring-inset">Design systems</li>
            <li class="inline-flex h-[26px] w-[5.5rem] items-center justify-center rounded-lg bg-tpc06-acc/8 text-tpc06-acc-ink ring-1 ring-tpc06-acc/15 ring-inset">Prototyping</li>
          </ul>
          <dl class="mt-5 grid grid-cols-3 divide-x divide-tpc06-line rounded-xl text-center ring-1 ring-tpc06-line">
            <div class="flex h-[62px] flex-col-reverse items-center justify-center gap-0.5"><dt class="text-[11px] text-tpc06-mut">Projects</dt><dd class="text-[15px] leading-5 font-bold tabular-nums">48</dd></div>
            <div class="flex h-[62px] flex-col-reverse items-center justify-center gap-0.5"><dt class="text-[11px] text-tpc06-mut">Followers</dt><dd class="text-[15px] leading-5 font-bold tabular-nums">12.4k</dd></div>
            <div class="flex h-[62px] flex-col-reverse items-center justify-center gap-0.5"><dt class="text-[11px] text-tpc06-mut">Rating</dt><dd class="text-[15px] leading-5 font-bold tabular-nums">4.9</dd></div>
          </dl>
          <div class="mt-5 flex gap-2.5">
            <button type="button" class="inline-flex h-11 flex-1 items-center justify-center gap-2 rounded-xl bg-linear-to-br from-tpc06-acc to-tpc06-acc2 text-[14px] font-semibold text-white shadow-tpc06-btn transition-[translate,filter] duration-200 hover:-translate-y-px hover:brightness-110 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc06-ring active:translate-y-0 motion-reduce:transition-none motion-reduce:hover:translate-y-0"><svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false"><path d="M10 4.5v11M4.5 10h11" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>Follow</button>
            <button type="button" aria-label="Message Lena Okafor" class="grid size-11 shrink-0 place-items-center rounded-xl text-tpc06-ink ring-1 ring-tpc06-line transition-colors duration-200 hover:bg-tpc06-acc/8 hover:text-tpc06-acc-ink focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc06-ring"><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" focusable="false"><path d="M3.5 5.5a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v6a2 2 0 0 1-2 2H9l-3.5 3v-3h0a2 2 0 0 1-2-2z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg></button>
          </div>
        </article>
      </div>
    </div>
    <p aria-hidden="true" class="justify-self-center rounded-full bg-tpc06-card px-3.5 py-2 text-center font-tpc06-mono text-[11px] text-tpc06-mut ring-1 ring-tpc06-line">after:animate-* · aria-busy · motion-reduce:</p>
  </div>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tpc06-bg: #f3f6fb;
  --color-tpc06-bg: oklch(0.972 0.007 255);
  --color-tpc06-glow: #ccdfffb3;
  --color-tpc06-glow: oklch(0.9 0.05 262 / 0.7);
  --color-tpc06-card: #fdfeff;
  --color-tpc06-card: oklch(0.997 0.002 255);
  --color-tpc06-ink: #171f2e;
  --color-tpc06-ink: oklch(0.24 0.03 262);
  --color-tpc06-mut: #545e6f;
  --color-tpc06-mut: oklch(0.48 0.03 260);
  --color-tpc06-line: #dee3eb;
  --color-tpc06-line: oklch(0.915 0.012 258);
  --color-tpc06-skel: #e3e8f0;
  --color-tpc06-skel: oklch(0.93 0.012 258);
  --color-tpc06-hi: #fafcfef2;
  --color-tpc06-hi: oklch(0.99 0.004 255 / 0.95);
  --color-tpc06-acc: #355edd;
  --color-tpc06-acc: oklch(0.53 0.2 266);
  --color-tpc06-acc2: #0089bf;
  --color-tpc06-acc2: oklch(0.58 0.15 228);
  --color-tpc06-acc-ink: #284cc3;
  --color-tpc06-acc-ink: oklch(0.47 0.19 266);
  --color-tpc06-ok: #009956;
  --color-tpc06-ok: oklch(0.6 0.15 155);
  --color-tpc06-ring: #3a64e4;
  --color-tpc06-ring: oklch(0.55 0.2 266);
  --font-tpc06-sans: 'Plus Jakarta Sans', system-ui, sans-serif;
  --font-tpc06-mono: 'JetBrains Mono', ui-monospace, monospace;
  --shadow-tpc06-card: 0 1px 2px oklch(0.3 0.05 262 / 0.06), 0 22px 48px -24px oklch(0.35 0.1 264 / 0.35);
  --shadow-tpc06-btn: 0 8px 18px -8px oklch(0.5 0.2 266 / 0.7), inset 0 1px 0 oklch(1 0 0 / 0.25);
  --animate-tpc06-shimmer: tpc06-shimmer 1.6s cubic-bezier(0.4, 0, 0.2, 1) infinite;
  --animate-tpc06-pulse: tpc06-pulse 1.6s ease-in-out infinite;
  --animate-tpc06-in: tpc06-in 0.6s cubic-bezier(0.16, 1, 0.3, 1) both;

  @keyframes tpc06-shimmer {
    0% {
      translate: -100% 0;
    }

    60%,
        100% {
      translate: 100% 0;
    }
  }

  @keyframes tpc06-pulse {
    0%,
        100% {
      opacity: 1;
    }

    50% {
      opacity: 0.35;
    }
  }

  @keyframes tpc06-in {
    from {
      opacity: 0;
      translate: 0 6px;
    }
  }
}
/* Root rule: the full-bleed contract, stated in CSS as well as in the markup's utilities. */

.tpc-06 {
  width: 100%;
  min-height: 100svh;
}
/* Dark palette: the same tokens re-pointed, so every utility (and every /opacity modifier) follows. */

@media (prefers-color-scheme: dark) {
  .tpc-06:not([data-theme="light"]) {
    --color-tpc06-bg: #090e18;
    --color-tpc06-bg: oklch(0.165 0.022 262);
    --color-tpc06-glow: #1a2b568c;
    --color-tpc06-glow: oklch(0.3 0.08 265 / 0.55);
    --color-tpc06-card: #111723;
    --color-tpc06-card: oklch(0.205 0.026 262);
    --color-tpc06-ink: #eef2f7;
    --color-tpc06-ink: oklch(0.96 0.008 255);
    --color-tpc06-mut: #a1acbb;
    --color-tpc06-mut: oklch(0.74 0.025 258);
    --color-tpc06-line: #262e3d;
    --color-tpc06-line: oklch(0.3 0.03 262);
    --color-tpc06-skel: #1f2733;
    --color-tpc06-skel: oklch(0.27 0.026 262);
    --color-tpc06-hi: #3d485be6;
    --color-tpc06-hi: oklch(0.4 0.035 262 / 0.9);
    --color-tpc06-acc: #4a76f0;
    --color-tpc06-acc: oklch(0.6 0.19 266);
    --color-tpc06-acc2: #00a1d5;
    --color-tpc06-acc2: oklch(0.66 0.14 228);
    --color-tpc06-acc-ink: #a4c5ff;
    --color-tpc06-acc-ink: oklch(0.82 0.09 262);
    --color-tpc06-ok: #4bc680;
    --color-tpc06-ok: oklch(0.74 0.15 155);
    --color-tpc06-ring: #83b0ff;
    --color-tpc06-ring: oklch(0.76 0.13 262);
  }
}

.tpc-06[data-theme="dark"] {
  --color-tpc06-bg: #090e18;
  --color-tpc06-bg: oklch(0.165 0.022 262);
  --color-tpc06-glow: #1a2b568c;
  --color-tpc06-glow: oklch(0.3 0.08 265 / 0.55);
  --color-tpc06-card: #111723;
  --color-tpc06-card: oklch(0.205 0.026 262);
  --color-tpc06-ink: #eef2f7;
  --color-tpc06-ink: oklch(0.96 0.008 255);
  --color-tpc06-mut: #a1acbb;
  --color-tpc06-mut: oklch(0.74 0.025 258);
  --color-tpc06-line: #262e3d;
  --color-tpc06-line: oklch(0.3 0.03 262);
  --color-tpc06-skel: #1f2733;
  --color-tpc06-skel: oklch(0.27 0.026 262);
  --color-tpc06-hi: #3d485be6;
  --color-tpc06-hi: oklch(0.4 0.035 262 / 0.9);
  --color-tpc06-acc: #4a76f0;
  --color-tpc06-acc: oklch(0.6 0.19 266);
  --color-tpc06-acc2: #00a1d5;
  --color-tpc06-acc2: oklch(0.66 0.14 228);
  --color-tpc06-acc-ink: #a4c5ff;
  --color-tpc06-acc-ink: oklch(0.82 0.09 262);
  --color-tpc06-ok: #4bc680;
  --color-tpc06-ok: oklch(0.74 0.15 155);
  --color-tpc06-ring: #83b0ff;
  --color-tpc06-ring: oklch(0.76 0.13 262);
}
```
