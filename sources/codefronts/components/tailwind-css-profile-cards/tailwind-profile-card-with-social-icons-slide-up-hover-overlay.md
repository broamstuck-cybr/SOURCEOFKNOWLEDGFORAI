---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-profile-cards/tailwind-profile-card-with-social-icons-slide-up-hover-overlay/"
title: "Tailwind Profile Card with Social Icons Slide-Up Hover Overlay"
section: "components"
category: "tailwind-css-profile-cards"
category_name: "Tailwind CSS Profile Cards"
description: "A portrait profile card where social icons stagger up from the bottom edge as the portrait slowly zooms."
has_js: "false"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind Profile Card with Social Icons Slide-Up Hover Overlay
Source: https://codefronts.com/components/tailwind-css-profile-cards/tailwind-profile-card-with-social-icons-slide-up-hover-overlay/

A portrait profile card where social icons stagger up from the bottom edge as the portrait slowly zooms. Each icon carries its own group-hover/card:delay-*, so the cascade runs in on hover and leaves together on exit; group-focus-within/card: reveals them for keyboard users, and a [@media(hover:none)]: variant keeps them visible on touch screens.
## HTML
```html
<section class="tpc-04 w-full min-h-svh grid place-items-center bg-tpc04-bg bg-[radial-gradient(55%_45%_at_50%_15%,var(--color-tpc04-glow),transparent_70%)] px-4 py-14 font-tpc04-sans text-tpc04-ink antialiased" aria-label="Tailwind profile card with social icons slide-up overlay demo">
  <div class="grid w-full justify-items-center gap-5">
    <article aria-labelledby="tpc-04-name" class="group/card w-full max-w-[19rem] overflow-hidden rounded-[26px] bg-tpc04-card shadow-tpc04-card ring-1 ring-tpc04-line">
      <div class="relative aspect-square overflow-hidden bg-tpc04-plum1">
        <div aria-hidden="true" class="absolute inset-0 grid place-items-center bg-[radial-gradient(circle_at_28%_28%,var(--color-tpc04-ember),transparent_55%),radial-gradient(circle_at_76%_70%,var(--color-tpc04-violet),transparent_55%),linear-gradient(145deg,var(--color-tpc04-plum1),var(--color-tpc04-plum2))] font-tpc04-display text-[5rem] leading-none font-extrabold tracking-[-0.03em] text-white/90 transition-transform duration-700 ease-[cubic-bezier(.2,.8,.2,1)] group-hover/card:scale-108 group-focus-within/card:scale-108 motion-reduce:transition-none motion-reduce:group-hover/card:scale-100 motion-reduce:group-focus-within/card:scale-100">JM</div>
        <span aria-hidden="true" class="absolute inset-0 bg-linear-to-t from-tpc04-scrim/90 via-tpc04-scrim/15 via-45% to-transparent"></span>
        <p class="absolute top-3.5 left-3.5 inline-flex items-center gap-1.5 rounded-full bg-white/15 px-2.5 py-1 text-[11.5px] font-semibold text-white ring-1 ring-white/25 backdrop-blur-md ring-inset"><svg viewBox="0 0 16 16" width="11" height="11" aria-hidden="true" focusable="false"><path fill="currentColor" d="M8 1l1.6 4.4L14 7l-4.4 1.6L8 13l-1.6-4.4L2 7l4.4-1.6z"/></svg>Featured creator</p>
        <ul class="absolute inset-x-0 bottom-0 flex justify-center gap-2.5 pb-5" aria-label="Jonas Meyer on social media">
          <li><a href="#" aria-label="Jonas Meyer on X" class="grid size-11 translate-y-20 place-items-center rounded-[14px] bg-white/15 text-white opacity-0 ring-1 ring-white/25 backdrop-blur-md transition-[translate,opacity,background-color] delay-0 duration-500 ease-[cubic-bezier(.2,.9,.2,1)] ring-inset hover:bg-white/30 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-white group-hover/card:translate-y-0 group-hover/card:opacity-100 group-focus-within/card:translate-y-0 group-focus-within/card:opacity-100 motion-reduce:translate-y-0 motion-reduce:transition-opacity [@media(hover:none)]:translate-y-0 [@media(hover:none)]:opacity-100"><svg viewBox="0 0 24 24" width="17" height="17" aria-hidden="true" focusable="false"><path fill="currentColor" d="M17.75 3h3.07l-6.7 7.66L22 21h-6.17l-4.83-6.32L5.47 21H2.4l7.17-8.2L2 3h6.33l4.37 5.77zm-1.08 16.2h1.7L7.42 4.73H5.6z"/></svg></a></li>
          <li><a href="#" aria-label="Jonas Meyer on GitHub" class="grid size-11 translate-y-20 place-items-center rounded-[14px] bg-white/15 text-white opacity-0 ring-1 ring-white/25 backdrop-blur-md transition-[translate,opacity,background-color] delay-0 duration-500 ease-[cubic-bezier(.2,.9,.2,1)] ring-inset hover:bg-white/30 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-white group-hover/card:translate-y-0 group-hover/card:opacity-100 group-hover/card:delay-[60ms] group-focus-within/card:translate-y-0 group-focus-within/card:opacity-100 motion-reduce:translate-y-0 motion-reduce:transition-opacity [@media(hover:none)]:translate-y-0 [@media(hover:none)]:opacity-100"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false"><path fill="currentColor" d="M12 2C6.48 2 2 6.58 2 12.23c0 4.52 2.87 8.35 6.84 9.7.5.1.68-.22.68-.49l-.01-1.71c-2.78.62-3.37-1.37-3.37-1.37-.46-1.18-1.11-1.5-1.11-1.5-.91-.64.07-.62.07-.62 1 .07 1.53 1.06 1.53 1.06.89 1.57 2.34 1.12 2.91.85.09-.66.35-1.12.63-1.37-2.22-.26-4.56-1.14-4.56-5.07 0-1.12.39-2.04 1.03-2.76-.1-.26-.45-1.3.1-2.71 0 0 .84-.28 2.75 1.05a9.4 9.4 0 0 1 5 0c1.91-1.33 2.75-1.05 2.75-1.05.55 1.41.2 2.45.1 2.71.64.72 1.03 1.64 1.03 2.76 0 3.94-2.34 4.81-4.57 5.06.36.32.68.94.68 1.9l-.01 2.81c0 .27.18.59.69.49A10.24 10.24 0 0 0 22 12.23C22 6.58 17.52 2 12 2z"/></svg></a></li>
          <li><a href="#" aria-label="Jonas Meyer's website" class="grid size-11 translate-y-20 place-items-center rounded-[14px] bg-white/15 text-white opacity-0 ring-1 ring-white/25 backdrop-blur-md transition-[translate,opacity,background-color] delay-0 duration-500 ease-[cubic-bezier(.2,.9,.2,1)] ring-inset hover:bg-white/30 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-white group-hover/card:translate-y-0 group-hover/card:opacity-100 group-hover/card:delay-[120ms] group-focus-within/card:translate-y-0 group-focus-within/card:opacity-100 motion-reduce:translate-y-0 motion-reduce:transition-opacity [@media(hover:none)]:translate-y-0 [@media(hover:none)]:opacity-100"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false"><path d="M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM3.5 9h17M3.5 15h17M12 3c2.2 2.4 3.3 5.4 3.3 9s-1.1 6.6-3.3 9c-2.2-2.4-3.3-5.4-3.3-9S9.8 5.4 12 3z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg></a></li>
          <li><a href="#" aria-label="Email Jonas Meyer" class="grid size-11 translate-y-20 place-items-center rounded-[14px] bg-white/15 text-white opacity-0 ring-1 ring-white/25 backdrop-blur-md transition-[translate,opacity,background-color] delay-0 duration-500 ease-[cubic-bezier(.2,.9,.2,1)] ring-inset hover:bg-white/30 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-white group-hover/card:translate-y-0 group-hover/card:opacity-100 group-hover/card:delay-[180ms] group-focus-within/card:translate-y-0 group-focus-within/card:opacity-100 motion-reduce:translate-y-0 motion-reduce:transition-opacity [@media(hover:none)]:translate-y-0 [@media(hover:none)]:opacity-100"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false"><path d="M4 6.5A1.5 1.5 0 0 1 5.5 5h13A1.5 1.5 0 0 1 20 6.5v11a1.5 1.5 0 0 1-1.5 1.5h-13A1.5 1.5 0 0 1 4 17.5zM4.5 6.5 12 12.5l7.5-6" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg></a></li>
        </ul>
      </div>
      <div class="px-6 pt-5 pb-6 text-center">
        <h2 id="tpc-04-name" class="font-tpc04-display text-[1.5rem] leading-tight font-bold tracking-[-0.02em]">Jonas Meyer</h2>
        <p class="mt-1 text-[14px] text-tpc04-mut">Creative Technologist at Studio Lumen</p>
        <ul class="mt-4 flex flex-wrap justify-center gap-1.5" aria-label="Specialties">
          <li class="rounded-full bg-tpc04-chip/10 px-2.5 py-1 text-[12px] font-semibold text-tpc04-chip-ink ring-1 ring-tpc04-chip/20 ring-inset">WebGL</li>
          <li class="rounded-full bg-tpc04-chip/10 px-2.5 py-1 text-[12px] font-semibold text-tpc04-chip-ink ring-1 ring-tpc04-chip/20 ring-inset">Three.js</li>
          <li class="rounded-full bg-tpc04-chip/10 px-2.5 py-1 text-[12px] font-semibold text-tpc04-chip-ink ring-1 ring-tpc04-chip/20 ring-inset">Installations</li>
        </ul>
        <p class="mt-4 flex items-center justify-center gap-2 border-t border-tpc04-line pt-4 text-[12.5px] text-tpc04-mut"><span aria-hidden="true" class="size-2 rounded-full bg-tpc04-ok shadow-[0_0_0_3px] shadow-tpc04-ok/20"></span>Open to collaborations · Berlin</p>
      </div>
    </article>
    <p class="max-w-[19rem] text-center text-[13px] text-tpc04-mut text-balance">Hover the card or press Tab to reveal the social links &mdash; on touch screens they stay visible.</p>
  </div>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tpc04-bg: #f7f2ee;
  --color-tpc04-bg: oklch(0.964 0.008 61.5);
  --color-tpc04-glow: #ffd9c4cc;
  --color-tpc04-glow: oklch(0.912 0.051 50.7 / 0.8);
  --color-tpc04-card: #ffffff;
  --color-tpc04-card: oklch(1 0 0);
  --color-tpc04-ink: #1d1714;
  --color-tpc04-ink: oklch(0.211 0.011 48.2);
  --color-tpc04-mut: #675b53;
  --color-tpc04-mut: oklch(0.48 0.02 55.9);
  --color-tpc04-line: #ece2d9;
  --color-tpc04-line: oklch(0.918 0.016 64.7);
  --color-tpc04-ember: #ff7a45;
  --color-tpc04-ember: oklch(0.727 0.176 41.2);
  --color-tpc04-violet: #a445ff;
  --color-tpc04-violet: oklch(0.61 0.258 302.5);
  --color-tpc04-plum1: #2a1840;
  --color-tpc04-plum1: oklch(0.255 0.074 302.2);
  --color-tpc04-plum2: #4a1f33;
  --color-tpc04-plum2: oklch(0.308 0.07 352.8);
  --color-tpc04-scrim: #0d0b12;
  --color-tpc04-scrim: oklch(0.156 0.015 297.7);
  --color-tpc04-chip: #c2410c;
  --color-tpc04-chip: oklch(0.553 0.174 38.4);
  --color-tpc04-chip-ink: #9a3412;
  --color-tpc04-chip-ink: oklch(0.47 0.143 37.3);
  --color-tpc04-ok: #16a34a;
  --color-tpc04-ok: oklch(0.627 0.17 149.2);
  --color-tpc04-ring: #d9480f;
  --color-tpc04-ring: oklch(0.6 0.19 37.9);
  --color-tpc04-shade: #4a2a1a33;
  --color-tpc04-shade: oklch(0.322 0.055 46.7 / 0.2);
  --font-tpc04-display: 'Syne', system-ui, sans-serif;
  --font-tpc04-sans: 'Hanken Grotesk', system-ui, sans-serif;
  --shadow-tpc04-card: 0 1px 2px var(--color-tpc04-shade), 0 32px 64px -30px var(--color-tpc04-shade);
}

.tpc-04 {
  width: 100%;
  min-height: 100svh;
}

@media (prefers-color-scheme: dark) {
  .tpc-04:not([data-theme="light"]) {
    --color-tpc04-bg: #0d0c11;
    --color-tpc04-bg: oklch(0.158 0.011 294.3);
    --color-tpc04-glow: #5a241466;
    --color-tpc04-glow: oklch(0.336 0.084 37.1 / 0.4);
    --color-tpc04-card: #16151d;
    --color-tpc04-card: oklch(0.201 0.016 290.6);
    --color-tpc04-ink: #f7f3f0;
    --color-tpc04-ink: oklch(0.966 0.006 59.7);
    --color-tpc04-mut: #b0a8b8;
    --color-tpc04-mut: oklch(0.743 0.024 308.1);
    --color-tpc04-line: #ffffff17;
    --color-tpc04-line: oklch(1 0 0 / 0.09);
    --color-tpc04-chip: #ff9d73;
    --color-tpc04-chip: oklch(0.788 0.13 43.7);
    --color-tpc04-chip-ink: #ffb899;
    --color-tpc04-chip-ink: oklch(0.841 0.093 44.5);
    --color-tpc04-ok: #4ade80;
    --color-tpc04-ok: oklch(0.8 0.182 151.7);
    --color-tpc04-ring: #ff9d73;
    --color-tpc04-ring: oklch(0.788 0.13 43.7);
    --color-tpc04-shade: #000000c7;
    --color-tpc04-shade: oklch(0 0 0 / 0.78);
  }
}

.tpc-04[data-theme="dark"] {
  --color-tpc04-bg: #0d0c11;
  --color-tpc04-bg: oklch(0.158 0.011 294.3);
  --color-tpc04-glow: #5a241466;
  --color-tpc04-glow: oklch(0.336 0.084 37.1 / 0.4);
  --color-tpc04-card: #16151d;
  --color-tpc04-card: oklch(0.201 0.016 290.6);
  --color-tpc04-ink: #f7f3f0;
  --color-tpc04-ink: oklch(0.966 0.006 59.7);
  --color-tpc04-mut: #b0a8b8;
  --color-tpc04-mut: oklch(0.743 0.024 308.1);
  --color-tpc04-line: #ffffff17;
  --color-tpc04-line: oklch(1 0 0 / 0.09);
  --color-tpc04-chip: #ff9d73;
  --color-tpc04-chip: oklch(0.788 0.13 43.7);
  --color-tpc04-chip-ink: #ffb899;
  --color-tpc04-chip-ink: oklch(0.841 0.093 44.5);
  --color-tpc04-ok: #4ade80;
  --color-tpc04-ok: oklch(0.8 0.182 151.7);
  --color-tpc04-ring: #ff9d73;
  --color-tpc04-ring: oklch(0.788 0.13 43.7);
  --color-tpc04-shade: #000000c7;
  --color-tpc04-shade: oklch(0 0 0 / 0.78);
}
```
