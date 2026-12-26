---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-hold-to-confirm-button-with-conic-gradient-progress-ring/"
title: "Tailwind CSS Hold to Confirm Button with Conic Gradient Progress Ring"
section: "components"
category: "tailwind-css-gradient-buttons"
category_name: "Tailwind CSS Gradient Buttons"
description: "A destructive-action button you must press and hold: a conic-gradient ring charges around the pill, the core floods with an infrared gradient, the whole…"
has_js: "true"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS Hold to Confirm Button with Conic Gradient Progress Ring
Source: https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-hold-to-confirm-button-with-conic-gradient-progress-ring/

A destructive-action button you must press and hold: a conic-gradient ring charges around the pill, the core floods with an infrared gradient, the whole button starts to jitter past 78%, and only at 100% does the purge fire &mdash; let go early and the charge drains away. One registered number, --tgb19-p, drives the ring, the fill and the glow; the script writes it and a data-state, never a class.
## HTML
```html
<section class="tgb-19 w-full min-h-svh grid place-items-center bg-tgb19-bg bg-[radial-gradient(65%_55%_at_85%_0%,var(--color-tgb19-glow),transparent_70%)] px-4 py-14 font-tgb19-sans text-tgb19-ink antialiased sm:px-6" aria-label="Tailwind CSS hold to confirm button demo">
  <div class="w-full max-w-[27rem] rounded-[22px] bg-tgb19-card p-6 shadow-tgb19-card ring-1 ring-tgb19-line sm:p-7">
    <div class="flex items-center justify-between gap-3">
      <p class="inline-flex items-center gap-2 text-[11px] font-bold tracking-[0.16em] text-tgb19-danger uppercase"><span aria-hidden="true" class="size-[7px] rounded-full bg-tgb19-dot shadow-[0_0_0_3px] shadow-tgb19-dot/25"></span>Danger zone</p>
      <p class="rounded-full bg-tgb19-tile px-2.5 py-1 font-tgb19-mono text-[11px] text-tgb19-mut ring-1 ring-tgb19-line ring-inset">prod · us-east</p>
    </div>
    <h2 class="mt-4 text-[21px] leading-tight font-bold tracking-[-0.02em] text-balance">Purge the edge cache</h2>
    <p class="mt-2 text-[14px] leading-relaxed text-tgb19-mut text-pretty">Clears every cached asset on all edge nodes. Origin traffic will spike for about four minutes, and it can't be undone.</p>

    <dl class="mt-5 grid grid-cols-3 gap-2">
      <div class="rounded-xl bg-tgb19-tile px-3 py-2.5 ring-1 ring-tgb19-line ring-inset"><dt class="text-[11px] text-tgb19-mut">Edge nodes</dt><dd class="mt-0.5 font-tgb19-mono text-[15px] font-semibold tabular-nums">142</dd></div>
      <div class="rounded-xl bg-tgb19-tile px-3 py-2.5 ring-1 ring-tgb19-line ring-inset"><dt class="text-[11px] text-tgb19-mut">Cached</dt><dd class="mt-0.5 font-tgb19-mono text-[15px] font-semibold tabular-nums">3.8 TB</dd></div>
      <div class="rounded-xl bg-tgb19-tile px-3 py-2.5 ring-1 ring-tgb19-line ring-inset"><dt class="text-[11px] text-tgb19-mut">Last purge</dt><dd class="mt-0.5 font-tgb19-mono text-[15px] font-semibold tabular-nums">6 d ago</dd></div>
    </dl>

    <button id="tgb-19-btn" type="button" data-state="idle" aria-describedby="tgb-19-status" style="--tgb19-p:0" class="group relative isolate mt-7 flex min-h-14 w-full cursor-pointer touch-none items-center justify-center rounded-full bg-tgb19-btn px-6 text-[15px] font-semibold tracking-[0.01em] text-white select-none tgb19-glow [-webkit-tap-highlight-color:transparent] focus-visible:outline-2 focus-visible:outline-offset-[7px] focus-visible:outline-tgb19-focus aria-disabled:cursor-default data-[state=arming]:animate-tgb19-jitter motion-reduce:data-[state=arming]:animate-none">
      <span aria-hidden="true" class="tgb19-ring pointer-events-none absolute -inset-1.5 -z-10 rounded-full p-[3px]"></span>
      <span aria-hidden="true" class="pointer-events-none absolute inset-0 -z-10 rounded-full bg-linear-120 from-tgb19-f1 via-tgb19-f2 to-tgb19-f3 opacity-[calc(var(--tgb19-p)/130)] group-data-[state=done]:opacity-100"></span>
      <span class="grid">
        <span class="col-start-1 row-start-1 inline-flex items-center justify-center gap-2 transition-[opacity,translate] duration-300 group-data-[state=done]:-translate-y-1.5 group-data-[state=done]:opacity-0 motion-reduce:transition-none">
          <svg viewBox="0 0 20 20" width="17" height="17" aria-hidden="true" focusable="false"><path d="M4 6h12M8 6V4.5h4V6m-6.5 0 .7 9.6a1.5 1.5 0 0 0 1.5 1.4h4.6a1.5 1.5 0 0 0 1.5-1.4L14.5 6M8.5 9v5m3-5v5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>
          Hold to purge cache
        </span>
        <span aria-hidden="true" class="col-start-1 row-start-1 inline-flex translate-y-1.5 items-center justify-center gap-2 font-bold opacity-0 transition-[opacity,translate] duration-300 group-data-[state=done]:translate-y-0 group-data-[state=done]:opacity-100 motion-reduce:transition-none">
          <svg viewBox="0 0 20 20" width="17" height="17" aria-hidden="true" focusable="false"><path d="m4.5 10.5 3.5 3.5 7.5-8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>
          Cache purged
        </span>
      </span>
    </button>

    <div class="mt-4 flex flex-wrap items-center justify-between gap-x-3 gap-y-1 text-[12.5px] text-tgb19-mut">
      <p id="tgb-19-status" aria-live="polite" class="min-h-[1.25em] tabular-nums">Hold for 1.2 s to confirm</p>
      <p class="inline-flex items-center gap-1.5">or hold <kbd class="rounded-md bg-tgb19-tile px-1.5 py-0.5 font-tgb19-mono text-[11px] text-tgb19-ink ring-1 ring-tgb19-line ring-inset">Space</kbd></p>
    </div>
  </div>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tgb19-bg: #f5f3f7;
  --color-tgb19-bg: oklch(0.967 0.006 308.4);
  --color-tgb19-glow: #ffd9e2b3;
  --color-tgb19-glow: oklch(0.92 0.044 2 / 0.7);
  --color-tgb19-card: #ffffff;
  --color-tgb19-card: oklch(1 0 0);
  --color-tgb19-ink: #17131f;
  --color-tgb19-ink: oklch(0.198 0.024 299.5);
  --color-tgb19-mut: #5c5668;
  --color-tgb19-mut: oklch(0.465 0.03 300.5);
  --color-tgb19-line: #e7e2ec;
  --color-tgb19-line: oklch(0.92 0.014 308.3);
  --color-tgb19-tile: #f8f6fa;
  --color-tgb19-tile: oklch(0.976 0.006 308.4);
  --color-tgb19-danger: #be123c;
  --color-tgb19-danger: oklch(0.514 0.198 16.9);
  --color-tgb19-dot: #f43f5e;
  --color-tgb19-dot: oklch(0.645 0.215 16.4);
  --color-tgb19-btn: #1c1726;
  --color-tgb19-btn: oklch(0.218 0.03 299.2);
  --color-tgb19-track: #1c172624;
  --color-tgb19-track: oklch(0.218 0.03 299.2 / 0.14);
  --color-tgb19-c1: #f59e0b;
  --color-tgb19-c1: oklch(0.769 0.165 70.1);
  --color-tgb19-c2: #f43f5e;
  --color-tgb19-c2: oklch(0.645 0.215 16.4);
  --color-tgb19-c3: #d946ef;
  --color-tgb19-c3: oklch(0.667 0.259 322.1);
  --color-tgb19-f1: #c2410c;
  --color-tgb19-f1: oklch(0.553 0.174 38.4);
  --color-tgb19-f2: #e11d48;
  --color-tgb19-f2: oklch(0.586 0.222 17.6);
  --color-tgb19-f3: #a21caf;
  --color-tgb19-f3: oklch(0.518 0.226 323.9);
  --color-tgb19-focus: #e11d48;
  --color-tgb19-focus: oklch(0.586 0.222 17.6);
  --font-tgb19-sans: 'Manrope', ui-sans-serif, system-ui, sans-serif;
  --font-tgb19-mono: 'JetBrains Mono', ui-monospace, SFMono-Regular, monospace;
  --shadow-tgb19-card: 0 1px 2px oklch(0.25 0.03 330 / 0.06), 0 32px 64px -32px oklch(0.3 0.08 10 / 0.35);
  --animate-tgb19-jitter: tgb19-jitter 0.12s linear infinite;

  @keyframes tgb19-jitter {
    0%,
        100% {
      translate: 0 0;
    }

    25% {
      translate: -1.5px 0;
    }

    75% {
      translate: 1.5px 0;
    }
  }
}
/* The charge: a registered number so it can be inherited cleanly by every layer. */

@property --tgb19-p {
  syntax: '<number>';
  inherits: true;
  initial-value: 0;
}
/* Charging ring: a conic gradient hollowed into a 3px ring with the two-layer mask trick. */

@utility tgb19-ring {
  background: conic-gradient(from -90deg,
      var(--color-tgb19-c1) 0%,
      var(--color-tgb19-c2) calc(var(--tgb19-p) * 0.5%),
      var(--color-tgb19-c3) calc(var(--tgb19-p) * 1%),
      var(--color-tgb19-track) calc(var(--tgb19-p) * 1%));
  -webkit-mask: linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0);
  -webkit-mask-composite: xor;
  mask: linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0);
  mask-composite: exclude;
}
/* Glow that blooms with the charge (box-shadow can't take a calc()'d colour as a utility cleanly). */

@utility tgb19-glow {
  box-shadow: 0 0 calc(var(--tgb19-p) * 0.42px) color-mix(in oklch, var(--color-tgb19-f2) calc(var(--tgb19-p) * 0.7%), transparent), 0 12px 28px -14px oklch(0.2 0.05 330 / 0.55), inset 0 1px 0 oklch(1 0 0 / 0.12);
}
/* Root rule: the full-bleed contract. */

.tgb-19 {
  width: 100%;
  min-height: 100svh;
}

@media (prefers-color-scheme: dark) {
  .tgb-19:not([data-theme="light"]) {
    --color-tgb19-bg: #0b0d18;
    --color-tgb19-bg: oklch(0.163 0.023 275.6);
    --color-tgb19-glow: #3a1430a6;
    --color-tgb19-glow: oklch(0.262 0.072 338.9 / 0.65);
    --color-tgb19-card: #131626;
    --color-tgb19-card: oklch(0.206 0.032 275.1);
    --color-tgb19-ink: #eceef8;
    --color-tgb19-ink: oklch(0.95 0.014 277.1);
    --color-tgb19-mut: #a3a8bf;
    --color-tgb19-mut: oklch(0.735 0.034 275.8);
    --color-tgb19-line: #262b42;
    --color-tgb19-line: oklch(0.295 0.043 274.1);
    --color-tgb19-tile: #181c30;
    --color-tgb19-tile: oklch(0.233 0.039 274.4);
    --color-tgb19-danger: #fb7185;
    --color-tgb19-danger: oklch(0.719 0.169 13.4);
    --color-tgb19-dot: #fb7185;
    --color-tgb19-dot: oklch(0.719 0.169 13.4);
    --color-tgb19-btn: #232945;
    --color-tgb19-btn: oklch(0.29 0.052 273.6);
    --color-tgb19-track: #94a3b833;
    --color-tgb19-track: oklch(0.711 0.035 256.8 / 0.2);
    --color-tgb19-focus: #fb7185;
    --color-tgb19-focus: oklch(0.719 0.169 13.4);
  }
}

.tgb-19[data-theme="dark"] {
  --color-tgb19-bg: #0b0d18;
  --color-tgb19-bg: oklch(0.163 0.023 275.6);
  --color-tgb19-glow: #3a1430a6;
  --color-tgb19-glow: oklch(0.262 0.072 338.9 / 0.65);
  --color-tgb19-card: #131626;
  --color-tgb19-card: oklch(0.206 0.032 275.1);
  --color-tgb19-ink: #eceef8;
  --color-tgb19-ink: oklch(0.95 0.014 277.1);
  --color-tgb19-mut: #a3a8bf;
  --color-tgb19-mut: oklch(0.735 0.034 275.8);
  --color-tgb19-line: #262b42;
  --color-tgb19-line: oklch(0.295 0.043 274.1);
  --color-tgb19-tile: #181c30;
  --color-tgb19-tile: oklch(0.233 0.039 274.4);
  --color-tgb19-danger: #fb7185;
  --color-tgb19-danger: oklch(0.719 0.169 13.4);
  --color-tgb19-dot: #fb7185;
  --color-tgb19-dot: oklch(0.719 0.169 13.4);
  --color-tgb19-btn: #232945;
  --color-tgb19-btn: oklch(0.29 0.052 273.6);
  --color-tgb19-track: #94a3b833;
  --color-tgb19-track: oklch(0.711 0.035 256.8 / 0.2);
  --color-tgb19-focus: #fb7185;
  --color-tgb19-focus: oklch(0.719 0.169 13.4);
}
```

