---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-checkout-button-with-loading-and-success-states/"
title: "Tailwind CSS Checkout Button with Loading and Success States"
section: "components"
category: "tailwind-css-gradient-buttons"
category_name: "Tailwind CSS Gradient Buttons"
description: "An order-summary card whose Pay $95.04 button runs a full idle &rarr; processing &rarr; confirmed flow. The script writes one attribute, data-state, and…"
has_js: "true"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS Checkout Button with Loading and Success States
Source: https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-checkout-button-with-loading-and-success-states/

An order-summary card whose Pay $95.04 button runs a full idle &rarr; processing &rarr; confirmed flow. The script writes one attribute, data-state, and three label layers stacked in a single grid cell crossfade with group-data-[state=busy]: / group-data-[state=done]: &mdash; a spinner, then a check mark that draws itself while a solid green layer fades over the blue&rarr;teal&rarr;green trust gradient. A live region announces each step, and aria-disabled blocks double charges from mouse and keyboard alike.
## HTML
```html
<section class="tgb-16 w-full min-h-svh grid place-items-center bg-tgb16-bg bg-[radial-gradient(60%_50%_at_50%_0%,var(--color-tgb16-glow),transparent_70%)] px-4 py-14 font-tgb16-sans text-tgb16-ink antialiased" aria-label="Tailwind CSS checkout button with loading and success states demo">
  <article class="w-full max-w-[25rem] rounded-[24px] bg-tgb16-card p-6 shadow-tgb16-card ring-1 ring-tgb16-line sm:p-7">
    <header class="flex items-center justify-between gap-3">
      <h2 class="text-[18px] font-extrabold tracking-[-0.02em]">Order summary</h2>
      <p class="inline-flex items-center gap-1.5 rounded-full bg-tgb16-ok/10 px-2.5 py-1 text-[12px] font-bold text-tgb16-ok ring-1 ring-tgb16-ok/20 ring-inset"><svg viewBox="0 0 20 20" width="13" height="13" aria-hidden="true" focusable="false"><rect x="4" y="9" width="12" height="8" rx="1.8" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M7 9V6.5a3 3 0 0 1 6 0V9" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>Secure checkout</p>
    </header>
    <div class="mt-5 flex items-center gap-3.5 rounded-2xl bg-tgb16-sub p-3 ring-1 ring-tgb16-line">
      <div aria-hidden="true" class="grid size-14 shrink-0 place-items-center rounded-xl bg-linear-to-br from-tgb16-swatch-a to-tgb16-swatch-b text-tgb16-swatch-ink"><svg viewBox="0 0 24 24" width="26" height="26" focusable="false"><path d="M8.5 3.5 4 6l1.5 4.5 2-1v11h9v-11l2 1L20 6l-4.5-2.5c-.5 1.4-1.9 2.3-3.5 2.3s-3-.9-3.5-2.3Z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg></div>
      <div class="min-w-0 flex-1">
        <p class="truncate text-[14.5px] font-bold">Linen overshirt</p>
        <p class="mt-0.5 text-[12.5px] text-tgb16-mut">Sand · Size M · Qty 1</p>
      </div>
      <p class="text-[14.5px] font-bold tabular-nums">$88.00</p>
    </div>
    <dl class="mt-5 grid gap-2.5 text-[14px]">
      <div class="flex justify-between"><dt class="text-tgb16-mut">Subtotal</dt><dd class="font-semibold tabular-nums">$88.00</dd></div>
      <div class="flex justify-between"><dt class="text-tgb16-mut">Shipping <span class="text-[12.5px]">· 2–4 days</span></dt><dd class="font-bold text-tgb16-ok">Free</dd></div>
      <div class="flex justify-between"><dt class="text-tgb16-mut">Tax</dt><dd class="font-semibold tabular-nums">$7.04</dd></div>
      <div class="mt-2 flex items-end justify-between border-t border-dashed border-tgb16-line pt-4"><dt class="text-[15px] font-bold">Total <span class="ms-1 text-[12px] font-semibold text-tgb16-mut">USD</span></dt><dd class="text-[24px] leading-none font-extrabold tracking-[-0.02em] tabular-nums">$95.04</dd></div>
    </dl>
    <p class="mt-5 flex items-center gap-2.5 rounded-xl px-3 py-2.5 text-[13px] text-tgb16-mut ring-1 ring-tgb16-line"><span aria-hidden="true" class="rounded-[5px] bg-tgb16-ink px-1.5 py-0.5 text-[10px] font-extrabold tracking-[0.06em] text-tgb16-card">VISA</span><span class="tabular-nums"><span class="sr-only">Visa ending in </span><span aria-hidden="true">•••• </span>4242</span><span class="ms-auto tabular-nums">Exp 08/29</span></p>
    <button id="tgb-16-pay" type="button" data-state="idle" class="group relative isolate mt-4 grid min-h-14 w-full place-items-center overflow-hidden rounded-[14px] bg-linear-110 from-tgb16-a via-tgb16-b via-55% to-tgb16-c bg-[length:170%_100%] bg-[position:0%_50%] px-6 text-[16px] font-extrabold text-white shadow-tgb16-btn transition-[background-position,translate,scale,box-shadow,filter] duration-500 ease-[cubic-bezier(.16,1,.3,1)] hover:-translate-y-0.5 hover:bg-[position:100%_50%] hover:shadow-tgb16-btn-hover active:translate-y-0 active:scale-[.99] focus-visible:outline-3 focus-visible:outline-offset-3 focus-visible:outline-tgb16-b data-[state=busy]:cursor-progress data-[state=busy]:saturate-[.85] data-[state=busy]:hover:translate-y-0 data-[state=done]:cursor-default data-[state=done]:hover:translate-y-0 motion-reduce:transition-none motion-reduce:hover:translate-y-0">
      <span aria-hidden="true" class="absolute inset-0 -z-10 bg-linear-110 from-tgb16-paid to-tgb16-paid2 opacity-0 transition-opacity duration-300 group-data-[state=done]:opacity-100 motion-reduce:transition-none"></span>
      <span aria-hidden="true" class="pointer-events-none absolute inset-x-6 top-0 h-px bg-linear-to-r from-transparent via-white/50 to-transparent"></span>
      <span class="col-start-1 row-start-1 inline-flex items-center gap-2.5 transition-[opacity,translate] duration-300 group-data-[state=busy]:-translate-y-2 group-data-[state=busy]:opacity-0 group-data-[state=done]:-translate-y-2 group-data-[state=done]:opacity-0 motion-reduce:transition-none">
        <svg viewBox="0 0 24 24" width="17" height="17" aria-hidden="true" focusable="false" class="shrink-0"><rect x="4" y="10" width="16" height="10" rx="2" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M8 10V7a4 4 0 0 1 8 0v3" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>
        <span class="tabular-nums">Pay $95.04</span>
      </span>
      <span aria-hidden="true" class="col-start-1 row-start-1 inline-flex translate-y-2 items-center gap-2.5 opacity-0 transition-[opacity,translate] duration-300 group-data-[state=busy]:translate-y-0 group-data-[state=busy]:opacity-100 motion-reduce:transition-none">
        <span class="size-[18px] animate-spin rounded-full border-[2.5px] border-white/35 border-t-white motion-reduce:animate-none"></span>
        Processing…
      </span>
      <span aria-hidden="true" class="col-start-1 row-start-1 inline-flex translate-y-2 items-center gap-2.5 opacity-0 transition-[opacity,translate] duration-300 group-data-[state=done]:translate-y-0 group-data-[state=done]:opacity-100 motion-reduce:transition-none">
        <svg viewBox="0 0 24 24" width="19" height="19" focusable="false" class="shrink-0"><path d="m5 12.5 4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" class="[stroke-dasharray:24] [stroke-dashoffset:24] transition-[stroke-dashoffset] delay-150 duration-500 ease-out group-data-[state=done]:[stroke-dashoffset:0] motion-reduce:transition-none"/></svg>
        Payment confirmed
      </span>
    </button>
    <p id="tgb-16-status" role="status" aria-live="polite" class="sr-only"></p>
    <p class="mt-4 flex items-center justify-center gap-1.5 text-[12.5px] text-tgb16-mut"><svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true" focusable="false" class="shrink-0"><path d="M12 3 5 6v5c0 4.4 3 8.4 7 9.6 4-1.2 7-5.2 7-9.6V6Z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>256-bit encrypted · 30-day free returns</p>
  </article>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tgb16-bg: #edf2f7;
  --color-tgb16-bg: oklch(0.959 0.009 247.9);
  --color-tgb16-glow: #bae6fd80;
  --color-tgb16-glow: oklch(0.901 0.055 230.9 / 0.50);
  --color-tgb16-card: #ffffff;
  --color-tgb16-card: oklch(1.000 0.000 0.0);
  --color-tgb16-sub: #f5f8fb;
  --color-tgb16-sub: oklch(0.978 0.005 247.9);
  --color-tgb16-ink: #0f1b2d;
  --color-tgb16-ink: oklch(0.221 0.039 258.3);
  --color-tgb16-mut: #566578;
  --color-tgb16-mut: oklch(0.501 0.036 254.5);
  --color-tgb16-line: #e0e7ef;
  --color-tgb16-line: oklch(0.925 0.013 251.6);
  --color-tgb16-a: #0369a1;
  --color-tgb16-a: oklch(0.500 0.119 242.7);
  --color-tgb16-b: #0f766e;
  --color-tgb16-b: oklch(0.511 0.086 186.4);
  --color-tgb16-c: #047857;
  --color-tgb16-c: oklch(0.508 0.105 165.6);
  --color-tgb16-paid: #047857;
  --color-tgb16-paid: oklch(0.508 0.105 165.6);
  --color-tgb16-paid2: #065f46;
  --color-tgb16-paid2: oklch(0.432 0.086 166.9);
  --color-tgb16-ok: #047857;
  --color-tgb16-ok: oklch(0.508 0.105 165.6);
  --color-tgb16-swatch-a: #ece2d0;
  --color-tgb16-swatch-a: oklch(0.916 0.026 82.4);
  --color-tgb16-swatch-b: #d2bf9c;
  --color-tgb16-swatch-b: oklch(0.812 0.052 82.7);
  --color-tgb16-swatch-ink: #6b5532;
  --color-tgb16-swatch-ink: oklch(0.463 0.058 78.2);
  --font-tgb16-sans: 'Manrope', system-ui, sans-serif;
  --shadow-tgb16-card: 0 1px 2px oklch(0.3 0.03 240 / 0.06), 0 30px 60px -30px oklch(0.35 0.06 240 / 0.35);
  --shadow-tgb16-btn: 0 12px 28px -10px oklch(0.5 0.1 185 / 0.55), inset 0 1px 0 oklch(1 0 0 / 0.22);
  --shadow-tgb16-btn-hover: 0 18px 38px -12px oklch(0.5 0.12 165 / 0.6), inset 0 1px 0 oklch(1 0 0 / 0.22);
}
/* Root rule: the full-bleed contract, stated in CSS as well as in the markup's utilities, so the
   stage is sized before the browser build compiles. */

.tgb-16 {
  width: 100%;
  min-height: 100svh;
}
/* Dark palette: the same tokens re-pointed, so every utility (and every /opacity modifier) follows.
   The button stops stay deep so white text holds 5:1. */

@media (prefers-color-scheme: dark) {
  .tgb-16:not([data-theme="light"]) {
    --color-tgb16-bg: #07101b;
    --color-tgb16-bg: oklch(0.170 0.027 253.4);
    --color-tgb16-glow: #0c4a6e66;
    --color-tgb16-glow: oklch(0.391 0.085 240.9 / 0.40);
    --color-tgb16-card: #0e1826;
    --color-tgb16-card: oklch(0.207 0.032 256.9);
    --color-tgb16-sub: #132133;
    --color-tgb16-sub: oklch(0.245 0.040 255.2);
    --color-tgb16-ink: #e8f0f8;
    --color-tgb16-ink: oklch(0.951 0.014 248.0);
    --color-tgb16-mut: #9fb1c4;
    --color-tgb16-mut: oklch(0.753 0.034 249.7);
    --color-tgb16-line: #22324a;
    --color-tgb16-line: oklch(0.315 0.048 258.3);
    --color-tgb16-ok: #6ee7b7;
    --color-tgb16-ok: oklch(0.845 0.130 165.0);
    --color-tgb16-swatch-a: #4a4436;
    --color-tgb16-swatch-a: oklch(0.388 0.024 87.6);
    --color-tgb16-swatch-b: #6e5f45;
    --color-tgb16-swatch-b: oklch(0.493 0.043 81.1);
    --color-tgb16-swatch-ink: #f1e6d0;
    --color-tgb16-swatch-ink: oklch(0.928 0.032 84.6);
  }
}

.tgb-16[data-theme="dark"] {
  --color-tgb16-bg: #07101b;
  --color-tgb16-bg: oklch(0.170 0.027 253.4);
  --color-tgb16-glow: #0c4a6e66;
  --color-tgb16-glow: oklch(0.391 0.085 240.9 / 0.40);
  --color-tgb16-card: #0e1826;
  --color-tgb16-card: oklch(0.207 0.032 256.9);
  --color-tgb16-sub: #132133;
  --color-tgb16-sub: oklch(0.245 0.040 255.2);
  --color-tgb16-ink: #e8f0f8;
  --color-tgb16-ink: oklch(0.951 0.014 248.0);
  --color-tgb16-mut: #9fb1c4;
  --color-tgb16-mut: oklch(0.753 0.034 249.7);
  --color-tgb16-line: #22324a;
  --color-tgb16-line: oklch(0.315 0.048 258.3);
  --color-tgb16-ok: #6ee7b7;
  --color-tgb16-ok: oklch(0.845 0.130 165.0);
  --color-tgb16-swatch-a: #4a4436;
  --color-tgb16-swatch-a: oklch(0.388 0.024 87.6);
  --color-tgb16-swatch-b: #6e5f45;
  --color-tgb16-swatch-b: oklch(0.493 0.043 81.1);
  --color-tgb16-swatch-ink: #f1e6d0;
  --color-tgb16-swatch-ink: oklch(0.928 0.032 84.6);
}
```

## JavaScript
```js
(function () {
  var btn = document.getElementById('tgb-16-pay');
  var status = document.getElementById('tgb-16-status');
  if (!btn || btn.hasAttribute('data-wired')) return;
  btn.setAttribute('data-wired', '');
  function say(text) { if (status) status.textContent = text; }
  btn.addEventListener('click', function () {
    if (btn.getAttribute('data-state') !== 'idle') return;
    btn.setAttribute('data-state', 'busy');
    btn.setAttribute('aria-disabled', 'true');
    say('Processing payment of $95.04…');
    setTimeout(function () {
      btn.setAttribute('data-state', 'done');
      say('Payment confirmed. Order LN-20418 is on its way.');
    }, 1800);
    setTimeout(function () {
      btn.setAttribute('data-state', 'idle');
      btn.removeAttribute('aria-disabled');
      say('');
    }, 5000);
  });
})();
```
