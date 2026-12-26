---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-spotlight-button-with-mouse-following-gradient-glow/"
title: "Tailwind CSS Spotlight Button with Mouse-Following Gradient Glow"
section: "components"
category: "tailwind-css-gradient-buttons"
category_name: "Tailwind CSS Gradient Buttons"
description: "A glassy waitlist CTA whose aurora bloom and gradient border spotlight chase the cursor with a lazy trailing glide, then drift back to centre when the…"
has_js: "true"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS Spotlight Button with Mouse-Following Gradient Glow
Source: https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-spotlight-button-with-mouse-following-gradient-glow/

A glassy waitlist CTA whose aurora bloom and gradient border spotlight chase the cursor with a lazy trailing glide, then drift back to centre when the pointer leaves. The script only writes two percentages and a data-lit attribute; the glide comes from transition-[--tgb22-x,--tgb22-y] on two @property-registered <percentage> values.
## HTML
```html
<section class="tgb-22 w-full min-h-svh grid place-items-center bg-tgb22-bg bg-[radial-gradient(70%_55%_at_12%_0%,var(--color-tgb22-glow1),transparent_60%),radial-gradient(70%_55%_at_92%_100%,var(--color-tgb22-glow2),transparent_60%)] px-4 py-14 font-tgb22-sans text-tgb22-ink antialiased sm:px-6" aria-label="Tailwind CSS spotlight button with mouse-following glow demo">
  <div id="tgb-22-card" class="w-full max-w-[26rem] rounded-3xl bg-tgb22-card px-6 py-9 text-center shadow-tgb22-card ring-1 ring-tgb22-line backdrop-blur-xl sm:px-8">
    <p class="inline-flex items-center gap-2 rounded-full px-3 py-1 font-tgb22-mono text-[11px] font-medium tracking-[0.12em] text-tgb22-badge uppercase ring-1 ring-tgb22-badge/30">
      <span aria-hidden="true" class="relative flex size-1.5"><span class="absolute inset-0 animate-ping rounded-full bg-tgb22-a1 opacity-70 motion-reduce:animate-none"></span><span class="relative size-1.5 rounded-full bg-tgb22-a1 shadow-[0_0_8px] shadow-tgb22-a1"></span></span>
      Private beta
    </p>
    <h2 class="mt-5 text-[26px] leading-tight font-semibold tracking-[-0.03em] text-balance">Lumen is almost ready</h2>
    <p class="mx-auto mt-3 max-w-[32ch] text-[14.5px] leading-relaxed text-tgb22-mut text-pretty">A calmer way to read the internet. We let a few hundred people in every Friday.</p>

    <button id="tgb-22-btn" type="button" aria-describedby="tgb-22-status" class="group relative isolate mt-8 inline-flex min-h-14 w-full cursor-pointer items-center justify-center gap-2.5 rounded-2xl bg-tgb22-btn px-7 text-[15px] font-semibold tracking-[0.01em] text-white shadow-tgb22-btn transition-[--tgb22-x,--tgb22-y,scale] duration-[350ms] ease-out focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-tgb22-focus active:scale-[.98] aria-disabled:cursor-default motion-reduce:transition-none">
      <span aria-hidden="true" class="tgb22-wash pointer-events-none absolute inset-0 -z-10 rounded-[inherit]"></span>
      <span aria-hidden="true" class="tgb22-bloom pointer-events-none absolute inset-0 -z-10 rounded-[inherit] opacity-35 transition-opacity duration-[450ms] group-focus-visible:opacity-100 group-data-[lit]:opacity-100 motion-reduce:transition-none"></span>
      <span aria-hidden="true" class="tgb22-edge pointer-events-none absolute inset-0 -z-10 rounded-[inherit] p-[1.5px]"></span>
      <svg viewBox="0 0 20 20" width="17" height="17" aria-hidden="true" focusable="false" class="text-tgb22-a1 group-data-[done]:hidden"><path d="M10 1.5c.5 4.3 2.7 7 7 8.5-4.3 1.5-6.5 4.2-7 8.5-.5-4.3-2.7-7-7-8.5 4.3-1.5 6.5-4.2 7-8.5Z" fill="currentColor"/></svg>
      <svg viewBox="0 0 20 20" width="17" height="17" aria-hidden="true" focusable="false" class="hidden text-tgb22-a1 group-data-[done]:block"><path d="m4.5 10.5 3.5 3.5 7.5-8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>
      <span data-label="idle">Request an invite</span>
      <span data-label="done" hidden>You're on the list</span>
    </button>

    <div class="mt-5 flex items-center justify-center gap-3">
      <span aria-hidden="true" class="flex -space-x-1.5">
        <span class="grid size-8 place-items-center rounded-full bg-tgb22-av1 text-[10.5px] font-semibold text-tgb22-ink ring-2 ring-tgb22-bg">AK</span>
        <span class="grid size-8 place-items-center rounded-full bg-tgb22-av2 text-[10.5px] font-semibold text-tgb22-ink ring-2 ring-tgb22-bg">JS</span>
        <span class="grid size-8 place-items-center rounded-full bg-tgb22-av3 text-[10.5px] font-semibold text-tgb22-ink ring-2 ring-tgb22-bg">MO</span>
      </span>
      <p id="tgb-22-status" aria-live="polite" class="text-start text-[12.5px] leading-snug text-tgb22-mut tabular-nums">2,418 people ahead of you<br>No card required</p>
    </div>
  </div>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tgb22-bg: #eef0f8;
  --color-tgb22-bg: oklch(0.956 0.011 274.9);
  --color-tgb22-glow1: #a5f3fc66;
  --color-tgb22-glow1: oklch(0.917 0.077 205 / 0.4);
  --color-tgb22-glow2: #c4b5fd73;
  --color-tgb22-glow2: oklch(0.811 0.101 293.6 / 0.45);
  --color-tgb22-card: #ffffffcc;
  --color-tgb22-card: oklch(1 0 0 / 0.8);
  --color-tgb22-ink: #10142b;
  --color-tgb22-ink: oklch(0.201 0.046 274.1);
  --color-tgb22-mut: #545b78;
  --color-tgb22-mut: oklch(0.477 0.048 273.9);
  --color-tgb22-line: #d9ddec;
  --color-tgb22-line: oklch(0.899 0.021 274);
  --color-tgb22-badge: #0e7490;
  --color-tgb22-badge: oklch(0.52 0.094 223.1);
  --color-tgb22-btn: #10142b;
  --color-tgb22-btn: oklch(0.201 0.046 274.1);
  --color-tgb22-wash: #7c3aed47;
  --color-tgb22-wash: oklch(0.541 0.247 293 / 0.28);
  --color-tgb22-track: #94a3b833;
  --color-tgb22-track: oklch(0.711 0.035 256.8 / 0.2);
  --color-tgb22-a1: #67e8f9;
  --color-tgb22-a1: oklch(0.865 0.115 207.1);
  --color-tgb22-a2: #a78bfa;
  --color-tgb22-a2: oklch(0.709 0.159 293.5);
  --color-tgb22-a3: #f0abfc;
  --color-tgb22-a3: oklch(0.833 0.132 321.4);
  --color-tgb22-av1: #cffafe;
  --color-tgb22-av1: oklch(0.956 0.044 203.4);
  --color-tgb22-av2: #ede9fe;
  --color-tgb22-av2: oklch(0.943 0.028 294.6);
  --color-tgb22-av3: #fae8ff;
  --color-tgb22-av3: oklch(0.952 0.036 318.9);
  --color-tgb22-focus: #0891b2;
  --color-tgb22-focus: oklch(0.609 0.111 221.7);
  --font-tgb22-sans: 'Sora', ui-sans-serif, system-ui, sans-serif;
  --font-tgb22-mono: 'IBM Plex Mono', ui-monospace, monospace;
  --shadow-tgb22-card: 0 1px 2px oklch(0.25 0.04 270 / 0.06), 0 40px 80px -40px oklch(0.3 0.1 280 / 0.35);
  --shadow-tgb22-btn: 0 14px 30px -14px oklch(0.25 0.1 280 / 0.6), inset 0 1px 0 oklch(1 0 0 / 0.08);
}
/* Interpolable pointer coordinates: registered, so a transition can glide between them. */

@property --tgb22-x {
  syntax: '<percentage>';
  inherits: true;
  initial-value: 50%;
}

@property --tgb22-y {
  syntax: '<percentage>';
  inherits: true;
  initial-value: 50%;
}

@utility tgb22-wash {
  background: radial-gradient(150% 120% at var(--tgb22-x) var(--tgb22-y), var(--color-tgb22-wash), transparent 55%);
}

@utility tgb22-bloom {
  background: radial-gradient(140px 100px at var(--tgb22-x) var(--tgb22-y),
      color-mix(in oklch, var(--color-tgb22-a1) 32%, transparent),
      color-mix(in oklch, var(--color-tgb22-a2) 24%, transparent) 45%,
      color-mix(in oklch, var(--color-tgb22-a3) 12%, transparent) 65%, transparent 78%);
}
/* Border spotlight: a radial gradient hollowed into a ring by the two-layer mask. */

@utility tgb22-edge {
  background: radial-gradient(130px 90px at var(--tgb22-x) var(--tgb22-y),
      var(--color-tgb22-a1), var(--color-tgb22-a2) 45%, var(--color-tgb22-track) 75%);
  -webkit-mask: linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0);
  -webkit-mask-composite: xor;
  mask: linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0);
  mask-composite: exclude;
}
/* Root rule: the full-bleed contract. */

.tgb-22 {
  width: 100%;
  min-height: 100svh;
}

@media (prefers-color-scheme: dark) {
  .tgb-22:not([data-theme="light"]) {
    --color-tgb22-bg: #0a0d1c;
    --color-tgb22-bg: oklch(0.165 0.032 273.8);
    --color-tgb22-glow1: #67e8f912;
    --color-tgb22-glow1: oklch(0.865 0.115 207.1 / 0.07);
    --color-tgb22-glow2: #a78bfa1a;
    --color-tgb22-glow2: oklch(0.709 0.159 293.5 / 0.1);
    --color-tgb22-card: #ffffff08;
    --color-tgb22-card: oklch(1 0 0 / 0.03);
    --color-tgb22-ink: #e9ecf7;
    --color-tgb22-ink: oklch(0.944 0.015 273.8);
    --color-tgb22-mut: #9ba2bf;
    --color-tgb22-mut: oklch(0.716 0.043 274.6);
    --color-tgb22-line: #94a3b82b;
    --color-tgb22-line: oklch(0.711 0.035 256.8 / 0.17);
    --color-tgb22-badge: #67e8f9;
    --color-tgb22-badge: oklch(0.865 0.115 207.1);
    --color-tgb22-btn: #121734;
    --color-tgb22-btn: oklch(0.218 0.057 273.4);
    --color-tgb22-av1: #164e63;
    --color-tgb22-av1: oklch(0.398 0.066 227.4);
    --color-tgb22-av2: #3b2a6b;
    --color-tgb22-av2: oklch(0.342 0.109 291.7);
    --color-tgb22-av3: #5b2161;
    --color-tgb22-av3: oklch(0.362 0.121 323.8);
    --color-tgb22-focus: #67e8f9;
    --color-tgb22-focus: oklch(0.865 0.115 207.1);
  }
}

.tgb-22[data-theme="dark"] {
  --color-tgb22-bg: #0a0d1c;
  --color-tgb22-bg: oklch(0.165 0.032 273.8);
  --color-tgb22-glow1: #67e8f912;
  --color-tgb22-glow1: oklch(0.865 0.115 207.1 / 0.07);
  --color-tgb22-glow2: #a78bfa1a;
  --color-tgb22-glow2: oklch(0.709 0.159 293.5 / 0.1);
  --color-tgb22-card: #ffffff08;
  --color-tgb22-card: oklch(1 0 0 / 0.03);
  --color-tgb22-ink: #e9ecf7;
  --color-tgb22-ink: oklch(0.944 0.015 273.8);
  --color-tgb22-mut: #9ba2bf;
  --color-tgb22-mut: oklch(0.716 0.043 274.6);
  --color-tgb22-line: #94a3b82b;
  --color-tgb22-line: oklch(0.711 0.035 256.8 / 0.17);
  --color-tgb22-badge: #67e8f9;
  --color-tgb22-badge: oklch(0.865 0.115 207.1);
  --color-tgb22-btn: #121734;
  --color-tgb22-btn: oklch(0.218 0.057 273.4);
  --color-tgb22-av1: #164e63;
  --color-tgb22-av1: oklch(0.398 0.066 227.4);
  --color-tgb22-av2: #3b2a6b;
  --color-tgb22-av2: oklch(0.342 0.109 291.7);
  --color-tgb22-av3: #5b2161;
  --color-tgb22-av3: oklch(0.362 0.121 323.8);
  --color-tgb22-focus: #67e8f9;
  --color-tgb22-focus: oklch(0.865 0.115 207.1);
}
```