## JavaScript
```js
(() => {
  const btn = document.getElementById('tgb-19-btn');
  if (!btn || btn.dataset.wired) return;
  btn.dataset.wired = '1';
  const status = document.getElementById('tgb-19-status');
  const HOLD = 1200;   // ms to fully charge
  const DRAIN = 2.4;   // drain speed multiplier after release
  const IDLE = 'Hold for 1.2 s to confirm';
  let p = 0, raf = 0, last = 0, holding = false, done = false;
  const say = (t) => { if (status && status.textContent !== t) status.textContent = t; };
  const state = (s) => { if (btn.dataset.state !== s) btn.dataset.state = s; };
  const set = (v) => { p = Math.max(0, Math.min(100, v)); btn.style.setProperty('--tgb19-p', p.toFixed(2)); };
  const stop = () => { cancelAnimationFrame(raf); raf = 0; last = 0; };
  const finish = () => {
    done = true; holding = false; stop(); set(100);
    state('done');
    btn.setAttribute('aria-disabled', 'true');
    say('Cache purged across 142 edge nodes.');
    setTimeout(() => {
      done = false; set(0); state('idle');
      btn.removeAttribute('aria-disabled');
      say(IDLE);
    }, 2600);
  };
  const frame = (t) => {
    const dt = last ? t - last : 0;
    last = t;
    if (holding) {
      set(p + dt / HOLD * 100);
      state(p > 78 ? 'arming' : 'charging');
      if (p >= 100) { finish(); return; }
    } else {
      set(p - dt / HOLD * 100 * DRAIN);
      if (p <= 0) { stop(); state('idle'); return; }
    }
    raf = requestAnimationFrame(frame);
  };
  const loop = () => { if (!raf) { last = 0; raf = requestAnimationFrame(frame); } };
  const start = () => {
    if (done || holding) return;
    holding = true;
    state('charging');
    say('Charging… keep holding');
    loop();
  };
  const release = () => {
    if (done || !holding) return;
    holding = false;
    state('draining');
    say(p > 0 ? 'Released early — nothing was purged' : IDLE);
    loop();
  };
  btn.addEventListener('pointerdown', (e) => {
    if (e.button !== 0) return;
    try { btn.setPointerCapture(e.pointerId); } catch (_) {}
    start();
  });
  btn.addEventListener('pointerup', release);
  btn.addEventListener('pointercancel', release);
  btn.addEventListener('lostpointercapture', release);
  btn.addEventListener('contextmenu', (e) => e.preventDefault());
  btn.addEventListener('keydown', (e) => {
    if (e.key !== ' ' && e.key !== 'Enter') return;
    e.preventDefault();
    if (!e.repeat) start();
  });
  btn.addEventListener('keyup', (e) => { if (e.key === ' ' || e.key === 'Enter') release(); });
  btn.addEventListener('blur', release);
})();
```
