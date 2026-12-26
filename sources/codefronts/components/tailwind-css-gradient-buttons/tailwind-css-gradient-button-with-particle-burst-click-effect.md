---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-gradient-button-with-particle-burst-click-effect/"
title: "Tailwind CSS Gradient Button with Particle Burst Click Effect"
section: "components"
category: "tailwind-css-gradient-buttons"
category_name: "Tailwind CSS Gradient Buttons"
description: "A Complete purchase button that bursts ten soft gradient particles from the exact point you click &mdash; each flying outward along its own angle with CSS…"
has_js: "true"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS Gradient Button with Particle Burst Click Effect
Source: https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-gradient-button-with-particle-burst-click-effect/

A Complete purchase button that bursts ten soft gradient particles from the exact point you click &mdash; each flying outward along its own angle with CSS cos()/sin(), shrinking, blurring and fading in 800ms &mdash; while the button flashes success-green and a live region confirms the order. The particles are a fixed pool of ten aria-hidden spans in the markup: the script only writes their --tgb17-* custom properties and toggles data-fly, so rapid clicks never pile up DOM nodes.
## HTML
```html
<section class="tgb-17 w-full min-h-svh grid place-items-center overflow-x-clip bg-tgb17-bg bg-[radial-gradient(80%_60%_at_15%_-10%,var(--color-tgb17-glow),transparent_60%),radial-gradient(70%_60%_at_100%_110%,var(--color-tgb17-glow2),transparent_60%)] px-4 py-14 font-tgb17-sans text-tgb17-ink antialiased" aria-label="Tailwind CSS gradient button with particle burst click effect demo">
  <article class="w-full max-w-[32rem] rounded-[24px] bg-tgb17-card p-6 shadow-tgb17-card ring-1 ring-tgb17-line sm:p-8">
    <p class="inline-flex items-center gap-2 text-[11.5px] font-bold tracking-[0.16em] text-tgb17-kicker uppercase"><svg viewBox="0 0 16 16" width="12" height="12" aria-hidden="true" focusable="false"><path d="M8 1.5 9.6 6.4 14.5 8 9.6 9.6 8 14.5 6.4 9.6 1.5 8l4.9-1.6Z" fill="currentColor"/></svg>Checkout · Step 3 of 3</p>
    <h2 class="mt-3 text-[clamp(22px,3.6vw,27px)] leading-[1.15] font-bold tracking-[-0.025em] text-balance">Confirm your order</h2>
    <p class="mt-2 text-[14.5px] leading-relaxed text-tgb17-mut text-pretty">Your starter kit ships tomorrow from Portland. You'll get tracking by email the moment it leaves.</p>
    <div class="mt-6 flex flex-wrap items-center justify-between gap-4 rounded-2xl bg-tgb17-sub p-4 ring-1 ring-tgb17-line">
      <div class="flex min-w-0 items-center gap-3">
        <div aria-hidden="true" class="grid size-11 shrink-0 place-items-center rounded-xl bg-linear-135 from-tgb17-c1 via-tgb17-c2 to-tgb17-c3 text-white"><svg viewBox="0 0 24 24" width="20" height="20" focusable="false"><path d="M5 8h11v6a5 5 0 0 1-5 5h-1a5 5 0 0 1-5-5Z M16 10h1.5a2.5 2.5 0 0 1 0 5H16 M8 3.5v2M11 3v2.5M14 3.5v2" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
        <div class="min-w-0">
          <p class="text-[11px] font-semibold tracking-[0.14em] text-tgb17-mut uppercase">Order total</p>
          <p class="text-[22px] leading-tight font-bold tracking-[-0.02em] tabular-nums">$47.00</p>
        </div>
      </div>
      <button id="tgb-17-btn" type="button" class="group relative isolate inline-flex min-h-12 items-center justify-center gap-2 rounded-[13px] bg-linear-135 from-tgb17-c1 via-tgb17-c2 via-55% to-tgb17-c3 px-5.5 text-[14.5px] font-semibold tracking-[0.005em] text-white shadow-tgb17-btn transition-[translate,scale,box-shadow] duration-200 hover:-translate-y-0.5 active:translate-y-0 active:scale-[.98] focus-visible:outline-2 focus-visible:outline-offset-3 focus-visible:outline-tgb17-c2 data-firing:shadow-tgb17-btn-ok max-[430px]:w-full motion-reduce:transition-none motion-reduce:hover:translate-y-0">
        <span aria-hidden="true" class="absolute inset-0 -z-10 rounded-[inherit] bg-linear-135 from-tgb17-ok to-tgb17-ok2 opacity-0 transition-opacity duration-300 group-data-firing:opacity-100 motion-reduce:transition-none"></span>
        <span aria-hidden="true" class="pointer-events-none absolute inset-x-4 top-0 h-px bg-linear-to-r from-transparent via-white/50 to-transparent"></span>
        <svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true" focusable="false" class="shrink-0 opacity-90"><rect x="4" y="11" width="16" height="10" rx="2" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M8 11V7a4 4 0 0 1 8 0v4" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>
        Complete purchase
        <span data-spark aria-hidden="true" class="pointer-events-none absolute top-(--tgb17-y) left-(--tgb17-x) size-(--tgb17-s) -translate-1/2 rounded-full bg-[radial-gradient(circle_at_40%_40%,var(--color-tgb17-core)_0%,var(--color-tgb17-spark)_45%,transparent_75%)] opacity-0 even:bg-[radial-gradient(circle_at_40%_40%,var(--color-tgb17-core)_0%,var(--color-tgb17-spark2)_45%,transparent_75%)] data-fly:animate-tgb17-fly motion-reduce:hidden"></span>
        <span data-spark aria-hidden="true" class="pointer-events-none absolute top-(--tgb17-y) left-(--tgb17-x) size-(--tgb17-s) -translate-1/2 rounded-full bg-[radial-gradient(circle_at_40%_40%,var(--color-tgb17-core)_0%,var(--color-tgb17-spark)_45%,transparent_75%)] opacity-0 even:bg-[radial-gradient(circle_at_40%_40%,var(--color-tgb17-core)_0%,var(--color-tgb17-spark2)_45%,transparent_75%)] data-fly:animate-tgb17-fly motion-reduce:hidden"></span>
        <span data-spark aria-hidden="true" class="pointer-events-none absolute top-(--tgb17-y) left-(--tgb17-x) size-(--tgb17-s) -translate-1/2 rounded-full bg-[radial-gradient(circle_at_40%_40%,var(--color-tgb17-core)_0%,var(--color-tgb17-spark)_45%,transparent_75%)] opacity-0 even:bg-[radial-gradient(circle_at_40%_40%,var(--color-tgb17-core)_0%,var(--color-tgb17-spark2)_45%,transparent_75%)] data-fly:animate-tgb17-fly motion-reduce:hidden"></span>
        <span data-spark aria-hidden="true" class="pointer-events-none absolute top-(--tgb17-y) left-(--tgb17-x) size-(--tgb17-s) -translate-1/2 rounded-full bg-[radial-gradient(circle_at_40%_40%,var(--color-tgb17-core)_0%,var(--color-tgb17-spark)_45%,transparent_75%)] opacity-0 even:bg-[radial-gradient(circle_at_40%_40%,var(--color-tgb17-core)_0%,var(--color-tgb17-spark2)_45%,transparent_75%)] data-fly:animate-tgb17-fly motion-reduce:hidden"></span>
        <span data-spark aria-hidden="true" class="pointer-events-none absolute top-(--tgb17-y) left-(--tgb17-x) size-(--tgb17-s) -translate-1/2 rounded-full bg-[radial-gradient(circle_at_40%_40%,var(--color-tgb17-core)_0%,var(--color-tgb17-spark)_45%,transparent_75%)] opacity-0 even:bg-[radial-gradient(circle_at_40%_40%,var(--color-tgb17-core)_0%,var(--color-tgb17-spark2)_45%,transparent_75%)] data-fly:animate-tgb17-fly motion-reduce:hidden"></span>
        <span data-spark aria-hidden="true" class="pointer-events-none absolute top-(--tgb17-y) left-(--tgb17-x) size-(--tgb17-s) -translate-1/2 rounded-full bg-[radial-gradient(circle_at_40%_40%,var(--color-tgb17-core)_0%,var(--color-tgb17-spark)_45%,transparent_75%)] opacity-0 even:bg-[radial-gradient(circle_at_40%_40%,var(--color-tgb17-core)_0%,var(--color-tgb17-spark2)_45%,transparent_75%)] data-fly:animate-tgb17-fly motion-reduce:hidden"></span>
        <span data-spark aria-hidden="true" class="pointer-events-none absolute top-(--tgb17-y) left-(--tgb17-x) size-(--tgb17-s) -translate-1/2 rounded-full bg-[radial-gradient(circle_at_40%_40%,var(--color-tgb17-core)_0%,var(--color-tgb17-spark)_45%,transparent_75%)] opacity-0 even:bg-[radial-gradient(circle_at_40%_40%,var(--color-tgb17-core)_0%,var(--color-tgb17-spark2)_45%,transparent_75%)] data-fly:animate-tgb17-fly motion-reduce:hidden"></span>
        <span data-spark aria-hidden="true" class="pointer-events-none absolute top-(--tgb17-y) left-(--tgb17-x) size-(--tgb17-s) -translate-1/2 rounded-full bg-[radial-gradient(circle_at_40%_40%,var(--color-tgb17-core)_0%,var(--color-tgb17-spark)_45%,transparent_75%)] opacity-0 even:bg-[radial-gradient(circle_at_40%_40%,var(--color-tgb17-core)_0%,var(--color-tgb17-spark2)_45%,transparent_75%)] data-fly:animate-tgb17-fly motion-reduce:hidden"></span>
        <span data-spark aria-hidden="true" class="pointer-events-none absolute top-(--tgb17-y) left-(--tgb17-x) size-(--tgb17-s) -translate-1/2 rounded-full bg-[radial-gradient(circle_at_40%_40%,var(--color-tgb17-core)_0%,var(--color-tgb17-spark)_45%,transparent_75%)] opacity-0 even:bg-[radial-gradient(circle_at_40%_40%,var(--color-tgb17-core)_0%,var(--color-tgb17-spark2)_45%,transparent_75%)] data-fly:animate-tgb17-fly motion-reduce:hidden"></span>
        <span data-spark aria-hidden="true" class="pointer-events-none absolute top-(--tgb17-y) left-(--tgb17-x) size-(--tgb17-s) -translate-1/2 rounded-full bg-[radial-gradient(circle_at_40%_40%,var(--color-tgb17-core)_0%,var(--color-tgb17-spark)_45%,transparent_75%)] opacity-0 even:bg-[radial-gradient(circle_at_40%_40%,var(--color-tgb17-core)_0%,var(--color-tgb17-spark2)_45%,transparent_75%)] data-fly:animate-tgb17-fly motion-reduce:hidden"></span>
      </button>
    </div>
    <dl class="mt-4 grid grid-cols-2 gap-3 text-[13px]">
      <div class="rounded-xl px-3.5 py-3 ring-1 ring-tgb17-line"><dt class="text-tgb17-mut">Item</dt><dd class="mt-0.5 font-semibold">AeroPress Starter Kit</dd></div>
      <div class="rounded-xl px-3.5 py-3 ring-1 ring-tgb17-line"><dt class="text-tgb17-mut">Delivery</dt><dd class="mt-0.5 font-semibold tabular-nums">Thu, Oct 30</dd></div>
    </dl>
    <p id="tgb-17-status" role="status" aria-live="polite" class="mt-5 font-tgb17-mono text-[12.5px] text-tgb17-mut tabular-nums data-done:text-tgb17-ok-ink">Charged to Visa •••• 4242 · click anywhere on the button</p>
  </article>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tgb17-bg: #f3f2ff;
  --color-tgb17-bg: oklch(0.966 0.017 289.6);
  --color-tgb17-glow: #c7bfff99;
  --color-tgb17-glow: oklch(0.833 0.089 290.0 / 0.60);
  --color-tgb17-glow2: #a5f3fc66;
  --color-tgb17-glow2: oklch(0.917 0.077 205.0 / 0.40);
  --color-tgb17-card: #ffffff;
  --color-tgb17-card: oklch(1.000 0.000 0.0);
  --color-tgb17-sub: #f7f6fe;
  --color-tgb17-sub: oklch(0.976 0.011 292.0);
  --color-tgb17-line: #e3e1f4;
  --color-tgb17-line: oklch(0.917 0.026 290.7);
  --color-tgb17-ink: #16152b;
  --color-tgb17-ink: oklch(0.209 0.043 284.1);
  --color-tgb17-mut: #59576f;
  --color-tgb17-mut: oklch(0.468 0.039 288.6);
  --color-tgb17-kicker: #6d28d9;
  --color-tgb17-kicker: oklch(0.491 0.241 292.6);
  --color-tgb17-c1: #4f46e5;
  --color-tgb17-c1: oklch(0.511 0.230 277.0);
  --color-tgb17-c2: #7c3aed;
  --color-tgb17-c2: oklch(0.541 0.247 293.0);
  --color-tgb17-c3: #0e7490;
  --color-tgb17-c3: oklch(0.520 0.094 223.1);
  --color-tgb17-ok: #15803d;
  --color-tgb17-ok: oklch(0.527 0.137 150.1);
  --color-tgb17-ok2: #0e7490;
  --color-tgb17-ok2: oklch(0.520 0.094 223.1);
  --color-tgb17-ok-ink: #15803d;
  --color-tgb17-ok-ink: oklch(0.527 0.137 150.1);
  --color-tgb17-core: #ede9fe;
  --color-tgb17-core: oklch(0.943 0.028 294.6);
  --color-tgb17-spark: #8b5cf6;
  --color-tgb17-spark: oklch(0.606 0.219 292.7);
  --color-tgb17-spark2: #06b6d4;
  --color-tgb17-spark2: oklch(0.715 0.126 215.2);
  --font-tgb17-sans: 'Sora', system-ui, sans-serif;
  --font-tgb17-mono: 'Geist Mono', ui-monospace, monospace;
  --shadow-tgb17-card: 0 1px 2px oklch(0.3 0.05 285 / 0.06), 0 32px 64px -32px oklch(0.35 0.12 285 / 0.38);
  --shadow-tgb17-btn: 0 14px 28px -12px oklch(0.5 0.22 285 / 0.6), inset 0 1px 0 oklch(1 0 0 / 0.24);
  --shadow-tgb17-btn-ok: 0 20px 40px -14px oklch(0.6 0.16 155 / 0.65), inset 0 1px 0 oklch(1 0 0 / 0.24);
  --animate-tgb17-fly: tgb17-fly 0.8s cubic-bezier(0.2, 0.7, 0.3, 1) both;

  @keyframes tgb17-fly {
    0% {
      opacity: 1;
      transform: translate(0, 0) scale(1);
      filter: blur(0);
    }

    100% {
      opacity: 0;
      transform: translate(calc(cos(var(--tgb17-a)) * var(--tgb17-d)), calc(sin(var(--tgb17-a)) * var(--tgb17-d))) scale(0.2);
      filter: blur(2px);
    }
  }
}
/* Root rule: the full-bleed contract, stated in CSS as well as in the markup's utilities, so the
   stage is sized before the browser build compiles. */

.tgb-17 {
  width: 100%;
  min-height: 100svh;
}
/* Dark palette: the same tokens re-pointed, so every utility (and every /opacity modifier) follows.
   Button stops stay deep (white text 5:1+); particles brighten to read on navy. */

@media (prefers-color-scheme: dark) {
  .tgb-17:not([data-theme="light"]) {
    --color-tgb17-bg: #0a0e1c;
    --color-tgb17-bg: oklch(0.168 0.030 270.8);
    --color-tgb17-glow: #7c6cff33;
    --color-tgb17-glow: oklch(0.624 0.210 283.4 / 0.20);
    --color-tgb17-glow2: #22d3ee1f;
    --color-tgb17-glow2: oklch(0.797 0.134 211.5 / 0.12);
    --color-tgb17-card: #141a2e;
    --color-tgb17-card: oklch(0.223 0.040 270.2);
    --color-tgb17-sub: #1a2139;
    --color-tgb17-sub: oklch(0.254 0.047 270.5);
    --color-tgb17-line: #283050;
    --color-tgb17-line: oklch(0.318 0.058 272.1);
    --color-tgb17-ink: #e8ebf7;
    --color-tgb17-ink: oklch(0.941 0.016 274.8);
    --color-tgb17-mut: #9ea6c0;
    --color-tgb17-mut: oklch(0.727 0.039 271.9);
    --color-tgb17-kicker: #c4b5fd;
    --color-tgb17-kicker: oklch(0.811 0.101 293.6);
    --color-tgb17-ok-ink: #86efac;
    --color-tgb17-ok-ink: oklch(0.871 0.136 154.4);
    --color-tgb17-core: #ffffff;
    --color-tgb17-core: oklch(1.000 0.000 0.0);
    --color-tgb17-spark: #c4b5fd;
    --color-tgb17-spark: oklch(0.811 0.101 293.6);
    --color-tgb17-spark2: #67e8f9;
    --color-tgb17-spark2: oklch(0.865 0.115 207.1);
  }
}

.tgb-17[data-theme="dark"] {
  --color-tgb17-bg: #0a0e1c;
  --color-tgb17-bg: oklch(0.168 0.030 270.8);
  --color-tgb17-glow: #7c6cff33;
  --color-tgb17-glow: oklch(0.624 0.210 283.4 / 0.20);
  --color-tgb17-glow2: #22d3ee1f;
  --color-tgb17-glow2: oklch(0.797 0.134 211.5 / 0.12);
  --color-tgb17-card: #141a2e;
  --color-tgb17-card: oklch(0.223 0.040 270.2);
  --color-tgb17-sub: #1a2139;
  --color-tgb17-sub: oklch(0.254 0.047 270.5);
  --color-tgb17-line: #283050;
  --color-tgb17-line: oklch(0.318 0.058 272.1);
  --color-tgb17-ink: #e8ebf7;
  --color-tgb17-ink: oklch(0.941 0.016 274.8);
  --color-tgb17-mut: #9ea6c0;
  --color-tgb17-mut: oklch(0.727 0.039 271.9);
  --color-tgb17-kicker: #c4b5fd;
  --color-tgb17-kicker: oklch(0.811 0.101 293.6);
  --color-tgb17-ok-ink: #86efac;
  --color-tgb17-ok-ink: oklch(0.871 0.136 154.4);
  --color-tgb17-core: #ffffff;
  --color-tgb17-core: oklch(1.000 0.000 0.0);
  --color-tgb17-spark: #c4b5fd;
  --color-tgb17-spark: oklch(0.811 0.101 293.6);
  --color-tgb17-spark2: #67e8f9;
  --color-tgb17-spark2: oklch(0.865 0.115 207.1);
}
```

