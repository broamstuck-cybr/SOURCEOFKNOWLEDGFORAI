---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-profile-cards/tailwind-css-tabbed-profile-card-with-about-skills-and-contact/"
title: "Tailwind CSS Tabbed Profile Card with About, Skills and Contact"
section: "components"
category: "tailwind-css-profile-cards"
category_name: "Tailwind CSS Profile Cards"
description: "An app-style developer profile with About, Skills and Contact tabs switched by pure CSS: a native radio group drives a gradient pill that slides under the…"
has_js: "false"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS Tabbed Profile Card with About, Skills and Contact
Source: https://codefronts.com/components/tailwind-css-profile-cards/tailwind-css-tabbed-profile-card-with-about-skills-and-contact/

An app-style developer profile with About, Skills and Contact tabs switched by pure CSS: a native radio group drives a gradient pill that slides under the active tab, and the panes cross-fade in place. One has-[#tpc-15-t2:checked]:[--tpc15-i:1] on the card writes the tab index into a custom property the pill multiplies by, and panes stack in a single grid cell, so the card is always as tall as its tallest pane &mdash; no fixed min-height. Arrow keys switch tabs for free.
## HTML
```html
<section class="tpc-15 w-full min-h-svh grid place-items-center bg-tpc15-bg bg-[radial-gradient(60%_50%_at_50%_0%,var(--color-tpc15-glow),transparent_70%)] px-5 py-14 font-tpc15-sans text-tpc15-ink antialiased" aria-label="Tabbed profile card with About, Skills and Contact tabs demo">
  <article class="group/card w-full max-w-[23rem] rounded-3xl bg-tpc15-card p-5 shadow-tpc15-card ring-1 ring-tpc15-line [--tpc15-i:0] has-[#tpc-15-t2:checked]:[--tpc15-i:1] has-[#tpc-15-t3:checked]:[--tpc15-i:2] sm:p-6" aria-labelledby="tpc-15-name">
    <header class="flex items-center gap-4">
      <div class="relative shrink-0">
        <div class="grid size-16 place-items-center rounded-[20px] bg-linear-145 from-tpc15-acc to-tpc15-acc2 text-[21px] font-extrabold tracking-[-0.02em] text-white shadow-tpc15-pill" role="img" aria-label="Mateo Alvarez">MA</div>
        <span aria-hidden="true" class="absolute -right-0.5 -bottom-0.5 size-4 rounded-full bg-tpc15-ok ring-[3px] ring-tpc15-card"></span>
      </div>
      <div class="min-w-0">
        <h3 id="tpc-15-name" class="text-[20px] leading-tight font-bold tracking-[-0.02em]">Mateo Alvarez</h3>
        <p class="mt-0.5 text-[13.5px] text-tpc15-mut">Staff Full-Stack Engineer</p>
        <p class="mt-1.5 inline-flex items-center gap-1.5 rounded-full bg-tpc15-ok/10 px-2 py-0.5 text-[11.5px] font-semibold text-tpc15-ok">Open to contracts</p>
      </div>
    </header>
    <div role="radiogroup" aria-label="Profile section" class="relative mt-5 grid grid-cols-3 rounded-2xl bg-tpc15-well p-1 ring-1 ring-tpc15-line">
      <span aria-hidden="true" class="absolute top-1 bottom-1 left-1 w-[calc((100%-0.5rem)/3)] translate-x-[calc(var(--tpc15-i)*100%)] rounded-xl bg-linear-135 from-tpc15-acc to-tpc15-acc2 shadow-tpc15-pill transition-[translate] duration-400 ease-[cubic-bezier(.4,1.3,.5,1)] motion-reduce:transition-none"></span>
      <label class="relative z-10 flex min-h-11 cursor-pointer items-center justify-center gap-1.5 rounded-xl text-[13.5px] font-semibold text-tpc15-mut transition-colors duration-300 hover:text-tpc15-ink has-checked:text-white has-focus-visible:outline-2 has-focus-visible:outline-offset-2 has-focus-visible:outline-tpc15-ring"><input type="radio" name="tpc-15-tab" id="tpc-15-t1" class="sr-only" checked><svg viewBox="0 0 20 20" width="15" height="15" aria-hidden="true" focusable="false"><circle cx="10" cy="7" r="3.2" fill="none" stroke="currentColor" stroke-width="1.7"/><path d="M4 16.5c.8-3 3.2-4.5 6-4.5s5.2 1.5 6 4.5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>About</label>
      <label class="relative z-10 flex min-h-11 cursor-pointer items-center justify-center gap-1.5 rounded-xl text-[13.5px] font-semibold text-tpc15-mut transition-colors duration-300 hover:text-tpc15-ink has-checked:text-white has-focus-visible:outline-2 has-focus-visible:outline-offset-2 has-focus-visible:outline-tpc15-ring"><input type="radio" name="tpc-15-tab" id="tpc-15-t2" class="sr-only"><svg viewBox="0 0 20 20" width="15" height="15" aria-hidden="true" focusable="false"><path d="M4 16V10M10 16V4M16 16v-8" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"/></svg>Skills</label>
      <label class="relative z-10 flex min-h-11 cursor-pointer items-center justify-center gap-1.5 rounded-xl text-[13.5px] font-semibold text-tpc15-mut transition-colors duration-300 hover:text-tpc15-ink has-checked:text-white has-focus-visible:outline-2 has-focus-visible:outline-offset-2 has-focus-visible:outline-tpc15-ring"><input type="radio" name="tpc-15-tab" id="tpc-15-t3" class="sr-only"><svg viewBox="0 0 20 20" width="15" height="15" aria-hidden="true" focusable="false"><path d="M3.5 5.5h13v9h-13zM3.5 6l6.5 5 6.5-5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>Contact</label>
    </div>
    <div class="mt-5 grid">
      <div role="group" aria-label="About" class="invisible translate-y-2 opacity-0 transition-[opacity,translate,visibility] duration-300 [grid-area:1/1] group-has-[#tpc-15-t1:checked]/card:visible group-has-[#tpc-15-t1:checked]/card:translate-y-0 group-has-[#tpc-15-t1:checked]/card:opacity-100 motion-reduce:transition-none">
        <p class="text-[14px] leading-relaxed text-tpc15-ink/85 text-pretty">Building resilient systems for 8 years. I care about clean APIs, observability and mentoring the next wave of engineers.</p>
        <dl class="mt-4 grid grid-cols-3 gap-2 text-center">
          <div class="grid gap-0.5 rounded-xl bg-tpc15-well py-2.5 ring-1 ring-tpc15-line"><dt class="order-2 text-[11px] text-tpc15-mut">Projects</dt><dd class="text-[16px] font-bold tabular-nums">31</dd></div>
          <div class="grid gap-0.5 rounded-xl bg-tpc15-well py-2.5 ring-1 ring-tpc15-line"><dt class="order-2 text-[11px] text-tpc15-mut">Uptime SLO</dt><dd class="text-[16px] font-bold tabular-nums">99.95%</dd></div>
          <div class="grid gap-0.5 rounded-xl bg-tpc15-well py-2.5 ring-1 ring-tpc15-line"><dt class="order-2 text-[11px] text-tpc15-mut">Replies in</dt><dd class="text-[16px] font-bold tabular-nums">&lt;2h</dd></div>
        </dl>
        <p class="mt-4 flex items-center gap-2 text-[12.5px] text-tpc15-mut"><svg viewBox="0 0 20 20" width="14" height="14" aria-hidden="true" focusable="false" class="shrink-0"><path d="M10 17.5s5.5-4.8 5.5-9a5.5 5.5 0 0 0-11 0c0 4.2 5.5 9 5.5 9z" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="10" cy="8.5" r="1.8" fill="currentColor"/></svg>Lisbon, PT &middot; works UTC&minus;5 to UTC+2</p>
      </div>
      <div role="group" aria-label="Skills" class="invisible translate-y-2 opacity-0 transition-[opacity,translate,visibility] duration-300 [grid-area:1/1] group-has-[#tpc-15-t2:checked]/card:visible group-has-[#tpc-15-t2:checked]/card:translate-y-0 group-has-[#tpc-15-t2:checked]/card:opacity-100 motion-reduce:transition-none">
        <ul class="grid gap-3.5">
          <li><div class="flex justify-between text-[13px]"><span class="font-semibold">TypeScript</span><span class="font-tpc15-mono text-[12px] text-tpc15-mut tabular-nums">92%</span></div><div aria-hidden="true" class="mt-1.5 h-2 overflow-hidden rounded-full bg-tpc15-well ring-1 ring-tpc15-line"><div class="h-full w-(--v) rounded-full bg-linear-to-r from-tpc15-acc to-tpc15-acc2 [--v:92%]"></div></div></li>
          <li><div class="flex justify-between text-[13px]"><span class="font-semibold">PostgreSQL</span><span class="font-tpc15-mono text-[12px] text-tpc15-mut tabular-nums">85%</span></div><div aria-hidden="true" class="mt-1.5 h-2 overflow-hidden rounded-full bg-tpc15-well ring-1 ring-tpc15-line"><div class="h-full w-(--v) rounded-full bg-linear-to-r from-tpc15-acc to-tpc15-acc2 [--v:85%]"></div></div></li>
          <li><div class="flex justify-between text-[13px]"><span class="font-semibold">Go</span><span class="font-tpc15-mono text-[12px] text-tpc15-mut tabular-nums">78%</span></div><div aria-hidden="true" class="mt-1.5 h-2 overflow-hidden rounded-full bg-tpc15-well ring-1 ring-tpc15-line"><div class="h-full w-(--v) rounded-full bg-linear-to-r from-tpc15-acc to-tpc15-acc2 [--v:78%]"></div></div></li>
          <li><div class="flex justify-between text-[13px]"><span class="font-semibold">Kubernetes</span><span class="font-tpc15-mono text-[12px] text-tpc15-mut tabular-nums">70%</span></div><div aria-hidden="true" class="mt-1.5 h-2 overflow-hidden rounded-full bg-tpc15-well ring-1 ring-tpc15-line"><div class="h-full w-(--v) rounded-full bg-linear-to-r from-tpc15-acc to-tpc15-acc2 [--v:70%]"></div></div></li>
        </ul>
      </div>
      <div role="group" aria-label="Contact" class="invisible translate-y-2 opacity-0 transition-[opacity,translate,visibility] duration-300 [grid-area:1/1] group-has-[#tpc-15-t3:checked]/card:visible group-has-[#tpc-15-t3:checked]/card:translate-y-0 group-has-[#tpc-15-t3:checked]/card:opacity-100 motion-reduce:transition-none">
        <ul class="grid gap-2">
          <li><a href="mailto:[email protected]" class="group/ln flex min-h-11 items-center gap-3 rounded-xl bg-tpc15-well px-3 text-[13.5px] ring-1 ring-tpc15-line transition-colors hover:bg-tpc15-acc/8 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc15-ring"><svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false" class="shrink-0 text-tpc15-acc-ink"><path d="M3.5 5.5h13v9h-13zM3.5 6l6.5 5 6.5-5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg><span class="min-w-0 flex-1 truncate">[email protected]</span><span aria-hidden="true" class="text-tpc15-mut transition-transform group-hover/ln:translate-x-0.5">&rarr;</span></a></li>
          <li><a href="tel:+351210182277" class="group/ln flex min-h-11 items-center gap-3 rounded-xl bg-tpc15-well px-3 text-[13.5px] ring-1 ring-tpc15-line transition-colors hover:bg-tpc15-acc/8 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc15-ring"><svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false" class="shrink-0 text-tpc15-acc-ink"><rect x="6" y="2.5" width="8" height="15" rx="2" fill="none" stroke="currentColor" stroke-width="1.7"/><path d="M9 14.5h2" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg><span class="min-w-0 flex-1 truncate tabular-nums">+351 21 018 2277</span><span aria-hidden="true" class="text-tpc15-mut transition-transform group-hover/ln:translate-x-0.5">&rarr;</span></a></li>
          <li><a href="https://mateo.dev" class="group/ln flex min-h-11 items-center gap-3 rounded-xl bg-tpc15-well px-3 text-[13.5px] ring-1 ring-tpc15-line transition-colors hover:bg-tpc15-acc/8 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc15-ring"><svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false" class="shrink-0 text-tpc15-acc-ink"><circle cx="10" cy="10" r="7" fill="none" stroke="currentColor" stroke-width="1.7"/><path d="M3 10h14M10 3c2 2.2 2.8 4.5 2.8 7s-.8 4.8-2.8 7c-2-2.2-2.8-4.5-2.8-7S8 5.2 10 3z" fill="none" stroke="currentColor" stroke-width="1.5"/></svg><span class="min-w-0 flex-1 truncate">mateo.dev</span><span aria-hidden="true" class="text-tpc15-mut transition-transform group-hover/ln:translate-x-0.5">&rarr;</span></a></li>
        </ul>
      </div>
    </div>
  </article>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tpc15-bg: #f4f2ff;
  --color-tpc15-bg: oklch(0.966 0.017 293);
  --color-tpc15-glow: #b9a6ff66;
  --color-tpc15-glow: oklch(0.775 0.126 293 / 0.4);
  --color-tpc15-card: #ffffff;
  --color-tpc15-card: oklch(1 0 0);
  --color-tpc15-ink: #1a1530;
  --color-tpc15-ink: oklch(0.218 0.052 290);
  --color-tpc15-mut: #5b5476;
  --color-tpc15-mut: oklch(0.466 0.055 294);
  --color-tpc15-line: #e6e1f5;
  --color-tpc15-line: oklch(0.92 0.027 297);
  --color-tpc15-well: #f3f0fb;
  --color-tpc15-well: oklch(0.961 0.015 299);
  --color-tpc15-acc: #6d4aff;
  --color-tpc15-acc: oklch(0.562 0.251 284);
  --color-tpc15-acc2: #9333ea;
  --color-tpc15-acc2: oklch(0.558 0.252 302);
  --color-tpc15-acc-ink: #5b34e6;
  --color-tpc15-acc-ink: oklch(0.498 0.246 283);
  --color-tpc15-ok: #0f7a52;
  --color-tpc15-ok: oklch(0.514 0.11 161);
  --color-tpc15-ring: #6d4aff;
  --color-tpc15-ring: oklch(0.562 0.251 284);
  --font-tpc15-sans: 'Figtree', system-ui, sans-serif;
  --font-tpc15-mono: 'Geist Mono', ui-monospace, monospace;
  --shadow-tpc15-card: 0 1px 2px #1a15300f, 0 28px 60px -28px #4c2fc259;
  --shadow-tpc15-pill: 0 6px 16px -6px #6d4affb3, inset 0 1px 0 #ffffff47;
}
/* Root rule: the full-bleed contract, stated in CSS as well as in the markup's utilities. */

.tpc-15 {
  width: 100%;
  min-height: 100svh;
}

@media (prefers-color-scheme: dark) {
  .tpc-15:not([data-theme="light"]) {
    --color-tpc15-bg: #0c0b12;
    --color-tpc15-bg: oklch(0.154 0.015 291);
    --color-tpc15-glow: #4a2fb64d;
    --color-tpc15-glow: oklch(0.431 0.198 283 / 0.3);
    --color-tpc15-card: #15131f;
    --color-tpc15-card: oklch(0.195 0.024 292);
    --color-tpc15-ink: #eeecf7;
    --color-tpc15-ink: oklch(0.948 0.015 294);
    --color-tpc15-mut: #aaa3c4;
    --color-tpc15-mut: oklch(0.732 0.048 295);
    --color-tpc15-line: #29243d;
    --color-tpc15-line: oklch(0.278 0.046 292);
    --color-tpc15-well: #0f0d18;
    --color-tpc15-well: oklch(0.167 0.023 292);
    --color-tpc15-acc-ink: #b9a6ff;
    --color-tpc15-acc-ink: oklch(0.775 0.126 293);
    --color-tpc15-ok: #4ade9f;
    --color-tpc15-ok: oklch(0.807 0.155 161);
    --color-tpc15-ring: #b9a6ff;
    --color-tpc15-ring: oklch(0.775 0.126 293);
  }
}

.tpc-15[data-theme="dark"] {
  --color-tpc15-bg: #0c0b12;
  --color-tpc15-bg: oklch(0.154 0.015 291);
  --color-tpc15-glow: #4a2fb64d;
  --color-tpc15-glow: oklch(0.431 0.198 283 / 0.3);
  --color-tpc15-card: #15131f;
  --color-tpc15-card: oklch(0.195 0.024 292);
  --color-tpc15-ink: #eeecf7;
  --color-tpc15-ink: oklch(0.948 0.015 294);
  --color-tpc15-mut: #aaa3c4;
  --color-tpc15-mut: oklch(0.732 0.048 295);
  --color-tpc15-line: #29243d;
  --color-tpc15-line: oklch(0.278 0.046 292);
  --color-tpc15-well: #0f0d18;
  --color-tpc15-well: oklch(0.167 0.023 292);
  --color-tpc15-acc-ink: #b9a6ff;
  --color-tpc15-acc-ink: oklch(0.775 0.126 293);
  --color-tpc15-ok: #4ade9f;
  --color-tpc15-ok: oklch(0.807 0.155 161);
  --color-tpc15-ring: #b9a6ff;
  --color-tpc15-ring: oklch(0.775 0.126 293);
}
```
