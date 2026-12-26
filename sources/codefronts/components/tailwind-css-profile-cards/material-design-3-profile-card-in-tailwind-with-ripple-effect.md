---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-profile-cards/material-design-3-profile-card-in-tailwind-with-ripple-effect/"
title: "Material Design 3 Profile Card in Tailwind with Ripple Effect"
section: "components"
category: "tailwind-css-profile-cards"
category_name: "Tailwind CSS Profile Cards"
description: "A Material 3 (Material You) profile card with tonal surfaces, a squircle avatar, suggestion chips, a FAB and a tonal Follow button &mdash; every one of them…"
has_js: "true"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Material Design 3 Profile Card in Tailwind with Ripple Effect
Source: https://codefronts.com/components/tailwind-css-profile-cards/material-design-3-profile-card-in-tailwind-with-ripple-effect/

A Material 3 (Material You) profile card with tonal surfaces, a squircle avatar, suggestion chips, a FAB and a tonal Follow button &mdash; every one of them spawning an ink ripple from the exact pointer position. The script never creates elements or touches class names: it writes the touch point into --tpc14-x/y/s and re-sets data-rippling, and a group-data-rippling:animate-tpc14-rip utility does the rest. Keyboard presses ripple from the centre.
## HTML
```html
<section class="tpc-14 w-full min-h-svh grid place-items-center bg-tpc14-bg px-5 py-14 font-tpc14-sans text-tpc14-ink antialiased" aria-label="Material Design 3 profile card with ripple effect demo">
  <article id="tpc-14-card" class="w-full max-w-[22rem] overflow-hidden rounded-[28px] bg-tpc14-surf shadow-tpc14-1" aria-labelledby="tpc-14-name">
    <div class="flex h-24 items-start justify-end bg-tpc14-pri-c bg-[radial-gradient(120%_140%_at_100%_0%,var(--color-tpc14-ter-c),transparent_60%)] p-2">
      <button type="button" data-ripple aria-label="More options" class="group/rip relative grid size-12 cursor-pointer place-items-center overflow-hidden rounded-full text-tpc14-on-pri-c before:absolute before:inset-0 before:bg-current before:opacity-0 before:transition-opacity hover:before:opacity-8 focus-visible:outline-3 focus-visible:outline-offset-[-3px] focus-visible:outline-tpc14-pri focus-visible:before:opacity-12"><span aria-hidden="true" class="pointer-events-none absolute top-(--tpc14-y) left-(--tpc14-x) size-(--tpc14-s) -translate-x-1/2 -translate-y-1/2 scale-0 rounded-full bg-current opacity-0 group-data-rippling/rip:animate-tpc14-rip motion-reduce:hidden"></span><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" focusable="false" class="relative"><circle cx="12" cy="5.5" r="1.8" fill="currentColor"/><circle cx="12" cy="12" r="1.8" fill="currentColor"/><circle cx="12" cy="18.5" r="1.8" fill="currentColor"/></svg></button>
    </div>
    <div class="px-6 pb-4">
      <button type="button" data-ripple aria-label="View Liam O'Brien's profile photo" class="group/rip relative -mt-12 grid size-24 cursor-pointer place-items-center overflow-hidden rounded-[28px] bg-tpc14-pri text-[30px] font-semibold tracking-[-0.01em] text-tpc14-on-pri ring-4 ring-tpc14-surf before:absolute before:inset-0 before:bg-current before:opacity-0 before:transition-opacity hover:before:opacity-8 focus-visible:outline-3 focus-visible:outline-offset-2 focus-visible:outline-tpc14-pri focus-visible:before:opacity-12"><span aria-hidden="true" class="pointer-events-none absolute top-(--tpc14-y) left-(--tpc14-x) size-(--tpc14-s) -translate-x-1/2 -translate-y-1/2 scale-0 rounded-full bg-current opacity-0 group-data-rippling/rip:animate-tpc14-rip motion-reduce:hidden"></span><span aria-hidden="true">LO</span></button>
      <h3 id="tpc-14-name" class="mt-4 text-[24px] leading-8 font-medium tracking-[-0.005em]">Liam O'Brien</h3>
      <p class="text-[14px] leading-5 tracking-[0.015em] text-tpc14-mut">Android Developer &middot; Dublin</p>
      <dl class="mt-4 flex gap-6 text-[12px] tracking-[0.03em] text-tpc14-mut">
        <div class="flex flex-col-reverse"><dt>Apps shipped</dt><dd class="text-[16px] font-medium text-tpc14-ink tabular-nums">14</dd></div>
        <div class="flex flex-col-reverse"><dt>Play rating</dt><dd class="text-[16px] font-medium text-tpc14-ink tabular-nums">4.8 <span aria-hidden="true" class="text-tpc14-ter">&#9733;</span></dd></div>
        <div class="flex flex-col-reverse"><dt>Followers</dt><dd class="text-[16px] font-medium text-tpc14-ink tabular-nums">3.1k</dd></div>
      </dl>
      <ul class="mt-5 flex flex-wrap gap-1.5" aria-label="Skills">
        <li class="inline-flex h-8 items-center gap-1.5 rounded-lg border border-tpc14-outline px-2.5 text-[12.5px] font-medium tracking-[0.01em] text-tpc14-mut"><svg viewBox="0 0 20 20" width="14" height="14" aria-hidden="true" focusable="false" class="text-tpc14-pri"><path d="M4 4h12L10 10l6 6H4z" fill="currentColor"/></svg>Kotlin</li>
        <li class="inline-flex h-8 items-center gap-1.5 rounded-lg border border-tpc14-outline px-2.5 text-[12.5px] font-medium tracking-[0.01em] text-tpc14-mut"><svg viewBox="0 0 20 20" width="14" height="14" aria-hidden="true" focusable="false" class="text-tpc14-pri"><path d="M10 3l6 3.5v7L10 17l-6-3.5v-7z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>Compose</li>
        <li class="inline-flex h-8 items-center gap-1.5 rounded-lg border border-tpc14-outline px-2.5 text-[12.5px] font-medium tracking-[0.01em] text-tpc14-mut"><svg viewBox="0 0 20 20" width="14" height="14" aria-hidden="true" focusable="false" class="text-tpc14-pri"><circle cx="10" cy="10" r="6" fill="currentColor"/></svg>Material 3</li>
      </ul>
      <a href="#tpc-14-name" data-ripple class="group/rip relative mt-5 flex min-h-16 items-center gap-3.5 overflow-hidden rounded-2xl bg-tpc14-surf-hi px-3.5 py-3 text-tpc14-ink before:absolute before:inset-0 before:bg-current before:opacity-0 before:transition-opacity hover:before:opacity-8 focus-visible:outline-3 focus-visible:outline-offset-2 focus-visible:outline-tpc14-pri focus-visible:before:opacity-12"><span aria-hidden="true" class="pointer-events-none absolute top-(--tpc14-y) left-(--tpc14-x) size-(--tpc14-s) -translate-x-1/2 -translate-y-1/2 scale-0 rounded-full bg-current opacity-0 group-data-rippling/rip:animate-tpc14-rip motion-reduce:hidden"></span><span aria-hidden="true" class="relative grid size-11 shrink-0 place-items-center rounded-xl bg-tpc14-ter text-tpc14-surf"><svg viewBox="0 0 24 24" width="22" height="22" focusable="false"><path d="M3 19l6-10 4 6 2.5-3.5L21 19z" fill="currentColor"/><circle cx="17" cy="6.5" r="2" fill="currentColor"/></svg></span><span class="relative min-w-0 flex-1"><span class="block text-[11.5px] font-medium tracking-[0.04em] text-tpc14-mut uppercase">Pinned app</span><span class="block truncate text-[15px] font-medium">Trailcast Hiking Maps</span><span class="block text-[12.5px] text-tpc14-mut tabular-nums">120k installs &middot; 4.9 rating</span></span><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" focusable="false" class="relative shrink-0 text-tpc14-mut"><path d="M7.5 4.5 13 10l-5.5 5.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
      <div class="mt-5 flex items-center gap-3">
        <button type="button" data-ripple data-follow aria-pressed="false" class="group/rip relative inline-flex h-12 flex-1 cursor-pointer items-center justify-center gap-2 overflow-hidden rounded-full bg-tpc14-sec-c px-6 text-[14px] font-medium tracking-[0.01em] text-tpc14-on-sec-c transition-colors duration-200 before:absolute before:inset-0 before:bg-current before:opacity-0 before:transition-opacity hover:before:opacity-8 hover:shadow-tpc14-1 focus-visible:outline-3 focus-visible:outline-offset-2 focus-visible:outline-tpc14-pri focus-visible:before:opacity-12 aria-pressed:bg-tpc14-pri aria-pressed:text-tpc14-on-pri motion-reduce:transition-none"><span aria-hidden="true" class="pointer-events-none absolute top-(--tpc14-y) left-(--tpc14-x) size-(--tpc14-s) -translate-x-1/2 -translate-y-1/2 scale-0 rounded-full bg-current opacity-0 group-data-rippling/rip:animate-tpc14-rip motion-reduce:hidden"></span><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" focusable="false" class="relative group-aria-pressed/rip:hidden"><path d="M10 4.5v11M4.5 10h11" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" focusable="false" class="relative hidden group-aria-pressed/rip:block"><path d="M4.5 10.5l3.5 3.5 7.5-8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="relative group-aria-pressed/rip:hidden">Follow</span><span class="relative hidden group-aria-pressed/rip:inline">Following</span></button>
        <button type="button" data-ripple data-fab aria-label="Add Liam to contacts" class="group/rip relative grid size-14 shrink-0 cursor-pointer place-items-center overflow-hidden rounded-2xl bg-tpc14-pri-c text-tpc14-on-pri-c shadow-tpc14-3 transition-shadow duration-200 before:absolute before:inset-0 before:bg-current before:opacity-0 before:transition-opacity hover:shadow-tpc14-1 hover:before:opacity-8 focus-visible:outline-3 focus-visible:outline-offset-2 focus-visible:outline-tpc14-pri focus-visible:before:opacity-12 motion-reduce:transition-none"><span aria-hidden="true" class="pointer-events-none absolute top-(--tpc14-y) left-(--tpc14-x) size-(--tpc14-s) -translate-x-1/2 -translate-y-1/2 scale-0 rounded-full bg-current opacity-0 group-data-rippling/rip:animate-tpc14-rip motion-reduce:hidden"></span><svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false" class="relative"><path d="M9.5 11a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7zM3 19.5c.6-3.2 3.2-5 6.5-5s5.9 1.8 6.5 5M19 8v6M16 11h6" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"/></svg></button>
      </div>
      <p data-status role="status" aria-live="polite" class="mt-2 min-h-5 text-[12.5px] tracking-[0.02em] text-tpc14-mut"></p>
    </div>
  </article>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tpc14-bg: #f4eff8;
  --color-tpc14-bg: oklch(0.959 0.013 311);
  --color-tpc14-surf: #fef7ff;
  --color-tpc14-surf: oklch(0.984 0.013 322);
  --color-tpc14-surf-hi: #ece6f0;
  --color-tpc14-surf-hi: oklch(0.933 0.015 312);
  --color-tpc14-ink: #1d1b20;
  --color-tpc14-ink: oklch(0.227 0.01 304);
  --color-tpc14-mut: #49454f;
  --color-tpc14-mut: oklch(0.398 0.017 304);
  --color-tpc14-outline: #cac4d0;
  --color-tpc14-outline: oklch(0.829 0.018 308);
  --color-tpc14-pri: #6750a4;
  --color-tpc14-pri: oklch(0.496 0.13 294);
  --color-tpc14-on-pri: #ffffff;
  --color-tpc14-on-pri: oklch(1 0 0);
  --color-tpc14-pri-c: #eaddff;
  --color-tpc14-pri-c: oklch(0.918 0.048 303);
  --color-tpc14-on-pri-c: #21005d;
  --color-tpc14-on-pri-c: oklch(0.242 0.14 286);
  --color-tpc14-sec-c: #e8def8;
  --color-tpc14-sec-c: oklch(0.916 0.037 303);
  --color-tpc14-on-sec-c: #1d192b;
  --color-tpc14-on-sec-c: oklch(0.227 0.035 294);
  --color-tpc14-ter: #7d5260;
  --color-tpc14-ter: oklch(0.49 0.061 358);
  --color-tpc14-ter-c: #ffd8e4;
  --color-tpc14-ter-c: oklch(0.918 0.046 358);
  --font-tpc14-sans: 'Roboto Flex', Roboto, system-ui, sans-serif;
  --shadow-tpc14-1: 0 1px 2px #0000004d, 0 1px 3px 1px #00000026;
  --shadow-tpc14-3: 0 4px 8px 3px #00000026, 0 1px 3px #0000004d;
  --animate-tpc14-rip: tpc14-rip 0.55s cubic-bezier(0.2, 0, 0, 1);

  @keyframes tpc14-rip {
    from {
      scale: 0;
      opacity: 0.24;
    }

    to {
      scale: 1;
      opacity: 0;
    }
  }
}
/* Root rule: the full-bleed contract, stated in CSS as well as in the markup's utilities. */

.tpc-14 {
  width: 100%;
  min-height: 100svh;
}

@media (prefers-color-scheme: dark) {
  .tpc-14:not([data-theme="light"]) {
    --color-tpc14-bg: #0f0d13;
    --color-tpc14-bg: oklch(0.164 0.013 300);
    --color-tpc14-surf: #1d1b20;
    --color-tpc14-surf: oklch(0.227 0.01 304);
    --color-tpc14-surf-hi: #2b2930;
    --color-tpc14-surf-hi: oklch(0.286 0.013 299);
    --color-tpc14-ink: #e6e0e9;
    --color-tpc14-ink: oklch(0.914 0.014 315);
    --color-tpc14-mut: #cac4d0;
    --color-tpc14-mut: oklch(0.829 0.018 308);
    --color-tpc14-outline: #49454f;
    --color-tpc14-outline: oklch(0.398 0.017 304);
    --color-tpc14-pri: #d0bcff;
    --color-tpc14-pri: oklch(0.835 0.095 298);
    --color-tpc14-on-pri: #381e72;
    --color-tpc14-on-pri: oklch(0.325 0.135 291);
    --color-tpc14-pri-c: #4f378b;
    --color-tpc14-pri-c: oklch(0.41 0.134 293);
    --color-tpc14-on-pri-c: #eaddff;
    --color-tpc14-on-pri-c: oklch(0.918 0.048 303);
    --color-tpc14-sec-c: #4a4458;
    --color-tpc14-sec-c: oklch(0.401 0.034 299);
    --color-tpc14-on-sec-c: #e8def8;
    --color-tpc14-on-sec-c: oklch(0.916 0.037 303);
    --color-tpc14-ter: #efb8c8;
    --color-tpc14-ter: oklch(0.837 0.067 359);
    --color-tpc14-ter-c: #633b48;
    --color-tpc14-ter-c: oklch(0.404 0.059 359);
  }
}

.tpc-14[data-theme="dark"] {
  --color-tpc14-bg: #0f0d13;
  --color-tpc14-bg: oklch(0.164 0.013 300);
  --color-tpc14-surf: #1d1b20;
  --color-tpc14-surf: oklch(0.227 0.01 304);
  --color-tpc14-surf-hi: #2b2930;
  --color-tpc14-surf-hi: oklch(0.286 0.013 299);
  --color-tpc14-ink: #e6e0e9;
  --color-tpc14-ink: oklch(0.914 0.014 315);
  --color-tpc14-mut: #cac4d0;
  --color-tpc14-mut: oklch(0.829 0.018 308);
  --color-tpc14-outline: #49454f;
  --color-tpc14-outline: oklch(0.398 0.017 304);
  --color-tpc14-pri: #d0bcff;
  --color-tpc14-pri: oklch(0.835 0.095 298);
  --color-tpc14-on-pri: #381e72;
  --color-tpc14-on-pri: oklch(0.325 0.135 291);
  --color-tpc14-pri-c: #4f378b;
  --color-tpc14-pri-c: oklch(0.41 0.134 293);
  --color-tpc14-on-pri-c: #eaddff;
  --color-tpc14-on-pri-c: oklch(0.918 0.048 303);
  --color-tpc14-sec-c: #4a4458;
  --color-tpc14-sec-c: oklch(0.401 0.034 299);
  --color-tpc14-on-sec-c: #e8def8;
  --color-tpc14-on-sec-c: oklch(0.916 0.037 303);
  --color-tpc14-ter: #efb8c8;
  --color-tpc14-ter: oklch(0.837 0.067 359);
  --color-tpc14-ter-c: #633b48;
  --color-tpc14-ter-c: oklch(0.404 0.059 359);
}
```