## JavaScript
```js
(function () {
  var btn = document.getElementById('tgb-17-btn');
  var status = document.getElementById('tgb-17-status');
  if (!btn || btn.hasAttribute('data-wired')) return;
  btn.setAttribute('data-wired', '');
  var sparks = btn.querySelectorAll('[data-spark]');
  var reduced = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var flashTimer, cleanTimer, order = 4471;
  btn.addEventListener('click', function (e) {
    btn.setAttribute('data-firing', '');
    clearTimeout(flashTimer);
    flashTimer = setTimeout(function () { btn.removeAttribute('data-firing'); }, 420);
    if (status) { status.setAttribute('data-done', ''); status.textContent = '✓ Order #NR-' + order++ + ' confirmed · receipt sent'; }
    if (reduced) return;
    var r = btn.getBoundingClientRect();
    var keyboard = e.detail === 0;
    var x = keyboard ? r.width / 2 : e.clientX - r.left;
    var y = keyboard ? r.height / 2 : e.clientY - r.top;
    for (var i = 0; i < sparks.length; i++) {
      var s = sparks[i];
      s.style.setProperty('--tgb17-x', x + 'px');
      s.style.setProperty('--tgb17-y', y + 'px');
      s.style.setProperty('--tgb17-a', (Math.random() * Math.PI * 2) + 'rad');
      s.style.setProperty('--tgb17-d', (60 + Math.random() * 30) + 'px');
      s.style.setProperty('--tgb17-s', (12 + Math.random() * 8) + 'px');
      s.removeAttribute('data-fly');
      void s.offsetWidth;
      s.setAttribute('data-fly', '');
    }
    clearTimeout(cleanTimer);
    cleanTimer = setTimeout(function () {
      for (var j = 0; j < sparks.length; j++) sparks[j].removeAttribute('data-fly');
    }, 900);
  });
})();
```
