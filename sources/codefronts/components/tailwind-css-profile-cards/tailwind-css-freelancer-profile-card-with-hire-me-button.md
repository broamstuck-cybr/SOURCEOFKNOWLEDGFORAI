---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-profile-cards/tailwind-css-freelancer-profile-card-with-hire-me-button/"
title: "Tailwind CSS Freelancer Profile Card with Hire Me Button"
section: "components"
category: "tailwind-css-profile-cards"
category_name: "Tailwind CSS Profile Cards"
description: "A freelance-marketplace seller card in the Upwork / Contra mould: a landscape layout that re-stacks by container query (not viewport), a pinging online dot,…"
has_js: "false"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS Freelancer Profile Card with Hire Me Button
Source: https://codefronts.com/components/tailwind-css-profile-cards/tailwind-css-freelancer-profile-card-with-hire-me-button/

A freelance-marketplace seller card in the Upwork / Contra mould: a landscape layout that re-stacks by container query (not viewport), a pinging online dot, an hourly-rate chip, rating, jobs and a Top Rated Plus badge, a job-success meter and a thumb-sized Hire Farah action. The save heart is a real checkbox styled with has-checked:, so the shortlist toggle works with zero JavaScript.
## HTML
```html
<section class="tpc-16 w-full min-h-svh grid place-items-center bg-tpc16-bg bg-[radial-gradient(70%_55%_at_50%_0%,var(--color-tpc16-glow),transparent_72%)] px-4 py-14 font-tpc16-sans text-tpc16-ink antialiased sm:px-6" aria-label="Tailwind CSS freelancer profile card with Hire Me button demo">
  <div class="@container w-full max-w-[34rem]">
    <article aria-labelledby="tpc-16-name" class="relative overflow-hidden rounded-[1.75rem] bg-tpc16-card p-5 shadow-tpc16-card ring-1 ring-tpc16-line transition duration-700 ease-[cubic-bezier(.16,1,.3,1)] starting:translate-y-3 starting:opacity-0 motion-reduce:transition-none @sm:p-7">
      <div aria-hidden="true" class="pointer-events-none absolute inset-x-0 top-0 h-px bg-linear-to-r from-transparent via-tpc16-acc/50 to-transparent"></div>
      <div class="flex gap-6 @max-[27rem]:flex-col @max-[27rem]:items-center @max-[27rem]:text-center">
        <div class="flex shrink-0 flex-col items-center gap-3">
          <div class="relative">
            <div class="grid size-[5.75rem] place-items-center rounded-[1.5rem] bg-linear-to-br from-tpc16-acc to-tpc16-acc2 font-tpc16-display text-[1.75rem] font-bold tracking-[-0.02em] text-white shadow-tpc16-avatar ring-4 ring-tpc16-card" role="img" aria-label="Farah Aziz">FA</div>
            <span aria-hidden="true" class="absolute -right-1 -bottom-1 grid size-6 place-items-center rounded-full bg-tpc16-card">
              <span class="relative flex size-3.5">
                <span class="absolute inline-flex size-full animate-ping rounded-full bg-tpc16-live opacity-60 motion-reduce:animate-none"></span>
                <span class="relative inline-flex size-3.5 rounded-full bg-tpc16-live ring-2 ring-tpc16-card"></span>
              </span>
            </span>
          </div>
          <p class="inline-flex items-center gap-1.5 rounded-full bg-tpc16-live/12 px-2.5 py-1 text-[12px] font-semibold text-tpc16-acc-ink ring-1 ring-tpc16-live/25 ring-inset">Online now</p>
          <p class="text-[11.5px] text-tpc16-mut tabular-nums">Replies in ~1 hr</p>
        </div>

        <div class="min-w-0 flex-1">
          <div class="flex items-start justify-between gap-3 @max-[27rem]:flex-col @max-[27rem]:items-center">
            <div class="min-w-0">
              <h3 id="tpc-16-name" class="flex items-center gap-1.5 font-tpc16-display text-[1.375rem] leading-tight font-bold tracking-[-0.02em] @max-[27rem]:justify-center">Farah Aziz
                <svg viewBox="0 0 20 20" width="18" height="18" class="shrink-0 text-tpc16-acc-ink" role="img" aria-label="Identity verified"><path fill="currentColor" d="M10 1.5l2.1 1.6 2.6-.2.9 2.5 2.3 1.3-.6 2.6 1 2.4-2 1.7-.4 2.6-2.6.5L11.6 18 10 17l-2.3 1-1.6-2.1-2.6-.5-.4-2.6-2-1.7 1-2.4-.6-2.6 2.3-1.3.9-2.5 2.6.2z"/><path d="M6.8 10.2l2.2 2.2 4.2-4.6" fill="none" stroke="var(--color-tpc16-card)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>
              </h3>
              <p class="mt-0.5 text-[13.5px] text-tpc16-mut">Brand &amp; Motion Designer · Lisbon</p>
            </div>
            <p class="shrink-0 rounded-xl bg-tpc16-chip px-3 py-1.5 text-right ring-1 ring-tpc16-line @max-[27rem]:text-center"><span class="font-tpc16-display text-[1.375rem] leading-none font-bold text-tpc16-acc-ink tabular-nums">$85</span><span class="text-[12px] font-medium text-tpc16-mut">/hr</span></p>
          </div>

          <p class="mt-3.5 text-[14px] leading-relaxed text-pretty text-tpc16-mut">7+ years crafting identities and launch films for seed-to-Series&nbsp;B startups. Booking two freelance projects this quarter.</p>

          <ul class="mt-4 flex flex-wrap gap-2 @max-[27rem]:justify-center" aria-label="Track record">
            <li class="inline-flex items-center gap-1.5 rounded-full bg-tpc16-chip px-2.5 py-1 text-[12.5px] font-medium tabular-nums ring-1 ring-tpc16-line"><svg viewBox="0 0 20 20" width="14" height="14" aria-hidden="true" class="text-tpc16-gold"><path fill="currentColor" d="M10 1.8l2.5 5.2 5.7.8-4.1 4 1 5.6L10 14.7l-5.1 2.7 1-5.6-4.1-4 5.7-.8z"/></svg>4.96<span class="text-tpc16-mut">(318)</span></li>
            <li class="inline-flex items-center gap-1.5 rounded-full bg-tpc16-chip px-2.5 py-1 text-[12.5px] font-medium tabular-nums ring-1 ring-tpc16-line">142 jobs</li>
            <li class="inline-flex items-center gap-1.5 rounded-full bg-linear-to-r from-tpc16-acc to-tpc16-acc2 px-2.5 py-1 text-[12.5px] font-semibold text-white shadow-[inset_0_1px_0_oklch(1_0_0/0.25)]"><svg viewBox="0 0 20 20" width="13" height="13" aria-hidden="true"><path fill="currentColor" d="M10 2l2 4.3 4.6.6-3.4 3.2.9 4.6L10 12.4l-4.1 2.3.9-4.6L3.4 6.9 8 6.3z"/></svg>Top Rated Plus</li>
          </ul>

          <div class="mt-4">
            <div class="flex items-baseline justify-between text-[12.5px]"><span id="tpc-16-jss" class="text-tpc16-mut">Job success</span><span class="font-semibold tabular-nums">98%</span></div>
            <div role="meter" aria-labelledby="tpc-16-jss" aria-valuemin="0" aria-valuemax="100" aria-valuenow="98" class="mt-1.5 h-1.5 overflow-hidden rounded-full bg-tpc16-chip ring-1 ring-tpc16-line ring-inset">
              <div class="h-full w-[98%] rounded-full bg-linear-to-r from-tpc16-acc to-tpc16-live"></div>
            </div>
          </div>

          <div class="mt-5 flex gap-2.5">
            <button type="button" class="group/hire inline-flex min-h-11 flex-1 cursor-pointer items-center justify-center gap-2 rounded-xl bg-linear-to-b from-tpc16-acc to-[color-mix(in_oklch,var(--color-tpc16-acc),black_14%)] px-4 text-[14.5px] font-semibold text-white shadow-tpc16-btn transition-[translate,box-shadow,filter] duration-200 ease-[cubic-bezier(.16,1,.3,1)] hover:-translate-y-px hover:brightness-110 active:translate-y-0 active:scale-[0.98] motion-reduce:transition-none motion-reduce:hover:translate-y-0 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc16-ring">Hire Farah<svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" class="transition-transform duration-200 group-hover/hire:translate-x-0.5 motion-reduce:transition-none"><path d="M4 10h11m-4.5-4.5L15 10l-4.5 4.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
            <label class="group/save relative grid size-11 shrink-0 cursor-pointer place-items-center rounded-xl bg-tpc16-chip text-tpc16-mut ring-1 ring-tpc16-line transition-colors duration-200 hover:text-tpc16-rose has-checked:bg-tpc16-rose/12 has-checked:text-tpc16-rose has-checked:ring-tpc16-rose/35 has-[:focus-visible]:outline-2 has-[:focus-visible]:outline-offset-2 has-[:focus-visible]:outline-tpc16-ring motion-reduce:transition-none">
              <input type="checkbox" class="peer sr-only" aria-label="Save Farah Aziz to your shortlist">
              <svg viewBox="0 0 20 20" width="20" height="20" aria-hidden="true" class="fill-transparent group-has-checked/save:animate-tpc16-pop group-has-checked/save:fill-current motion-reduce:group-has-checked/save:animate-none"><path d="M10 16.8s-6.3-3.8-6.3-8.4A3.6 3.6 0 0 1 10 6.1a3.6 3.6 0 0 1 6.3 2.3c0 4.6-6.3 8.4-6.3 8.4z" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>
            </label>
          </div>
        </div>
      </div>
      <p class="mt-6 flex flex-wrap items-center justify-center gap-x-2 gap-y-1 border-t border-tpc16-line pt-4 text-[12.5px] text-tpc16-mut tabular-nums @sm:justify-between">
        <span class="inline-flex items-center gap-1.5"><svg viewBox="0 0 20 20" width="14" height="14" aria-hidden="true"><rect x="3" y="4.5" width="14" height="12" rx="2.5" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M3 8.5h14M7 2.8v3M13 2.8v3" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>Available from <time datetime="2026-11-04" class="font-semibold text-tpc16-ink">Nov 4</time></span>
        <span aria-hidden="true" class="@sm:hidden">·</span>
        <span><b class="font-semibold text-tpc16-ink">2 slots</b> left this quarter</span>
      </p>
    </article>
  </div>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tpc16-bg: #f0f8f0;
  --color-tpc16-bg: oklch(0.972 0.014 145);
  --color-tpc16-glow: #beecc6b3;
  --color-tpc16-glow: oklch(0.9 0.07 150 / 0.7);
  --color-tpc16-card: #fcfefc;
  --color-tpc16-card: oklch(0.995 0.004 140);
  --color-tpc16-chip: #ebf6eb;
  --color-tpc16-chip: oklch(0.962 0.018 145);
  --color-tpc16-ink: #102719;
  --color-tpc16-ink: oklch(0.25 0.04 155);
  --color-tpc16-mut: #496251;
  --color-tpc16-mut: oklch(0.47 0.04 155);
  --color-tpc16-line: #d8e6da;
  --color-tpc16-line: oklch(0.91 0.022 150);
  --color-tpc16-acc: #00802b;
  --color-tpc16-acc: oklch(0.52 0.16 148);
  --color-tpc16-acc2: #00785b;
  --color-tpc16-acc2: oklch(0.5 0.12 172);
  --color-tpc16-acc-ink: #00682a;
  --color-tpc16-acc-ink: oklch(0.45 0.13 150);
  --color-tpc16-ring: #008a39;
  --color-tpc16-ring: oklch(0.55 0.16 150);
  --color-tpc16-live: #26b63d;
  --color-tpc16-live: oklch(0.68 0.2 145);
  --color-tpc16-rose: #da2751;
  --color-tpc16-rose: oklch(0.58 0.21 15);
  --color-tpc16-gold: #dc8900;
  --color-tpc16-gold: oklch(0.7 0.16 70);
  --font-tpc16-sans: 'Figtree', system-ui, sans-serif;
  --font-tpc16-display: 'Bricolage Grotesque', 'Figtree', system-ui, sans-serif;
  --shadow-tpc16-card: 0 1px 2px oklch(0.3 0.06 155 / 0.06), 0 28px 60px -28px oklch(0.35 0.1 150 / 0.4);
  --shadow-tpc16-avatar: 0 14px 30px -12px oklch(0.52 0.16 148 / 0.75);
  --shadow-tpc16-btn: inset 0 1px 0 oklch(1 0 0 / 0.25), 0 10px 22px -10px oklch(0.52 0.16 148 / 0.85);
  --animate-tpc16-pop: tpc16-pop 0.42s cubic-bezier(0.34, 1.56, 0.64, 1);

  @keyframes tpc16-pop {
    0% {
      scale: 0.6;
    }

    60% {
      scale: 1.18;
    }

    100% {
      scale: 1;
    }
  }
}
/* Root rule: the full-bleed contract, stated in CSS as well as in the markup's utilities, so the
   stage is sized before the browser build compiles. */

.tpc-16 {
  width: 100%;
  min-height: 100svh;
}
/* Dark "fern night": the same tokens re-pointed, so every utility (and every /opacity modifier) follows. */

@media (prefers-color-scheme: dark) {
  .tpc-16:not([data-theme="light"]) {
    --color-tpc16-bg: #05130c;
    --color-tpc16-bg: oklch(0.17 0.025 160);
    --color-tpc16-glow: #0d401e80;
    --color-tpc16-glow: oklch(0.33 0.08 150 / 0.5);
    --color-tpc16-card: #0d1e14;
    --color-tpc16-card: oklch(0.215 0.03 158);
    --color-tpc16-chip: #15291d;
    --color-tpc16-chip: oklch(0.26 0.035 155);
    --color-tpc16-ink: #ebf5ed;
    --color-tpc16-ink: oklch(0.96 0.015 150);
    --color-tpc16-mut: #a3bca7;
    --color-tpc16-mut: oklch(0.77 0.04 150);
    --color-tpc16-line: #243c2c;
    --color-tpc16-line: oklch(0.33 0.04 155);
    --color-tpc16-acc: #00802b;
    --color-tpc16-acc: oklch(0.52 0.16 148);
    --color-tpc16-acc2: #00785b;
    --color-tpc16-acc2: oklch(0.5 0.12 172);
    --color-tpc16-acc-ink: #7ade8b;
    --color-tpc16-acc-ink: oklch(0.82 0.15 148);
    --color-tpc16-ring: #73d885;
    --color-tpc16-ring: oklch(0.8 0.15 148);
    --color-tpc16-live: #51d75e;
    --color-tpc16-live: oklch(0.78 0.2 145);
    --color-tpc16-rose: #fc7182;
    --color-tpc16-rose: oklch(0.72 0.17 15);
    --color-tpc16-gold: #f7c243;
    --color-tpc16-gold: oklch(0.84 0.15 85);
  }
}

.tpc-16[data-theme="dark"] {
  --color-tpc16-bg: #05130c;
  --color-tpc16-bg: oklch(0.17 0.025 160);
  --color-tpc16-glow: #0d401e80;
  --color-tpc16-glow: oklch(0.33 0.08 150 / 0.5);
  --color-tpc16-card: #0d1e14;
  --color-tpc16-card: oklch(0.215 0.03 158);
  --color-tpc16-chip: #15291d;
  --color-tpc16-chip: oklch(0.26 0.035 155);
  --color-tpc16-ink: #ebf5ed;
  --color-tpc16-ink: oklch(0.96 0.015 150);
  --color-tpc16-mut: #a3bca7;
  --color-tpc16-mut: oklch(0.77 0.04 150);
  --color-tpc16-line: #243c2c;
  --color-tpc16-line: oklch(0.33 0.04 155);
  --color-tpc16-acc: #00802b;
  --color-tpc16-acc: oklch(0.52 0.16 148);
  --color-tpc16-acc2: #00785b;
  --color-tpc16-acc2: oklch(0.5 0.12 172);
  --color-tpc16-acc-ink: #7ade8b;
  --color-tpc16-acc-ink: oklch(0.82 0.15 148);
  --color-tpc16-ring: #73d885;
  --color-tpc16-ring: oklch(0.8 0.15 148);
  --color-tpc16-live: #51d75e;
  --color-tpc16-live: oklch(0.78 0.2 145);
  --color-tpc16-rose: #fc7182;
  --color-tpc16-rose: oklch(0.72 0.17 15);
  --color-tpc16-gold: #f7c243;
  --color-tpc16-gold: oklch(0.84 0.15 85);
}
```
