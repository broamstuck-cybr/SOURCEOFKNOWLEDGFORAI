---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-profile-cards/tailwind-css-team-section-grid-with-hover-spotlight-effect/"
title: "Tailwind CSS Team Section Grid with Hover Spotlight Effect"
section: "components"
category: "tailwind-css-profile-cards"
category_name: "Tailwind CSS Profile Cards"
description: "A four-across meet-the-team grid that reflows to two columns on phones, where hovering one teammate spotlights them and steps every sibling back to half…"
has_js: "false"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS Team Section Grid with Hover Spotlight Effect
Source: https://codefronts.com/components/tailwind-css-profile-cards/tailwind-css-team-section-grid-with-hover-spotlight-effect/

A four-across meet-the-team grid that reflows to two columns on phones, where hovering one teammate spotlights them and steps every sibling back to half opacity and half saturation. The whole effect is two utilities on each card &mdash; group-has-[article:hover]/grid:opacity-50 and hover:opacity-100! &mdash; and the same spotlight follows the keyboard through has-[:focus-visible], which the CSS original never did.
## HTML
```html
<section class="tpc-07 w-full min-h-svh grid place-items-center bg-tpc07-bg bg-[radial-gradient(65%_45%_at_50%_0%,var(--color-tpc07-glow),transparent_72%)] px-4 py-16 font-tpc07-sans text-tpc07-ink antialiased" aria-labelledby="tpc-07-title">
  <div class="w-full max-w-[60rem]">
    <header class="mx-auto grid max-w-[36rem] justify-items-center gap-3 text-center">
      <p class="inline-flex items-center gap-2 rounded-full bg-tpc07-card px-3 py-1 text-[12px] font-semibold text-tpc07-acc-ink shadow-tpc07-card ring-1 ring-tpc07-line"><span aria-hidden="true" class="size-1.5 rounded-full bg-tpc07-acc"></span>Platform team · 4 time zones</p>
      <h2 id="tpc-07-title" class="font-tpc07-display text-[clamp(28px,5vw,42px)] leading-[1.05] font-bold tracking-[-0.03em] text-balance">The people who keep Relay shipping</h2>
      <p class="text-[15px] leading-relaxed text-tpc07-mut text-pretty">Hover a teammate to bring them forward. Everyone else steps back so you can read one card at a time.</p>
    </header>
    <ul role="list" class="group/grid mt-10 grid grid-cols-2 gap-3 sm:gap-4 lg:grid-cols-4">
      <li class="flex">
        <article class="relative flex w-full flex-col items-center rounded-[20px] bg-linear-to-b from-tpc07-card to-tpc07-card2 px-3 pt-6 pb-4 text-center shadow-tpc07-card ring-1 ring-tpc07-line transition-[opacity,filter,translate,scale,box-shadow] duration-400 ease-[cubic-bezier(.2,.8,.2,1)] group-has-[article:hover]/grid:opacity-50 group-has-[article:hover]/grid:saturate-50 hover:-translate-y-2 hover:scale-[1.02] hover:opacity-100! hover:shadow-tpc07-lift hover:saturate-100! hover:ring-tpc07-acc/60 group-has-[:focus-visible]/grid:opacity-50 has-[:focus-visible]:-translate-y-2 has-[:focus-visible]:opacity-100! has-[a[data-profile]:focus-visible]:ring-2 has-[a[data-profile]:focus-visible]:ring-tpc07-ring motion-reduce:transition-[opacity,filter] motion-reduce:hover:translate-y-0 motion-reduce:hover:scale-100 motion-reduce:has-[:focus-visible]:translate-y-0 sm:px-4">
          <span role="img" aria-label="Online" class="absolute top-3.5 right-3.5 grid size-2.5 place-items-center"><span aria-hidden="true" class="absolute inset-0 rounded-full bg-tpc07-acc animate-ping [animation-duration:2s] motion-reduce:animate-none"></span><span class="relative size-2.5 rounded-full bg-tpc07-acc"></span></span>
          <div class="[--h:160] grid size-16 place-items-center rounded-full bg-[conic-gradient(from_calc(var(--h)*1deg),var(--color-tpc07-acc),var(--color-tpc07-acc2),var(--color-tpc07-acc))] p-[2.5px] shadow-tpc07-ava sm:size-[4.5rem]">
            <span aria-hidden="true" class="grid size-full place-items-center rounded-full bg-tpc07-card bg-[linear-gradient(140deg,color-mix(in_oklab,var(--color-tpc07-acc)_16%,transparent),transparent_70%)] font-tpc07-display text-[19px] font-bold tracking-[-0.02em] text-tpc07-acc-ink">AL</span>
          </div>
          <h3 class="mt-3.5 font-tpc07-display text-[15.5px] leading-tight font-bold tracking-[-0.015em] text-balance sm:text-[16.5px]"><a href="#" data-profile class="outline-none after:absolute after:inset-0 after:rounded-[20px]">Amara Liu</a></h3>
          <p class="mt-1 text-[12.5px] font-semibold text-tpc07-acc-ink">Backend Lead</p>
          <p class="mt-1 text-[12px] text-tpc07-mut tabular-nums">Toronto · UTC−5</p>
          <div class="mt-3 flex gap-1"><a href="#" aria-label="Amara Liu on GitHub" class="relative z-10 grid size-9 place-items-center rounded-lg text-tpc07-mut transition-colors duration-200 after:absolute after:-inset-1 hover:bg-tpc07-acc/10 hover:text-tpc07-acc-ink focus-visible:outline-2 focus-visible:outline-offset-1 focus-visible:outline-tpc07-ring"><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" focusable="false"><path fill="currentColor" d="M12 2a10 10 0 0 0-3.16 19.49c.5.09.68-.22.68-.48v-1.7c-2.78.6-3.37-1.34-3.37-1.34-.45-1.16-1.11-1.47-1.11-1.47-.91-.62.07-.6.07-.6 1 .07 1.53 1.03 1.53 1.03.9 1.52 2.34 1.08 2.91.83.09-.65.35-1.09.63-1.34-2.22-.25-4.55-1.11-4.55-4.94 0-1.09.39-1.98 1.03-2.68-.1-.25-.45-1.27.1-2.65 0 0 .84-.27 2.75 1.02a9.6 9.6 0 0 1 5 0c1.91-1.29 2.75-1.02 2.75-1.02.55 1.38.2 2.4.1 2.65.64.7 1.03 1.59 1.03 2.68 0 3.84-2.34 4.68-4.57 4.93.36.31.68.92.68 1.85v2.74c0 .27.18.58.69.48A10 10 0 0 0 12 2z"/></svg></a><a href="#" aria-label="Amara Liu on LinkedIn" class="relative z-10 grid size-9 place-items-center rounded-lg text-tpc07-mut transition-colors duration-200 after:absolute after:-inset-1 hover:bg-tpc07-acc/10 hover:text-tpc07-acc-ink focus-visible:outline-2 focus-visible:outline-offset-1 focus-visible:outline-tpc07-ring"><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" focusable="false"><path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.75h4v11H3zm6.5 0h3.8v1.5h.06c.53-1 1.83-2.06 3.77-2.06 4.03 0 4.77 2.65 4.77 6.1v5.46h-4v-4.84c0-1.16-.02-2.64-1.61-2.64-1.62 0-1.86 1.26-1.86 2.56v4.92h-4z"/></svg></a></div>
        </article>
      </li>
      <li class="flex">
        <article class="relative flex w-full flex-col items-center rounded-[20px] bg-linear-to-b from-tpc07-card to-tpc07-card2 px-3 pt-6 pb-4 text-center shadow-tpc07-card ring-1 ring-tpc07-line transition-[opacity,filter,translate,scale,box-shadow] duration-400 ease-[cubic-bezier(.2,.8,.2,1)] group-has-[article:hover]/grid:opacity-50 group-has-[article:hover]/grid:saturate-50 hover:-translate-y-2 hover:scale-[1.02] hover:opacity-100! hover:shadow-tpc07-lift hover:saturate-100! hover:ring-tpc07-acc/60 group-has-[:focus-visible]/grid:opacity-50 has-[:focus-visible]:-translate-y-2 has-[:focus-visible]:opacity-100! has-[a[data-profile]:focus-visible]:ring-2 has-[a[data-profile]:focus-visible]:ring-tpc07-ring motion-reduce:transition-[opacity,filter] motion-reduce:hover:translate-y-0 motion-reduce:hover:scale-100 motion-reduce:has-[:focus-visible]:translate-y-0 sm:px-4">
          <span role="img" aria-label="Online" class="absolute top-3.5 right-3.5 grid size-2.5 place-items-center"><span aria-hidden="true" class="absolute inset-0 rounded-full bg-tpc07-acc animate-ping [animation-duration:2s] motion-reduce:animate-none"></span><span class="relative size-2.5 rounded-full bg-tpc07-acc"></span></span>
          <div class="[--h:215] grid size-16 place-items-center rounded-full bg-[conic-gradient(from_calc(var(--h)*1deg),var(--color-tpc07-acc),var(--color-tpc07-acc2),var(--color-tpc07-acc))] p-[2.5px] shadow-tpc07-ava sm:size-[4.5rem]">
            <span aria-hidden="true" class="grid size-full place-items-center rounded-full bg-tpc07-card bg-[linear-gradient(140deg,color-mix(in_oklab,var(--color-tpc07-acc)_16%,transparent),transparent_70%)] font-tpc07-display text-[19px] font-bold tracking-[-0.02em] text-tpc07-acc-ink">DV</span>
          </div>
          <h3 class="mt-3.5 font-tpc07-display text-[15.5px] leading-tight font-bold tracking-[-0.015em] text-balance sm:text-[16.5px]"><a href="#" data-profile class="outline-none after:absolute after:inset-0 after:rounded-[20px]">Deepa Venkatesh</a></h3>
          <p class="mt-1 text-[12.5px] font-semibold text-tpc07-acc-ink">ML Research</p>
          <p class="mt-1 text-[12px] text-tpc07-mut tabular-nums">Bengaluru · UTC+5:30</p>
          <div class="mt-3 flex gap-1"><a href="#" aria-label="Deepa Venkatesh on GitHub" class="relative z-10 grid size-9 place-items-center rounded-lg text-tpc07-mut transition-colors duration-200 after:absolute after:-inset-1 hover:bg-tpc07-acc/10 hover:text-tpc07-acc-ink focus-visible:outline-2 focus-visible:outline-offset-1 focus-visible:outline-tpc07-ring"><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" focusable="false"><path fill="currentColor" d="M12 2a10 10 0 0 0-3.16 19.49c.5.09.68-.22.68-.48v-1.7c-2.78.6-3.37-1.34-3.37-1.34-.45-1.16-1.11-1.47-1.11-1.47-.91-.62.07-.6.07-.6 1 .07 1.53 1.03 1.53 1.03.9 1.52 2.34 1.08 2.91.83.09-.65.35-1.09.63-1.34-2.22-.25-4.55-1.11-4.55-4.94 0-1.09.39-1.98 1.03-2.68-.1-.25-.45-1.27.1-2.65 0 0 .84-.27 2.75 1.02a9.6 9.6 0 0 1 5 0c1.91-1.29 2.75-1.02 2.75-1.02.55 1.38.2 2.4.1 2.65.64.7 1.03 1.59 1.03 2.68 0 3.84-2.34 4.68-4.57 4.93.36.31.68.92.68 1.85v2.74c0 .27.18.58.69.48A10 10 0 0 0 12 2z"/></svg></a><a href="#" aria-label="Deepa Venkatesh on LinkedIn" class="relative z-10 grid size-9 place-items-center rounded-lg text-tpc07-mut transition-colors duration-200 after:absolute after:-inset-1 hover:bg-tpc07-acc/10 hover:text-tpc07-acc-ink focus-visible:outline-2 focus-visible:outline-offset-1 focus-visible:outline-tpc07-ring"><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" focusable="false"><path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.75h4v11H3zm6.5 0h3.8v1.5h.06c.53-1 1.83-2.06 3.77-2.06 4.03 0 4.77 2.65 4.77 6.1v5.46h-4v-4.84c0-1.16-.02-2.64-1.61-2.64-1.62 0-1.86 1.26-1.86 2.56v4.92h-4z"/></svg></a></div>
        </article>
      </li>
      <li class="flex">
        <article class="relative flex w-full flex-col items-center rounded-[20px] bg-linear-to-b from-tpc07-card to-tpc07-card2 px-3 pt-6 pb-4 text-center shadow-tpc07-card ring-1 ring-tpc07-line transition-[opacity,filter,translate,scale,box-shadow] duration-400 ease-[cubic-bezier(.2,.8,.2,1)] group-has-[article:hover]/grid:opacity-50 group-has-[article:hover]/grid:saturate-50 hover:-translate-y-2 hover:scale-[1.02] hover:opacity-100! hover:shadow-tpc07-lift hover:saturate-100! hover:ring-tpc07-acc/60 group-has-[:focus-visible]/grid:opacity-50 has-[:focus-visible]:-translate-y-2 has-[:focus-visible]:opacity-100! has-[a[data-profile]:focus-visible]:ring-2 has-[a[data-profile]:focus-visible]:ring-tpc07-ring motion-reduce:transition-[opacity,filter] motion-reduce:hover:translate-y-0 motion-reduce:hover:scale-100 motion-reduce:has-[:focus-visible]:translate-y-0 sm:px-4">
          <span role="img" aria-label="Online" class="absolute top-3.5 right-3.5 grid size-2.5 place-items-center"><span aria-hidden="true" class="absolute inset-0 rounded-full bg-tpc07-acc animate-ping [animation-duration:2s] motion-reduce:animate-none"></span><span class="relative size-2.5 rounded-full bg-tpc07-acc"></span></span>
          <div class="[--h:120] grid size-16 place-items-center rounded-full bg-[conic-gradient(from_calc(var(--h)*1deg),var(--color-tpc07-acc),var(--color-tpc07-acc2),var(--color-tpc07-acc))] p-[2.5px] shadow-tpc07-ava sm:size-[4.5rem]">
            <span aria-hidden="true" class="grid size-full place-items-center rounded-full bg-tpc07-card bg-[linear-gradient(140deg,color-mix(in_oklab,var(--color-tpc07-acc)_16%,transparent),transparent_70%)] font-tpc07-display text-[19px] font-bold tracking-[-0.02em] text-tpc07-acc-ink">RK</span>
          </div>
          <h3 class="mt-3.5 font-tpc07-display text-[15.5px] leading-tight font-bold tracking-[-0.015em] text-balance sm:text-[16.5px]"><a href="#" data-profile class="outline-none after:absolute after:inset-0 after:rounded-[20px]">Rui Koda</a></h3>
          <p class="mt-1 text-[12.5px] font-semibold text-tpc07-acc-ink">Design Systems</p>
          <p class="mt-1 text-[12px] text-tpc07-mut tabular-nums">Lisbon · UTC+0</p>
          <div class="mt-3 flex gap-1"><a href="#" aria-label="Rui Koda on GitHub" class="relative z-10 grid size-9 place-items-center rounded-lg text-tpc07-mut transition-colors duration-200 after:absolute after:-inset-1 hover:bg-tpc07-acc/10 hover:text-tpc07-acc-ink focus-visible:outline-2 focus-visible:outline-offset-1 focus-visible:outline-tpc07-ring"><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" focusable="false"><path fill="currentColor" d="M12 2a10 10 0 0 0-3.16 19.49c.5.09.68-.22.68-.48v-1.7c-2.78.6-3.37-1.34-3.37-1.34-.45-1.16-1.11-1.47-1.11-1.47-.91-.62.07-.6.07-.6 1 .07 1.53 1.03 1.53 1.03.9 1.52 2.34 1.08 2.91.83.09-.65.35-1.09.63-1.34-2.22-.25-4.55-1.11-4.55-4.94 0-1.09.39-1.98 1.03-2.68-.1-.25-.45-1.27.1-2.65 0 0 .84-.27 2.75 1.02a9.6 9.6 0 0 1 5 0c1.91-1.29 2.75-1.02 2.75-1.02.55 1.38.2 2.4.1 2.65.64.7 1.03 1.59 1.03 2.68 0 3.84-2.34 4.68-4.57 4.93.36.31.68.92.68 1.85v2.74c0 .27.18.58.69.48A10 10 0 0 0 12 2z"/></svg></a><a href="#" aria-label="Rui Koda on LinkedIn" class="relative z-10 grid size-9 place-items-center rounded-lg text-tpc07-mut transition-colors duration-200 after:absolute after:-inset-1 hover:bg-tpc07-acc/10 hover:text-tpc07-acc-ink focus-visible:outline-2 focus-visible:outline-offset-1 focus-visible:outline-tpc07-ring"><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" focusable="false"><path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.75h4v11H3zm6.5 0h3.8v1.5h.06c.53-1 1.83-2.06 3.77-2.06 4.03 0 4.77 2.65 4.77 6.1v5.46h-4v-4.84c0-1.16-.02-2.64-1.61-2.64-1.62 0-1.86 1.26-1.86 2.56v4.92h-4z"/></svg></a></div>
        </article>
      </li>
      <li class="flex">
        <article class="relative flex w-full flex-col items-center rounded-[20px] bg-linear-to-b from-tpc07-card to-tpc07-card2 px-3 pt-6 pb-4 text-center shadow-tpc07-card ring-1 ring-tpc07-line transition-[opacity,filter,translate,scale,box-shadow] duration-400 ease-[cubic-bezier(.2,.8,.2,1)] group-has-[article:hover]/grid:opacity-50 group-has-[article:hover]/grid:saturate-50 hover:-translate-y-2 hover:scale-[1.02] hover:opacity-100! hover:shadow-tpc07-lift hover:saturate-100! hover:ring-tpc07-acc/60 group-has-[:focus-visible]/grid:opacity-50 has-[:focus-visible]:-translate-y-2 has-[:focus-visible]:opacity-100! has-[a[data-profile]:focus-visible]:ring-2 has-[a[data-profile]:focus-visible]:ring-tpc07-ring motion-reduce:transition-[opacity,filter] motion-reduce:hover:translate-y-0 motion-reduce:hover:scale-100 motion-reduce:has-[:focus-visible]:translate-y-0 sm:px-4">
          <span role="img" aria-label="Away" class="absolute top-3.5 right-3.5 grid size-2.5 place-items-center"><span class="relative size-2.5 rounded-full bg-tpc07-away"></span></span>
          <div class="[--h:260] grid size-16 place-items-center rounded-full bg-[conic-gradient(from_calc(var(--h)*1deg),var(--color-tpc07-acc),var(--color-tpc07-acc2),var(--color-tpc07-acc))] p-[2.5px] shadow-tpc07-ava sm:size-[4.5rem]">
            <span aria-hidden="true" class="grid size-full place-items-center rounded-full bg-tpc07-card bg-[linear-gradient(140deg,color-mix(in_oklab,var(--color-tpc07-acc)_16%,transparent),transparent_70%)] font-tpc07-display text-[19px] font-bold tracking-[-0.02em] text-tpc07-acc-ink">MB</span>
          </div>
          <h3 class="mt-3.5 font-tpc07-display text-[15.5px] leading-tight font-bold tracking-[-0.015em] text-balance sm:text-[16.5px]"><a href="#" data-profile class="outline-none after:absolute after:inset-0 after:rounded-[20px]">Marco Bianchi</a></h3>
          <p class="mt-1 text-[12.5px] font-semibold text-tpc07-acc-ink">Platform & DevOps</p>
          <p class="mt-1 text-[12px] text-tpc07-mut tabular-nums">Melbourne · UTC+11</p>
          <div class="mt-3 flex gap-1"><a href="#" aria-label="Marco Bianchi on GitHub" class="relative z-10 grid size-9 place-items-center rounded-lg text-tpc07-mut transition-colors duration-200 after:absolute after:-inset-1 hover:bg-tpc07-acc/10 hover:text-tpc07-acc-ink focus-visible:outline-2 focus-visible:outline-offset-1 focus-visible:outline-tpc07-ring"><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" focusable="false"><path fill="currentColor" d="M12 2a10 10 0 0 0-3.16 19.49c.5.09.68-.22.68-.48v-1.7c-2.78.6-3.37-1.34-3.37-1.34-.45-1.16-1.11-1.47-1.11-1.47-.91-.62.07-.6.07-.6 1 .07 1.53 1.03 1.53 1.03.9 1.52 2.34 1.08 2.91.83.09-.65.35-1.09.63-1.34-2.22-.25-4.55-1.11-4.55-4.94 0-1.09.39-1.98 1.03-2.68-.1-.25-.45-1.27.1-2.65 0 0 .84-.27 2.75 1.02a9.6 9.6 0 0 1 5 0c1.91-1.29 2.75-1.02 2.75-1.02.55 1.38.2 2.4.1 2.65.64.7 1.03 1.59 1.03 2.68 0 3.84-2.34 4.68-4.57 4.93.36.31.68.92.68 1.85v2.74c0 .27.18.58.69.48A10 10 0 0 0 12 2z"/></svg></a><a href="#" aria-label="Marco Bianchi on LinkedIn" class="relative z-10 grid size-9 place-items-center rounded-lg text-tpc07-mut transition-colors duration-200 after:absolute after:-inset-1 hover:bg-tpc07-acc/10 hover:text-tpc07-acc-ink focus-visible:outline-2 focus-visible:outline-offset-1 focus-visible:outline-tpc07-ring"><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" focusable="false"><path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.75h4v11H3zm6.5 0h3.8v1.5h.06c.53-1 1.83-2.06 3.77-2.06 4.03 0 4.77 2.65 4.77 6.1v5.46h-4v-4.84c0-1.16-.02-2.64-1.61-2.64-1.62 0-1.86 1.26-1.86 2.56v4.92h-4z"/></svg></a></div>
        </article>
      </li>
    </ul>
    <p class="mt-8 text-center text-[13.5px] text-tpc07-mut">We're hiring for 3 roles. <a href="#" class="inline-flex min-h-11 items-center gap-1 rounded-md px-1 font-semibold text-tpc07-acc-ink underline decoration-tpc07-acc/40 underline-offset-4 transition-colors hover:decoration-tpc07-acc focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc07-ring">See open positions<svg viewBox="0 0 20 20" width="14" height="14" aria-hidden="true" focusable="false"><path d="M7.5 4.5 13 10l-5.5 5.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></a></p>
  </div>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tpc07-bg: #effaf5;
  --color-tpc07-bg: oklch(0.975 0.012 170);
  --color-tpc07-glow: #b1eed599;
  --color-tpc07-glow: oklch(0.9 0.07 168 / 0.6);
  --color-tpc07-card: #fcfffe;
  --color-tpc07-card: oklch(0.997 0.004 170);
  --color-tpc07-card2: #edfaf5;
  --color-tpc07-card2: oklch(0.975 0.016 168);
  --color-tpc07-ink: #04251f;
  --color-tpc07-ink: oklch(0.24 0.04 178);
  --color-tpc07-mut: #42625a;
  --color-tpc07-mut: oklch(0.47 0.04 176);
  --color-tpc07-line: #d5e6e0;
  --color-tpc07-line: oklch(0.91 0.02 172);
  --color-tpc07-acc: #00ae7b;
  --color-tpc07-acc: oklch(0.66 0.15 165);
  --color-tpc07-acc2: #00a5c3;
  --color-tpc07-acc2: oklch(0.66 0.13 215);
  --color-tpc07-acc-ink: #00664d;
  --color-tpc07-acc-ink: oklch(0.45 0.1 170);
  --color-tpc07-away: #e8a127;
  --color-tpc07-away: oklch(0.76 0.15 75);
  --color-tpc07-ring: #007e5e;
  --color-tpc07-ring: oklch(0.52 0.12 170);
  --font-tpc07-sans: 'Manrope', system-ui, sans-serif;
  --font-tpc07-display: 'Bricolage Grotesque', 'Manrope', system-ui, sans-serif;
  --shadow-tpc07-card: 0 1px 2px oklch(0.3 0.05 175 / 0.06), 0 12px 28px -18px oklch(0.35 0.08 175 / 0.35);
  --shadow-tpc07-lift: 0 2px 4px oklch(0.3 0.05 175 / 0.06), 0 28px 50px -20px oklch(0.6 0.15 165 / 0.45);
  --shadow-tpc07-ava: 0 8px 18px -8px oklch(0.6 0.15 165 / 0.55);
}
/* Root rule: the full-bleed contract, stated in CSS as well as in the markup's utilities. */

.tpc-07 {
  width: 100%;
  min-height: 100svh;
}
/* Dark palette: the same tokens re-pointed, so every utility (and every /opacity modifier) follows. */

@media (prefers-color-scheme: dark) {
  .tpc-07:not([data-theme="light"]) {
    --color-tpc07-bg: #03120e;
    --color-tpc07-bg: oklch(0.165 0.024 178);
    --color-tpc07-glow: #003f2e80;
    --color-tpc07-glow: oklch(0.32 0.08 172 / 0.5);
    --color-tpc07-card: #071d18;
    --color-tpc07-card: oklch(0.21 0.03 176);
    --color-tpc07-card2: #041713;
    --color-tpc07-card2: oklch(0.185 0.028 178);
    --color-tpc07-ink: #ecf6f2;
    --color-tpc07-ink: oklch(0.965 0.012 170);
    --color-tpc07-mut: #98baae;
    --color-tpc07-mut: oklch(0.76 0.04 172);
    --color-tpc07-line: #1c3630;
    --color-tpc07-line: oklch(0.31 0.035 176);
    --color-tpc07-acc: #00d097;
    --color-tpc07-acc: oklch(0.76 0.16 165);
    --color-tpc07-acc2: #07bfde;
    --color-tpc07-acc2: oklch(0.74 0.13 215);
    --color-tpc07-acc-ink: #72e4bc;
    --color-tpc07-acc-ink: oklch(0.84 0.12 168);
    --color-tpc07-away: #efb146;
    --color-tpc07-away: oklch(0.8 0.14 78);
    --color-tpc07-ring: #58d8ae;
    --color-tpc07-ring: oklch(0.8 0.13 168);
  }
}

.tpc-07[data-theme="dark"] {
  --color-tpc07-bg: #03120e;
  --color-tpc07-bg: oklch(0.165 0.024 178);
  --color-tpc07-glow: #003f2e80;
  --color-tpc07-glow: oklch(0.32 0.08 172 / 0.5);
  --color-tpc07-card: #071d18;
  --color-tpc07-card: oklch(0.21 0.03 176);
  --color-tpc07-card2: #041713;
  --color-tpc07-card2: oklch(0.185 0.028 178);
  --color-tpc07-ink: #ecf6f2;
  --color-tpc07-ink: oklch(0.965 0.012 170);
  --color-tpc07-mut: #98baae;
  --color-tpc07-mut: oklch(0.76 0.04 172);
  --color-tpc07-line: #1c3630;
  --color-tpc07-line: oklch(0.31 0.035 176);
  --color-tpc07-acc: #00d097;
  --color-tpc07-acc: oklch(0.76 0.16 165);
  --color-tpc07-acc2: #07bfde;
  --color-tpc07-acc2: oklch(0.74 0.13 215);
  --color-tpc07-acc-ink: #72e4bc;
  --color-tpc07-acc-ink: oklch(0.84 0.12 168);
  --color-tpc07-away: #efb146;
  --color-tpc07-away: oklch(0.8 0.14 78);
  --color-tpc07-ring: #58d8ae;
  --color-tpc07-ring: oklch(0.8 0.13 168);
}
```