## JavaScript
```js
(() => {
  const btn = document.getElementById('tgb-22-btn');
  if (!btn || btn.dataset.wired) return;
  btn.dataset.wired = '1';
  const status = document.getElementById('tgb-22-status');
  const idle = btn.querySelector('[data-label="idle"]');
  const done = btn.querySelector('[data-label="done"]');
  const clamp = (v) => Math.max(0, Math.min(100, v));
  const aim = (e) => {
    const r = btn.getBoundingClientRect();
    if (!r.width || !r.height) return;
    btn.style.setProperty('--tgb22-x', clamp((e.clientX - r.left) / r.width * 100).toFixed(1) + '%');
    btn.style.setProperty('--tgb22-y', clamp((e.clientY - r.top) / r.height * 100).toFixed(1) + '%');
  };
  btn.addEventListener('pointerenter', (e) => { btn.setAttribute('data-lit', ''); aim(e); });
  btn.addEventListener('pointermove', aim);
  btn.addEventListener('pointerdown', aim);
  btn.addEventListener('pointerleave', () => {
    btn.removeAttribute('data-lit');
    // Removing the inline values lets the registered 50% initial values glide back to centre.
    btn.style.removeProperty('--tgb22-x');
    btn.style.removeProperty('--tgb22-y');
  });
  btn.addEventListener('click', () => {
    if (btn.hasAttribute('data-done')) return;
    btn.setAttribute('data-done', '');
    btn.setAttribute('aria-disabled', 'true');
    if (idle) idle.hidden = true;
    if (done) done.hidden = false;
    if (status) status.textContent = "You're #2,419 in line. Invites go out Friday.";
  });
})();
```