## JavaScript
```js
(() => {
  const card = document.getElementById('tpc-14-card');
  if (!card || card.dataset.wired) return;
  card.dataset.wired = '1';
  const status = card.querySelector('[data-status]');
  const say = (msg) => { if (status) status.textContent = msg; };

  const ripple = (host, cx, cy) => {
    const r = host.getBoundingClientRect();
    const x = cx == null ? r.width / 2 : cx - r.left;
    const y = cy == null ? r.height / 2 : cy - r.top;
    const s = Math.hypot(Math.max(x, r.width - x), Math.max(y, r.height - y)) * 2;
    host.style.setProperty('--tpc14-x', x + 'px');
    host.style.setProperty('--tpc14-y', y + 'px');
    host.style.setProperty('--tpc14-s', s + 'px');
    host.removeAttribute('data-rippling');
    void host.offsetWidth;
    host.setAttribute('data-rippling', '');
  };

  card.querySelectorAll('[data-ripple]').forEach((host) => {
    host.addEventListener('pointerdown', (e) => ripple(host, e.clientX, e.clientY));
    host.addEventListener('keydown', (e) => {
      if ((e.key === 'Enter' || e.key === ' ') && !e.repeat) ripple(host);
    });
    host.addEventListener('animationend', () => host.removeAttribute('data-rippling'));
  });

  const follow = card.querySelector('[data-follow]');
  if (follow) follow.addEventListener('click', () => {
    const on = follow.getAttribute('aria-pressed') !== 'true';
    follow.setAttribute('aria-pressed', String(on));
    say(on ? 'You are now following Liam.' : 'You unfollowed Liam.');
  });

  const fab = card.querySelector('[data-fab]');
  if (fab) fab.addEventListener('click', () => say('Liam O\'Brien was added to your contacts.'));
})();
```
