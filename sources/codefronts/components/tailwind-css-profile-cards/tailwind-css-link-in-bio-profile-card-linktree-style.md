---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-profile-cards/tailwind-css-link-in-bio-profile-card-linktree-style/"
title: "Tailwind CSS Link in Bio Profile Card (Linktree Style)"
section: "components"
category: "tailwind-css-profile-cards"
category_name: "Tailwind CSS Profile Cards"
description: "A Linktree-style creator page in a phone frame: a conic-gradient ring around the avatar, handle and bio, a featured gradient link for the newest drop, three…"
has_js: "false"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS Link in Bio Profile Card (Linktree Style)
Source: https://codefronts.com/components/tailwind-css-profile-cards/tailwind-css-link-in-bio-profile-card-linktree-style/

A Linktree-style creator page in a phone frame: a conic-gradient ring around the avatar, handle and bio, a featured gradient link for the newest drop, three more 56px link rows that cascade in with per-row [animation-delay:…], and a row of labelled social icons. The shared row style is one Tailwind v4 @utility tpc18-link, so adding a link is one short line of markup.
## HTML
```html
<section class="tpc-18 w-full min-h-svh grid place-items-center bg-tpc18-bg bg-[radial-gradient(60%_50%_at_50%_10%,var(--color-tpc18-glow),transparent_72%)] px-4 py-12 font-tpc18-sans text-tpc18-ink antialiased" aria-label="Tailwind CSS link in bio profile card, Linktree style, demo">
  <div class="w-full max-w-[23rem] rounded-[2.9rem] bg-tpc18-frame p-2.5 shadow-tpc18-phone ring-1 ring-white/10">
    <div class="relative overflow-hidden rounded-[2.4rem] bg-tpc18-screen bg-[radial-gradient(120%_45%_at_50%_0%,var(--color-tpc18-halo),transparent_70%)] px-5 pt-12 pb-7 text-center">
      <span aria-hidden="true" class="absolute top-3 left-1/2 h-6 w-24 -translate-x-1/2 rounded-full bg-tpc18-frame"></span>

      <div class="mx-auto w-fit rounded-full bg-[conic-gradient(from_200deg,var(--color-tpc18-acc),var(--color-tpc18-acc2),var(--color-tpc18-acc))] p-[6px] shadow-tpc18-avatar">
        <span role="img" aria-label="Zoe Winters" class="grid size-[5.25rem] place-items-center rounded-full bg-linear-to-br from-tpc18-acc to-tpc18-acc2 font-tpc18-display text-[1.6rem] font-bold text-white ring-[3px] ring-tpc18-screen">ZW</span>
      </div>
      <h2 class="mt-4 font-tpc18-display text-[1.375rem] leading-tight font-bold tracking-[-0.02em]">Zoe Winters</h2>
      <p class="mt-0.5 text-[13.5px] font-medium text-tpc18-acc-ink">@zoemakes</p>
      <p class="mx-auto mt-2.5 max-w-[17rem] text-[13.5px] leading-relaxed text-pretty text-tpc18-mut">Illustrator &amp; zine maker in Leeds. Risograph prints, slow comics and too much coffee.</p>
      <p class="mt-3 inline-flex items-center gap-1.5 rounded-full bg-tpc18-tile px-2.5 py-1 text-[12px] font-medium text-tpc18-mut ring-1 ring-tpc18-line"><span aria-hidden="true" class="size-1.5 rounded-full bg-tpc18-live shadow-[0_0_0_3px] shadow-tpc18-live/25"></span>Open for commissions</p>

      <nav aria-label="Zoe's links" class="mt-6">
        <ul class="grid gap-2.5 text-left">
          <li class="animate-tpc18-in [animation-delay:80ms] motion-reduce:animate-none"><a href="#" data-featured class="group/l tpc18-link bg-linear-to-r from-tpc18-acc to-tpc18-acc2 text-white shadow-tpc18-featured ring-0 hover:ring-0"><span aria-hidden="true" class="grid size-9 shrink-0 place-items-center rounded-xl bg-tpc18-acc/10 text-tpc18-acc-ink group-data-featured/l:bg-white/18 group-data-featured/l:text-white"><svg viewBox="0 0 20 20" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 4.5h9a3 3 0 0 1 3 3v8H7a3 3 0 0 1-3-3z"/><path d="M7.5 8.5h5M7.5 11.5h3"/></svg></span><span class="min-w-0"><span class="block truncate">Issue 07: Night Buses</span><span class="block text-[12px] font-normal text-white/85">New zine · 40 risograph copies</span></span><svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" class="ms-auto shrink-0 opacity-60 transition-[translate,opacity] duration-200 group-hover/l:translate-x-0.5 group-hover/l:opacity-100 motion-reduce:transition-none"><path d="M6 14 14 6m-6.5 0H14v6.5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg></a></li>
          <li class="animate-tpc18-in [animation-delay:160ms] motion-reduce:animate-none"><a href="#" class="group/l tpc18-link"><span aria-hidden="true" class="grid size-9 shrink-0 place-items-center rounded-xl bg-tpc18-acc/10 text-tpc18-acc-ink group-data-featured/l:bg-white/18 group-data-featured/l:text-white"><svg viewBox="0 0 20 20" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3.5" width="14" height="13" rx="2.5"/><circle cx="7.5" cy="8" r="1.5"/><path d="m17 13-4-4-7.5 7.5"/></svg></span><span class="truncate">Illustration portfolio</span><svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" class="ms-auto shrink-0 opacity-60 transition-[translate,opacity] duration-200 group-hover/l:translate-x-0.5 group-hover/l:opacity-100 motion-reduce:transition-none"><path d="M6 14 14 6m-6.5 0H14v6.5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg></a></li>
          <li class="animate-tpc18-in [animation-delay:240ms] motion-reduce:animate-none"><a href="#" class="group/l tpc18-link"><span aria-hidden="true" class="grid size-9 shrink-0 place-items-center rounded-xl bg-tpc18-acc/10 text-tpc18-acc-ink group-data-featured/l:bg-white/18 group-data-featured/l:text-white"><svg viewBox="0 0 20 20" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="2.5" y="4.5" width="15" height="11" rx="3"/><path d="m8.5 8 4 2-4 2z" fill="currentColor"/></svg></span><span class="truncate">Process videos on YouTube</span><svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" class="ms-auto shrink-0 opacity-60 transition-[translate,opacity] duration-200 group-hover/l:translate-x-0.5 group-hover/l:opacity-100 motion-reduce:transition-none"><path d="M6 14 14 6m-6.5 0H14v6.5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg></a></li>
          <li class="animate-tpc18-in [animation-delay:320ms] motion-reduce:animate-none"><a href="#" class="group/l tpc18-link"><span aria-hidden="true" class="grid size-9 shrink-0 place-items-center rounded-xl bg-tpc18-acc/10 text-tpc18-acc-ink group-data-featured/l:bg-white/18 group-data-featured/l:text-white"><svg viewBox="0 0 20 20" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 8h10v4.5a4 4 0 0 1-4 4H8a4 4 0 0 1-4-4z"/><path d="M14 9h1a2 2 0 0 1 0 4h-1M7 2.5v3M10 2.5v3"/></svg></span><span class="truncate">Buy me a coffee</span><svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" class="ms-auto shrink-0 opacity-60 transition-[translate,opacity] duration-200 group-hover/l:translate-x-0.5 group-hover/l:opacity-100 motion-reduce:transition-none"><path d="M6 14 14 6m-6.5 0H14v6.5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg></a></li>
        </ul>
      </nav>

      <ul class="mt-6 flex justify-center gap-2.5 animate-tpc18-in [animation-delay:400ms] motion-reduce:animate-none" aria-label="Social profiles">
        <li><a href="#" aria-label="Zoe on Instagram" class="grid size-11 place-items-center rounded-2xl bg-tpc18-tile text-tpc18-ink ring-1 ring-tpc18-line transition-[background-color,color,translate] duration-200 hover:-translate-y-0.5 hover:bg-tpc18-acc/12 hover:text-tpc18-acc-ink focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc18-ring motion-reduce:transition-none motion-reduce:hover:translate-y-0"><svg viewBox="0 0 20 20" width="19" height="19" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="14" height="14" rx="4"/><circle cx="10" cy="10" r="3.2"/><circle cx="14.2" cy="5.8" r=".6" fill="currentColor"/></svg></a></li>
        <li><a href="#" aria-label="Zoe on X" class="grid size-11 place-items-center rounded-2xl bg-tpc18-tile text-tpc18-ink ring-1 ring-tpc18-line transition-[background-color,color,translate] duration-200 hover:-translate-y-0.5 hover:bg-tpc18-acc/12 hover:text-tpc18-acc-ink focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc18-ring motion-reduce:transition-none motion-reduce:hover:translate-y-0"><svg viewBox="0 0 20 20" width="19" height="19" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 4l12 12M16 4 4 16"/></svg></a></li>
        <li><a href="#" aria-label="Zoe on TikTok" class="grid size-11 place-items-center rounded-2xl bg-tpc18-tile text-tpc18-ink ring-1 ring-tpc18-line transition-[background-color,color,translate] duration-200 hover:-translate-y-0.5 hover:bg-tpc18-acc/12 hover:text-tpc18-acc-ink focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc18-ring motion-reduce:transition-none motion-reduce:hover:translate-y-0"><svg viewBox="0 0 20 20" width="19" height="19" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M11 3v9.5a3 3 0 1 1-3-3"/><path d="M11 3c.4 2.2 1.9 3.6 4.5 3.8"/></svg></a></li>
        <li><a href="#" aria-label="Email Zoe" class="grid size-11 place-items-center rounded-2xl bg-tpc18-tile text-tpc18-ink ring-1 ring-tpc18-line transition-[background-color,color,translate] duration-200 hover:-translate-y-0.5 hover:bg-tpc18-acc/12 hover:text-tpc18-acc-ink focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc18-ring motion-reduce:transition-none motion-reduce:hover:translate-y-0"><svg viewBox="0 0 20 20" width="19" height="19" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="2.5" y="4.5" width="15" height="11" rx="2.5"/><path d="m3.5 6 6.5 5 6.5-5"/></svg></a></li>
      </ul>
      <p class="mt-6 text-[11.5px] text-tpc18-mut tabular-nums">12.4k followers · 318 zines shipped</p>
    </div>
  </div>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tpc18-bg: #fceef7;
  --color-tpc18-bg: oklch(0.962 0.02 340);
  --color-tpc18-glow: #ffc3e4b3;
  --color-tpc18-glow: oklch(0.88 0.08 345 / 0.7);
  --color-tpc18-frame: #2a1c28;
  --color-tpc18-frame: oklch(0.25 0.03 330);
  --color-tpc18-screen: #fff9fe;
  --color-tpc18-screen: oklch(0.99 0.01 340);
  --color-tpc18-halo: #ffb3dbbf;
  --color-tpc18-halo: oklch(0.86 0.11 350 / 0.75);
  --color-tpc18-tile: #fbeff7;
  --color-tpc18-tile: oklch(0.965 0.016 340);
  --color-tpc18-ink: #2c162a;
  --color-tpc18-ink: oklch(0.24 0.05 330);
  --color-tpc18-mut: #6e546b;
  --color-tpc18-mut: oklch(0.48 0.05 330);
  --color-tpc18-line: #edd7e4;
  --color-tpc18-line: oklch(0.9 0.03 340);
  --color-tpc18-acc: #cd277e;
  --color-tpc18-acc: oklch(0.57 0.21 355);
  --color-tpc18-acc2: #8038d1;
  --color-tpc18-acc2: oklch(0.52 0.22 300);
  --color-tpc18-acc-ink: #ae1a69;
  --color-tpc18-acc-ink: oklch(0.5 0.19 355);
  --color-tpc18-ring: #c32777;
  --color-tpc18-ring: oklch(0.55 0.2 355);
  --color-tpc18-live: #009956;
  --color-tpc18-live: oklch(0.6 0.15 155);
  --font-tpc18-sans: 'DM Sans', system-ui, sans-serif;
  --font-tpc18-display: 'Sora', 'DM Sans', system-ui, sans-serif;
  --shadow-tpc18-phone: 0 2px 4px oklch(0.2 0.05 330 / 0.12), 0 40px 80px -30px oklch(0.3 0.12 345 / 0.55);
  --shadow-tpc18-avatar: 0 14px 34px -12px oklch(0.57 0.21 355 / 0.7);
  --shadow-tpc18-featured: inset 0 1px 0 oklch(1 0 0 / 0.25), 0 12px 26px -12px oklch(0.55 0.22 330 / 0.85);
  --animate-tpc18-in: tpc18-in 0.6s cubic-bezier(0.16, 1, 0.3, 1) both;

  @keyframes tpc18-in {
    from {
      opacity: 0;
      translate: 0 14px;
    }
  }
}
/* Root rule: the full-bleed contract, stated in CSS as well as in the markup's utilities, so the
   stage is sized before the browser build compiles. */

.tpc-18 {
  width: 100%;
  min-height: 100svh;
}
/* The tap target shared by every link row: one @utility instead of the same 30 classes four times. */

@utility tpc18-link {
  @apply flex min-h-14 w-full items-center gap-3 rounded-2xl bg-tpc18-tile px-3 py-2.5 text-[14.5px] font-semibold text-tpc18-ink ring-1 ring-tpc18-line transition-[scale,background-color,box-shadow,color] duration-200 ease-[cubic-bezier(.16,1,.3,1)] hover:scale-[1.02] hover:bg-tpc18-acc/8 hover:ring-tpc18-acc/45 active:scale-[0.99] focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc18-ring motion-reduce:transition-none motion-reduce:hover:scale-100;
}
/* Dark "peony night": plum screen, pink halo, pastel accent ink; the featured gradient keeps its stops so white text stays above 4.5:1. */

@media (prefers-color-scheme: dark) {
  .tpc-18:not([data-theme="light"]) {
    --color-tpc18-bg: #110610;
    --color-tpc18-bg: oklch(0.145 0.03 330);
    --color-tpc18-glow: #4e123980;
    --color-tpc18-glow: oklch(0.3 0.1 345 / 0.5);
    --color-tpc18-frame: #392637;
    --color-tpc18-frame: oklch(0.3 0.04 330);
    --color-tpc18-screen: #1f0e1d;
    --color-tpc18-screen: oklch(0.195 0.04 330);
    --color-tpc18-halo: #89115180;
    --color-tpc18-halo: oklch(0.42 0.16 355 / 0.5);
    --color-tpc18-tile: #2e192c;
    --color-tpc18-tile: oklch(0.25 0.045 330);
    --color-tpc18-ink: #faf3f7;
    --color-tpc18-ink: oklch(0.97 0.01 340);
    --color-tpc18-mut: #ceafca;
    --color-tpc18-mut: oklch(0.79 0.05 330);
    --color-tpc18-line: #493147;
    --color-tpc18-line: oklch(0.35 0.05 330);
    --color-tpc18-acc: #cd277e;
    --color-tpc18-acc: oklch(0.57 0.21 355);
    --color-tpc18-acc2: #8038d1;
    --color-tpc18-acc2: oklch(0.52 0.22 300);
    --color-tpc18-acc-ink: #ffa6cb;
    --color-tpc18-acc-ink: oklch(0.83 0.12 355);
    --color-tpc18-ring: #ffa0c8;
    --color-tpc18-ring: oklch(0.82 0.13 355);
    --color-tpc18-live: #4ed589;
    --color-tpc18-live: oklch(0.78 0.16 155);
  }
}

.tpc-18[data-theme="dark"] {
  --color-tpc18-bg: #110610;
  --color-tpc18-bg: oklch(0.145 0.03 330);
  --color-tpc18-glow: #4e123980;
  --color-tpc18-glow: oklch(0.3 0.1 345 / 0.5);
  --color-tpc18-frame: #392637;
  --color-tpc18-frame: oklch(0.3 0.04 330);
  --color-tpc18-screen: #1f0e1d;
  --color-tpc18-screen: oklch(0.195 0.04 330);
  --color-tpc18-halo: #89115180;
  --color-tpc18-halo: oklch(0.42 0.16 355 / 0.5);
  --color-tpc18-tile: #2e192c;
  --color-tpc18-tile: oklch(0.25 0.045 330);
  --color-tpc18-ink: #faf3f7;
  --color-tpc18-ink: oklch(0.97 0.01 340);
  --color-tpc18-mut: #ceafca;
  --color-tpc18-mut: oklch(0.79 0.05 330);
  --color-tpc18-line: #493147;
  --color-tpc18-line: oklch(0.35 0.05 330);
  --color-tpc18-acc: #cd277e;
  --color-tpc18-acc: oklch(0.57 0.21 355);
  --color-tpc18-acc2: #8038d1;
  --color-tpc18-acc2: oklch(0.52 0.22 300);
  --color-tpc18-acc-ink: #ffa6cb;
  --color-tpc18-acc-ink: oklch(0.83 0.12 355);
  --color-tpc18-ring: #ffa0c8;
  --color-tpc18-ring: oklch(0.82 0.13 355);
  --color-tpc18-live: #4ed589;
  --color-tpc18-live: oklch(0.78 0.16 155);
}
```
