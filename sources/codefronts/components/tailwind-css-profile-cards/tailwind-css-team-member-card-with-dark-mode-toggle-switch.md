---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-profile-cards/tailwind-css-team-member-card-with-dark-mode-toggle-switch/"
title: "Tailwind CSS Team Member Card with Dark Mode Toggle Switch"
section: "components"
category: "tailwind-css-profile-cards"
category_name: "Tailwind CSS Profile Cards"
description: "A team member card with its own light/dark theme switch."
has_js: "true"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS Team Member Card with Dark Mode Toggle Switch
Source: https://codefronts.com/components/tailwind-css-profile-cards/tailwind-css-team-member-card-with-dark-mode-toggle-switch/

A team member card with its own light/dark theme switch. The switch is a real role="switch" button; a ten-line script reads the OS preference, then writes aria-checked on the switch and data-theme on the root &mdash; and the token block re-points every colour, so the whole stage cross-fades. The knob, sun and moon are all styled from group-aria-checked/sw:.
## HTML
```html
<section class="tpc-05 w-full min-h-svh grid place-items-center bg-tpc05-bg bg-[radial-gradient(60%_50%_at_50%_0%,var(--color-tpc05-glow),transparent_70%)] px-4 py-14 font-tpc05-sans text-tpc05-ink antialiased transition-colors duration-500 motion-reduce:transition-none" aria-label="Tailwind CSS team member card with dark mode toggle demo">
  <article aria-labelledby="tpc-05-name" class="w-full max-w-[21.5rem] rounded-[26px] bg-tpc05-card p-6 shadow-tpc05-card ring-1 ring-tpc05-line transition-colors duration-500 motion-reduce:transition-none sm:p-7">
    <div class="flex items-center justify-between gap-3">
      <p class="font-tpc05-mono text-[11px] font-medium tracking-[0.14em] text-tpc05-mut uppercase">Team · Mobile</p>
      <button id="tpc-05-switch" type="button" role="switch" aria-checked="false" aria-label="Dark mode" class="group/sw -me-2 inline-flex min-h-11 cursor-pointer items-center gap-2.5 rounded-full ps-3 pe-2 text-[12.5px] font-semibold text-tpc05-mut transition-colors duration-300 hover:text-tpc05-ink focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc05-ring motion-reduce:transition-none">
        <span aria-hidden="true" class="group-aria-checked/sw:hidden">Light</span><span aria-hidden="true" class="hidden group-aria-checked/sw:inline">Dark</span>
        <span aria-hidden="true" class="flex h-7 w-12 items-center rounded-full bg-tpc05-track p-0.5 ring-1 ring-tpc05-line transition-colors duration-500 ring-inset motion-reduce:transition-none">
          <span class="grid size-6 place-items-center rounded-full bg-tpc05-knob shadow-[0_2px_6px_rgb(0_0_0/0.25)] transition-[translate,background-color] duration-400 ease-[cubic-bezier(.4,1.4,.5,1)] group-aria-checked/sw:translate-x-5 motion-reduce:transition-none">
            <svg viewBox="0 0 20 20" width="14" height="14" focusable="false" class="text-tpc05-sun group-aria-checked/sw:hidden"><circle cx="10" cy="10" r="3.4" fill="currentColor"/><path d="M10 2.5v1.8M10 15.7v1.8M2.5 10h1.8M15.7 10h1.8M4.7 4.7l1.3 1.3M14 14l1.3 1.3M4.7 15.3 6 14M14 6l1.3-1.3" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>
            <svg viewBox="0 0 20 20" width="13" height="13" focusable="false" class="hidden text-tpc05-moon group-aria-checked/sw:block"><path fill="currentColor" d="M15.8 12.6A6.5 6.5 0 0 1 7.4 4.2a6.5 6.5 0 1 0 8.4 8.4z"/></svg>
          </span>
        </span>
      </button>
    </div>
    <div class="mt-4 flex flex-col items-center text-center">
      <div class="relative">
        <div aria-hidden="true" class="grid size-20 place-items-center rounded-[24px] bg-linear-to-br from-tpc05-av1 to-tpc05-av2 text-[1.6rem] font-extrabold tracking-[0.01em] text-white shadow-tpc05-av">SC</div>
        <span class="absolute -right-1 -bottom-1 size-4 rounded-full bg-tpc05-ok ring-[3px] ring-tpc05-card transition-colors duration-500 motion-reduce:transition-none"><span class="sr-only">Online</span></span>
      </div>
      <h2 id="tpc-05-name" class="mt-4 text-[1.375rem] leading-tight font-bold tracking-[-0.02em]">Sora Chen</h2>
      <p class="mt-1 text-[14px] text-tpc05-mut">Senior iOS Engineer · Vancouver</p>
      <p class="mt-3 text-[14px] leading-relaxed text-tpc05-mut text-pretty">Ships pixel-perfect apps that respect your system settings &mdash; including this one.</p>
    </div>
    <dl class="mt-5 grid grid-cols-3 divide-x divide-tpc05-line rounded-2xl bg-tpc05-sunk py-3.5 ring-1 ring-tpc05-line transition-colors duration-500 ring-inset motion-reduce:transition-none">
      <div class="flex flex-col-reverse items-center gap-0.5"><dt class="text-[11.5px] text-tpc05-mut">Apps</dt><dd class="text-[1.125rem] font-bold tabular-nums">56</dd></div>
      <div class="flex flex-col-reverse items-center gap-0.5"><dt class="text-[11.5px] text-tpc05-mut">Installs</dt><dd class="text-[1.125rem] font-bold tabular-nums">2.1M</dd></div>
      <div class="flex flex-col-reverse items-center gap-0.5"><dt class="text-[11.5px] text-tpc05-mut">App Store</dt><dd class="text-[1.125rem] font-bold tabular-nums">4.8<span class="sr-only"> out of 5</span></dd></div>
    </dl>
    <ul class="mt-4 flex flex-wrap justify-center gap-1.5" aria-label="Skills">
      <li class="rounded-lg bg-tpc05-btn/10 px-2.5 py-1 text-[12px] font-semibold text-tpc05-acc-ink ring-1 ring-tpc05-btn/20 ring-inset">Swift</li>
      <li class="rounded-lg bg-tpc05-btn/10 px-2.5 py-1 text-[12px] font-semibold text-tpc05-acc-ink ring-1 ring-tpc05-btn/20 ring-inset">SwiftUI</li>
      <li class="rounded-lg bg-tpc05-btn/10 px-2.5 py-1 text-[12px] font-semibold text-tpc05-acc-ink ring-1 ring-tpc05-btn/20 ring-inset">Core Data</li>
    </ul>
    <div class="mt-6 flex gap-2.5">
      <button type="button" class="inline-flex min-h-11 flex-1 items-center justify-center rounded-[14px] bg-linear-to-br from-tpc05-btn to-tpc05-btn2 px-4 text-[14.5px] font-semibold text-white shadow-tpc05-btn transition-[filter,scale] duration-200 hover:brightness-110 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc05-ring active:scale-[0.97] motion-reduce:transition-none">View profile</button>
      <button type="button" aria-label="Message Sora Chen" class="grid size-11 shrink-0 place-items-center rounded-[14px] text-tpc05-mut ring-1 ring-tpc05-line transition-colors duration-200 ring-inset hover:bg-tpc05-sunk hover:text-tpc05-ink focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc05-ring motion-reduce:transition-none"><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" focusable="false"><path d="M4 5.5A1.5 1.5 0 0 1 5.5 4h9A1.5 1.5 0 0 1 16 5.5v6a1.5 1.5 0 0 1-1.5 1.5H9l-3.5 3v-3A1.5 1.5 0 0 1 4 11.5z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg></button>
    </div>
  </article>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tpc05-bg: #eef1f7;
  --color-tpc05-bg: oklch(0.958 0.009 264.5);
  --color-tpc05-glow: #c9d4ffcc;
  --color-tpc05-glow: oklch(0.876 0.061 273.8 / 0.8);
  --color-tpc05-card: #ffffff;
  --color-tpc05-card: oklch(1 0 0);
  --color-tpc05-sunk: #f4f6fb;
  --color-tpc05-sunk: oklch(0.973 0.007 268.5);
  --color-tpc05-ink: #141620;
  --color-tpc05-ink: oklch(0.203 0.02 275.7);
  --color-tpc05-mut: #596072;
  --color-tpc05-mut: oklch(0.49 0.03 268.5);
  --color-tpc05-line: #e2e6ef;
  --color-tpc05-line: oklch(0.925 0.013 266.7);
  --color-tpc05-track: #e4e8f1;
  --color-tpc05-track: oklch(0.931 0.013 266.7);
  --color-tpc05-knob: #ffffff;
  --color-tpc05-knob: oklch(1 0 0);
  --color-tpc05-sun: #e08a00;
  --color-tpc05-sun: oklch(0.707 0.156 67);
  --color-tpc05-moon: #4c5ce8;
  --color-tpc05-moon: oklch(0.547 0.21 272.4);
  --color-tpc05-acc-ink: #3a48d0;
  --color-tpc05-acc-ink: oklch(0.482 0.207 271.4);
  --color-tpc05-btn: #4c5ce8;
  --color-tpc05-btn: oklch(0.547 0.21 272.4);
  --color-tpc05-btn2: #7b5cf0;
  --color-tpc05-btn2: oklch(0.587 0.212 287.6);
  --color-tpc05-av1: #5a6cff;
  --color-tpc05-av1: oklch(0.601 0.217 272.7);
  --color-tpc05-av2: #a05cff;
  --color-tpc05-av2: oklch(0.633 0.231 298.8);
  --color-tpc05-ok: #16a34a;
  --color-tpc05-ok: oklch(0.627 0.17 149.2);
  --color-tpc05-ring: #4c5ce8;
  --color-tpc05-ring: oklch(0.547 0.21 272.4);
  --color-tpc05-shade: #1e2a5a2e;
  --color-tpc05-shade: oklch(0.303 0.087 270 / 0.18);
  --font-tpc05-sans: 'Plus Jakarta Sans', system-ui, sans-serif;
  --font-tpc05-mono: 'IBM Plex Mono', ui-monospace, monospace;
  --shadow-tpc05-card: 0 1px 2px var(--color-tpc05-shade), 0 28px 60px -28px var(--color-tpc05-shade);
  --shadow-tpc05-btn: 0 10px 22px -10px oklch(0.5 0.22 275 / 0.7), inset 0 1px 0 oklch(1 0 0 / 0.25);
  --shadow-tpc05-av: 0 12px 28px -12px oklch(0.55 0.22 280 / 0.75);
}

.tpc-05 {
  width: 100%;
  min-height: 100svh;
}

@media (prefers-color-scheme: dark) {
  .tpc-05:not([data-theme="light"]) {
    --color-tpc05-bg: #0b0e14;
    --color-tpc05-bg: oklch(0.163 0.014 264.1);
    --color-tpc05-glow: #1e2a6a8c;
    --color-tpc05-glow: oklch(0.317 0.112 270.6 / 0.55);
    --color-tpc05-card: #151a22;
    --color-tpc05-card: oklch(0.216 0.018 259.7);
    --color-tpc05-sunk: #10141b;
    --color-tpc05-sunk: oklch(0.19 0.016 261.6);
    --color-tpc05-ink: #e8edf4;
    --color-tpc05-ink: oklch(0.944 0.011 256.7);
    --color-tpc05-mut: #9ba5b4;
    --color-tpc05-mut: oklch(0.719 0.025 258.4);
    --color-tpc05-line: #252c37;
    --color-tpc05-line: oklch(0.291 0.022 259.4);
    --color-tpc05-track: #0d1117;
    --color-tpc05-track: oklch(0.176 0.014 258.4);
    --color-tpc05-knob: #7c8cff;
    --color-tpc05-knob: oklch(0.681 0.169 275);
    --color-tpc05-moon: #ffffff;
    --color-tpc05-moon: oklch(1 0 0);
    --color-tpc05-acc-ink: #aab4ff;
    --color-tpc05-acc-ink: oklch(0.79 0.107 277.8);
    --color-tpc05-ok: #3fd27a;
    --color-tpc05-ok: oklch(0.766 0.176 152.6);
    --color-tpc05-ring: #9aa6ff;
    --color-tpc05-ring: oklch(0.751 0.129 277);
    --color-tpc05-shade: #000000b3;
    --color-tpc05-shade: oklch(0 0 0 / 0.7);
  }
}

.tpc-05[data-theme="dark"] {
  --color-tpc05-bg: #0b0e14;
  --color-tpc05-bg: oklch(0.163 0.014 264.1);
  --color-tpc05-glow: #1e2a6a8c;
  --color-tpc05-glow: oklch(0.317 0.112 270.6 / 0.55);
  --color-tpc05-card: #151a22;
  --color-tpc05-card: oklch(0.216 0.018 259.7);
  --color-tpc05-sunk: #10141b;
  --color-tpc05-sunk: oklch(0.19 0.016 261.6);
  --color-tpc05-ink: #e8edf4;
  --color-tpc05-ink: oklch(0.944 0.011 256.7);
  --color-tpc05-mut: #9ba5b4;
  --color-tpc05-mut: oklch(0.719 0.025 258.4);
  --color-tpc05-line: #252c37;
  --color-tpc05-line: oklch(0.291 0.022 259.4);
  --color-tpc05-track: #0d1117;
  --color-tpc05-track: oklch(0.176 0.014 258.4);
  --color-tpc05-knob: #7c8cff;
  --color-tpc05-knob: oklch(0.681 0.169 275);
  --color-tpc05-moon: #ffffff;
  --color-tpc05-moon: oklch(1 0 0);
  --color-tpc05-acc-ink: #aab4ff;
  --color-tpc05-acc-ink: oklch(0.79 0.107 277.8);
  --color-tpc05-ok: #3fd27a;
  --color-tpc05-ok: oklch(0.766 0.176 152.6);
  --color-tpc05-ring: #9aa6ff;
  --color-tpc05-ring: oklch(0.751 0.129 277);
  --color-tpc05-shade: #000000b3;
  --color-tpc05-shade: oklch(0 0 0 / 0.7);
}
```

## JavaScript
```js
(() => {
  const sw = document.getElementById('tpc-05-switch');
  const root = sw && sw.closest('.tpc-05');
  if (!root || sw.dataset.wired) return;
  sw.dataset.wired = '1';
  const mq = window.matchMedia ? window.matchMedia('(prefers-color-scheme: dark)') : null;
  const sync = (dark) => {
    root.setAttribute('data-theme', dark ? 'dark' : 'light');
    sw.setAttribute('aria-checked', dark ? 'true' : 'false');
  };
  sync(root.getAttribute('data-theme') ? root.getAttribute('data-theme') === 'dark' : !!(mq && mq.matches));
  sw.addEventListener('click', () => sync(sw.getAttribute('aria-checked') !== 'true'));
})();
```
