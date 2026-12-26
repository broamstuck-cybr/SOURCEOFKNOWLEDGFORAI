---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-profile-cards/discord-style-profile-card-in-tailwind-css-with-online-status/"
title: "Discord-Style Profile Card in Tailwind CSS with Online Status"
section: "components"
category: "tailwind-css-profile-cards"
category_name: "Tailwind CSS Profile Cards"
description: "A gaming-community profile popout in the Discord mould: a drifting colour banner, an avatar cut out of the banner edge with an online presence dot, a badge…"
has_js: "false"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Discord-Style Profile Card in Tailwind CSS with Online Status
Source: https://codefronts.com/components/tailwind-css-profile-cards/discord-style-profile-card-in-tailwind-css-with-online-status/

A gaming-community profile popout in the Discord mould: a drifting colour banner, an avatar cut out of the banner edge with an online presence dot, a badge tray, a custom status, a now-playing activity panel, colour-coded roles and a message composer. Role colours come from one arbitrary property each &mdash; [--c:…] read by bg-(--c) and shadow-(color:--c)/20 &mdash; and the whole card re-themes between a crisp light popout and the familiar near-black dark one.
## HTML
```html
<section class="tpc-09 w-full min-h-svh grid place-items-center bg-tpc09-bg px-4 py-14 font-tpc09-sans text-tpc09-ink antialiased" aria-label="Discord-style profile card in Tailwind CSS with online status demo">
  <article aria-labelledby="tpc-09-name" class="w-full max-w-[22.5rem] overflow-hidden rounded-[20px] bg-tpc09-card shadow-tpc09-card ring-1 ring-tpc09-line">
    <div aria-hidden="true" class="relative h-[7.5rem] bg-[radial-gradient(circle_at_20%_30%,var(--color-tpc09-ban1),transparent_60%),radial-gradient(circle_at_80%_60%,var(--color-tpc09-ban2),transparent_60%),linear-gradient(120deg,var(--color-tpc09-ban3),var(--color-tpc09-ban3))] bg-size-[200%_200%] animate-tpc09-drift motion-reduce:animate-none">
      <div class="absolute inset-0 bg-[radial-gradient(oklch(1_0_0/0.35)_1px,transparent_1.5px)] bg-size-[14px_14px] opacity-40 mask-b-from-10%"></div>
    </div>
    <div class="relative px-5 pb-5">
      <div class="flex items-end justify-between">
        <div class="relative -mt-12 size-[5.75rem] shrink-0 rounded-full bg-tpc09-card p-1.5">
          <div aria-hidden="true" class="grid size-full place-items-center rounded-full bg-linear-to-br from-tpc09-blurple to-tpc09-pink font-tpc09-display text-[26px] font-bold text-white">KV</div>
          <span role="img" aria-label="Online" class="absolute right-0.5 bottom-0.5 size-6 rounded-full bg-tpc09-online ring-[5px] ring-tpc09-card"></span>
        </div>
        <ul aria-label="Badges" class="mb-1 flex gap-0.5 rounded-lg bg-tpc09-panel p-1 ring-1 ring-tpc09-line">
          <li><span role="img" aria-label="Early Supporter" title="Early Supporter" class="grid size-7 place-items-center rounded-md text-(--b) [--b:var(--color-tpc09-blurple)]"><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" focusable="false"><path fill="currentColor" d="M10 2.5 12.2 7l4.8.6-3.5 3.4.9 4.8L10 13.5l-4.4 2.3.9-4.8L3 7.6 7.8 7z"/></svg></span></li>
          <li><span role="img" aria-label="Active Developer" title="Active Developer" class="grid size-7 place-items-center rounded-md text-(--b) [--b:var(--color-tpc09-online)]"><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" focusable="false"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" d="m7 6-4 4 4 4M13 6l4 4-4 4"/></svg></span></li>
          <li><span role="img" aria-label="Server Booster" title="Server Booster" class="grid size-7 place-items-center rounded-md text-(--b) [--b:var(--color-tpc09-pink)]"><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" focusable="false"><path fill="currentColor" d="M10 2 15.5 8 10 18 4.5 8z" opacity=".9"/><path fill="#fff" fill-opacity=".45" d="M10 2 12.2 8H7.8z"/></svg></span></li>
        </ul>
      </div>
      <div class="mt-3">
        <h3 id="tpc-09-name" class="font-tpc09-display text-[22px] leading-tight font-bold tracking-[-0.01em]">Kai Voronov</h3>
        <p class="mt-0.5 flex flex-wrap items-center gap-x-1.5 text-[13.5px] text-tpc09-mut"><span class="font-medium text-tpc09-ink">kai_void</span><span aria-hidden="true">·</span><span>he/him</span></p>
        <p class="mt-2.5 inline-flex max-w-full items-center gap-2 rounded-lg bg-tpc09-panel px-2.5 py-1.5 text-[13px] text-tpc09-ink ring-1 ring-tpc09-line"><svg viewBox="0 0 20 20" width="15" height="15" aria-hidden="true" focusable="false" class="shrink-0 text-tpc09-blurple"><path fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" d="M3.5 13v-2.5a6.5 6.5 0 0 1 13 0V13"/><rect x="2.5" y="11.5" width="4" height="5" rx="1.5" fill="currentColor"/><rect x="13.5" y="11.5" width="4" height="5" rx="1.5" fill="currentColor"/></svg><span class="truncate">shipping the shader patch tonight</span></p>
      </div>
      <div class="mt-4 rounded-2xl bg-tpc09-panel p-3.5 ring-1 ring-tpc09-line">
        <h4 class="text-[11px] font-bold tracking-[0.12em] text-tpc09-mut uppercase">Playing a game</h4>
        <div class="mt-2.5 flex items-center gap-3">
          <div aria-hidden="true" class="relative grid size-14 shrink-0 place-items-center overflow-hidden rounded-xl bg-linear-to-br from-tpc09-ban3 via-tpc09-blurple to-tpc09-pink shadow-tpc09-art">
            <svg viewBox="0 0 24 24" width="26" height="26"><path fill="none" stroke="#fff" stroke-width="1.6" stroke-linejoin="round" d="M4 18 9 6l3 7 2-4 6 9z"/></svg>
            <span class="absolute right-1 bottom-1 size-3 rounded-[4px] bg-tpc09-online ring-2 ring-tpc09-panel"></span>
          </div>
          <div class="min-w-0">
            <p class="truncate text-[14px] font-semibold">Neon Drift 2099</p>
            <p class="truncate text-[12.5px] text-tpc09-mut">Night City · Act II, Ranked</p>
            <p class="mt-0.5 inline-flex items-center gap-1 text-[12.5px] font-medium text-tpc09-online-ink tabular-nums"><svg viewBox="0 0 20 20" width="12" height="12" aria-hidden="true" focusable="false"><path fill="currentColor" d="M5 3.5v13L16 10z"/></svg>1:42:07 elapsed</p>
          </div>
        </div>
      </div>
      <dl class="mt-4 grid grid-cols-2 gap-3 text-[13px]">
        <div><dt class="text-[11px] font-bold tracking-[0.12em] text-tpc09-mut uppercase">Member since</dt><dd class="mt-1 tabular-nums">Mar 14, 2019</dd></div>
        <div><dt class="text-[11px] font-bold tracking-[0.12em] text-tpc09-mut uppercase">Mutual servers</dt><dd class="mt-1 tabular-nums">6 servers</dd></div>
      </dl>
      <div class="mt-4">
        <h4 class="text-[11px] font-bold tracking-[0.12em] text-tpc09-mut uppercase">Roles</h4>
        <ul class="mt-2 flex flex-wrap gap-1.5">
          <li class="inline-flex items-center gap-1.5 rounded-md bg-tpc09-panel px-2 py-1 text-[12px] font-medium text-tpc09-ink ring-1 ring-tpc09-line ring-inset [--c:var(--color-tpc09-blurple)]"><span aria-hidden="true" class="size-2.5 rounded-full bg-(--c) shadow-[0_0_0_3px] shadow-(color:--c)/20"></span>Developer</li>
          <li class="inline-flex items-center gap-1.5 rounded-md bg-tpc09-panel px-2 py-1 text-[12px] font-medium text-tpc09-ink ring-1 ring-tpc09-line ring-inset [--c:var(--color-tpc09-pink)]"><span aria-hidden="true" class="size-2.5 rounded-full bg-(--c) shadow-[0_0_0_3px] shadow-(color:--c)/20"></span>Artist</li>
          <li class="inline-flex items-center gap-1.5 rounded-md bg-tpc09-panel px-2 py-1 text-[12px] font-medium text-tpc09-ink ring-1 ring-tpc09-line ring-inset [--c:var(--color-tpc09-online)]"><span aria-hidden="true" class="size-2.5 rounded-full bg-(--c) shadow-[0_0_0_3px] shadow-(color:--c)/20"></span>Moderator</li>
          <li class="inline-flex items-center gap-1.5 rounded-md bg-tpc09-panel px-2 py-1 text-[12px] font-medium text-tpc09-ink ring-1 ring-tpc09-line ring-inset [--c:var(--color-tpc09-amber)]"><span aria-hidden="true" class="size-2.5 rounded-full bg-(--c) shadow-[0_0_0_3px] shadow-(color:--c)/20"></span>Beta tester</li>
        </ul>
      </div>
      <div role="group" aria-label="Send a direct message" class="mt-5 flex items-center gap-1 rounded-xl bg-tpc09-panel p-1 ring-1 ring-tpc09-line transition-shadow focus-within:ring-2 focus-within:ring-tpc09-ring">
        <label for="tpc-09-msg" class="sr-only">Message @kai_void</label>
        <input id="tpc-09-msg" type="text" autocomplete="off" placeholder="Message @kai_void" class="h-10 min-w-0 flex-1 bg-transparent px-2.5 text-[14px] text-tpc09-ink outline-none placeholder:text-tpc09-mut">
        <button type="button" aria-label="Send message" class="grid size-11 shrink-0 place-items-center rounded-lg bg-tpc09-blurple text-white shadow-tpc09-btn transition-[filter,scale] duration-200 hover:brightness-110 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc09-ring active:scale-95 motion-reduce:transition-none"><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" focusable="false"><path fill="currentColor" d="M3.2 3.4a.6.6 0 0 1 .8-.7l13 6.7a.7.7 0 0 1 0 1.2L4 17.3a.6.6 0 0 1-.8-.7l1.5-5.4L11 10 4.7 8.8z"/></svg></button>
      </div>
    </div>
  </article>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tpc09-bg: #eef0f6;
  --color-tpc09-bg: oklch(0.955 0.008 275);
  --color-tpc09-card: #fefeff;
  --color-tpc09-card: oklch(0.998 0.002 275);
  --color-tpc09-panel: #f1f2f7;
  --color-tpc09-panel: oklch(0.962 0.007 275);
  --color-tpc09-ink: #1f212b;
  --color-tpc09-ink: oklch(0.25 0.02 275);
  --color-tpc09-mut: #565a69;
  --color-tpc09-mut: oklch(0.47 0.025 275);
  --color-tpc09-line: #dddfe6;
  --color-tpc09-line: oklch(0.905 0.01 275);
  --color-tpc09-blurple: #5758df;
  --color-tpc09-blurple: oklch(0.54 0.2 277);
  --color-tpc09-pink: #e03694;
  --color-tpc09-pink: oklch(0.62 0.22 352);
  --color-tpc09-ban1: #686eee;
  --color-tpc09-ban1: oklch(0.6 0.19 277);
  --color-tpc09-ban2: #ef58a5;
  --color-tpc09-ban2: oklch(0.68 0.2 352);
  --color-tpc09-ban3: #5b3291;
  --color-tpc09-ban3: oklch(0.42 0.15 300);
  --color-tpc09-online: #17a750;
  --color-tpc09-online: oklch(0.64 0.17 150);
  --color-tpc09-amber: #eba42c;
  --color-tpc09-amber: oklch(0.77 0.15 75);
  --color-tpc09-online-ink: #007938;
  --color-tpc09-online-ink: oklch(0.5 0.14 152);
  --color-tpc09-acc-ink: #4845ca;
  --color-tpc09-acc-ink: oklch(0.48 0.2 277);
  --color-tpc09-ring: #5758df;
  --color-tpc09-ring: oklch(0.54 0.2 277);
  --font-tpc09-sans: 'Figtree', system-ui, sans-serif;
  --font-tpc09-display: 'Outfit', 'Figtree', system-ui, sans-serif;
  --shadow-tpc09-card: 0 1px 2px oklch(0.25 0.03 275 / 0.08), 0 24px 56px -24px oklch(0.3 0.08 277 / 0.35);
  --shadow-tpc09-art: 0 8px 18px -8px oklch(0.5 0.2 300 / 0.6);
  --shadow-tpc09-btn: 0 6px 14px -6px oklch(0.54 0.2 277 / 0.7), inset 0 1px 0 oklch(1 0 0 / 0.2);
  --animate-tpc09-drift: tpc09-drift 12s ease-in-out infinite;

  @keyframes tpc09-drift {
    0%,
        100% {
      background-position: 0% 0%;
    }

    50% {
      background-position: 100% 100%;
    }
  }
}
/* Root rule: the full-bleed contract, stated in CSS as well as in the markup's utilities. */

.tpc-09 {
  width: 100%;
  min-height: 100svh;
}
/* Dark palette: the same tokens re-pointed, so every utility (and every /opacity modifier) follows. */

@media (prefers-color-scheme: dark) {
  .tpc-09:not([data-theme="light"]) {
    --color-tpc09-bg: #1f2025;
    --color-tpc09-bg: oklch(0.245 0.01 275);
    --color-tpc09-card: #0f1014;
    --color-tpc09-card: oklch(0.175 0.008 275);
    --color-tpc09-panel: #1d1e23;
    --color-tpc09-panel: oklch(0.235 0.01 275);
    --color-tpc09-ink: #eff0f4;
    --color-tpc09-ink: oklch(0.955 0.006 275);
    --color-tpc09-mut: #aeb1bb;
    --color-tpc09-mut: oklch(0.76 0.015 275);
    --color-tpc09-line: #2c2d34;
    --color-tpc09-line: oklch(0.3 0.012 275);
    --color-tpc09-blurple: #6d74f5;
    --color-tpc09-blurple: oklch(0.62 0.19 277);
    --color-tpc09-pink: #f252a6;
    --color-tpc09-pink: oklch(0.68 0.21 352);
    --color-tpc09-ban1: #5354d3;
    --color-tpc09-ban1: oklch(0.52 0.19 277);
    --color-tpc09-ban2: #ce2d87;
    --color-tpc09-ban2: oklch(0.58 0.21 352);
    --color-tpc09-ban3: #38185f;
    --color-tpc09-ban3: oklch(0.3 0.12 300);
    --color-tpc09-online: #49de78;
    --color-tpc09-online: oklch(0.8 0.19 150);
    --color-tpc09-amber: #f3b94c;
    --color-tpc09-amber: oklch(0.82 0.14 80);
    --color-tpc09-online-ink: #49de78;
    --color-tpc09-online-ink: oklch(0.8 0.19 150);
    --color-tpc09-acc-ink: #b3beff;
    --color-tpc09-acc-ink: oklch(0.82 0.1 277);
    --color-tpc09-ring: #a4b0ff;
    --color-tpc09-ring: oklch(0.78 0.12 277);
  }
}

.tpc-09[data-theme="dark"] {
  --color-tpc09-bg: #1f2025;
  --color-tpc09-bg: oklch(0.245 0.01 275);
  --color-tpc09-card: #0f1014;
  --color-tpc09-card: oklch(0.175 0.008 275);
  --color-tpc09-panel: #1d1e23;
  --color-tpc09-panel: oklch(0.235 0.01 275);
  --color-tpc09-ink: #eff0f4;
  --color-tpc09-ink: oklch(0.955 0.006 275);
  --color-tpc09-mut: #aeb1bb;
  --color-tpc09-mut: oklch(0.76 0.015 275);
  --color-tpc09-line: #2c2d34;
  --color-tpc09-line: oklch(0.3 0.012 275);
  --color-tpc09-blurple: #6d74f5;
  --color-tpc09-blurple: oklch(0.62 0.19 277);
  --color-tpc09-pink: #f252a6;
  --color-tpc09-pink: oklch(0.68 0.21 352);
  --color-tpc09-ban1: #5354d3;
  --color-tpc09-ban1: oklch(0.52 0.19 277);
  --color-tpc09-ban2: #ce2d87;
  --color-tpc09-ban2: oklch(0.58 0.21 352);
  --color-tpc09-ban3: #38185f;
  --color-tpc09-ban3: oklch(0.3 0.12 300);
  --color-tpc09-online: #49de78;
  --color-tpc09-online: oklch(0.8 0.19 150);
  --color-tpc09-amber: #f3b94c;
  --color-tpc09-amber: oklch(0.82 0.14 80);
  --color-tpc09-online-ink: #49de78;
  --color-tpc09-online-ink: oklch(0.8 0.19 150);
  --color-tpc09-acc-ink: #b3beff;
  --color-tpc09-acc-ink: oklch(0.82 0.1 277);
  --color-tpc09-ring: #a4b0ff;
  --color-tpc09-ring: oklch(0.78 0.12 277);
}
```
