---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-profile-cards/cyberpunk-profile-card-in-tailwind-css-with-neon-glitch-text/"
title: "Cyberpunk Profile Card in Tailwind CSS with Neon Glitch Text"
section: "components"
category: "tailwind-css-profile-cards"
category_name: "Tailwind CSS Profile Cards"
description: "A neon netrunner ID card with hard offset shadows, a clip-path notched avatar, a CRT scan beam and a glitch-split name that fractures into magenta and cyan…"
has_js: "false"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Cyberpunk Profile Card in Tailwind CSS with Neon Glitch Text
Source: https://codefronts.com/components/tailwind-css-profile-cards/cyberpunk-profile-card-in-tailwind-css-with-neon-glitch-text/

A neon netrunner ID card with hard offset shadows, a clip-path notched avatar, a CRT scan beam and a glitch-split name that fractures into magenta and cyan slices in short bursts &mdash; all utilities, zero JavaScript. The glitch copies are real aria-hidden spans instead of attr(data-text) pseudo-content, so screen readers hear &ldquo;VECTOR_09&rdquo; once, not three times.
## HTML
```html
<section class="tpc-11 w-full min-h-svh grid place-items-center bg-tpc11-bg bg-[linear-gradient(var(--color-tpc11-grid)_1px,transparent_1px),linear-gradient(90deg,var(--color-tpc11-grid)_1px,transparent_1px)] bg-size-[36px_36px] px-5 py-14 font-tpc11-mono text-tpc11-ink antialiased selection:bg-tpc11-mag selection:text-white" aria-label="Cyberpunk profile card with neon glitch text demo">
  <article class="relative w-full max-w-[22.5rem] overflow-hidden border-2 border-tpc11-mag bg-tpc11-card shadow-tpc11-card" aria-labelledby="tpc-11-name">
    <span aria-hidden="true" class="pointer-events-none absolute inset-0 z-0 bg-[repeating-linear-gradient(0deg,var(--color-tpc11-grid)_0_1px,transparent_1px_4px)] opacity-70"></span>
    <span aria-hidden="true" class="pointer-events-none absolute inset-x-0 top-0 z-20 h-[3px] bg-linear-to-r from-transparent via-tpc11-cyan to-transparent opacity-70 animate-tpc11-scan motion-reduce:hidden"></span>
    <header class="relative z-10 flex items-center justify-between border-b-2 border-dashed border-tpc11-mag/60 px-5 py-2.5 text-[11px] tracking-[0.14em]">
      <span class="text-tpc11-mut">ID://VX-0942-A</span>
      <span class="inline-flex items-center gap-1.5 font-bold text-tpc11-ok"><span aria-hidden="true" class="size-2 bg-tpc11-ok animate-tpc11-blink motion-reduce:animate-none"></span>ONLINE</span>
    </header>
    <div class="relative z-10 px-6 pt-7 pb-6 text-center sm:px-7">
      <div class="relative mx-auto mb-5 size-24">
        <span aria-hidden="true" class="absolute inset-0 translate-1.5 bg-tpc11-mag [clip-path:polygon(0_14%,14%_0,100%_0,100%_86%,86%_100%,0_100%)]"></span>
        <div class="relative grid size-full place-items-center bg-linear-135 from-tpc11-cyan via-tpc11-vio to-tpc11-mag font-tpc11-display text-[30px] font-bold text-tpc11-on [clip-path:polygon(0_14%,14%_0,100%_0,100%_86%,86%_100%,0_100%)]" role="img" aria-label="Avatar for VECTOR_09">V9</div>
      </div>
      <h3 id="tpc-11-name" class="relative mx-auto w-fit font-tpc11-display text-[30px] leading-none font-bold tracking-[0.06em] text-tpc11-cyan-ink">VECTOR_09<span aria-hidden="true" class="absolute inset-0 text-tpc11-mag [clip-path:inset(0_0_55%_0)] animate-tpc11-g1 motion-reduce:animate-none">VECTOR_09</span><span aria-hidden="true" class="absolute inset-0 text-tpc11-cyan-ink [clip-path:inset(55%_0_0_0)] animate-tpc11-g2 motion-reduce:animate-none">VECTOR_09</span></h3>
      <p class="mt-3 text-[12px] font-medium tracking-[0.16em] text-tpc11-mag-ink">// NETRUNNER &middot; CLASS-A</p>
      <dl class="mt-6 grid grid-cols-3 border-y-2 border-dashed border-tpc11-mag/60 py-3.5">
        <div class="grid gap-1"><dt class="order-2 text-[10.5px] tracking-[0.14em] text-tpc11-mut">REP</dt><dd class="font-tpc11-display text-[22px] leading-none font-bold text-tpc11-cyan-ink tabular-nums">1337</dd></div>
        <div class="grid gap-1 border-x border-dashed border-tpc11-mag/40"><dt class="order-2 text-[10.5px] tracking-[0.14em] text-tpc11-mut">RAIDS</dt><dd class="font-tpc11-display text-[22px] leading-none font-bold text-tpc11-cyan-ink tabular-nums">404</dd></div>
        <div class="grid gap-1"><dt class="order-2 text-[10.5px] tracking-[0.14em] text-tpc11-mut">CRED</dt><dd class="font-tpc11-display text-[22px] leading-none font-bold text-tpc11-cyan-ink"><span aria-hidden="true">&#8734;</span><span class="sr-only">Unlimited</span></dd></div>
      </dl>
      <div class="mt-5 text-left">
        <div class="flex items-baseline justify-between text-[11px] tracking-[0.12em]"><span class="text-tpc11-mut">NEURAL SYNC &middot; LVL 42</span><span class="font-bold text-tpc11-mag-ink tabular-nums">78%</span></div>
        <div aria-hidden="true" class="mt-1.5 h-3 border border-tpc11-mag/60 p-0.5"><div class="h-full w-[78%] bg-[repeating-linear-gradient(90deg,var(--color-tpc11-cyan)_0_6px,transparent_6px_9px)]"></div></div>
      </div>
      <ul class="mt-5 flex flex-wrap justify-center gap-2 text-[10.5px] font-medium tracking-[0.12em]" aria-label="Specialties">
        <li class="border border-tpc11-cyan-ink/50 px-2 py-1 text-tpc11-cyan-ink">ICE_BREAK</li>
        <li class="border border-tpc11-cyan-ink/50 px-2 py-1 text-tpc11-cyan-ink">DAEMONS</li>
        <li class="border border-tpc11-cyan-ink/50 px-2 py-1 text-tpc11-cyan-ink">OPTICS_MK4</li>
      </ul>
      <div class="mt-6 flex gap-3">
        <button type="button" class="min-h-12 flex-1 cursor-pointer bg-tpc11-cyan font-tpc11-mono text-[14px] font-bold tracking-[0.12em] text-tpc11-on shadow-[4px_4px_0_var(--color-tpc11-mag)] transition-[translate,box-shadow,background-color,color] duration-100 hover:bg-tpc11-mag hover:text-white hover:shadow-[4px_4px_0_var(--color-tpc11-cyan)] active:translate-1 active:shadow-none focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-tpc11-mag motion-reduce:transition-none motion-reduce:active:translate-0">&gt; JACK IN<span aria-hidden="true" class="animate-tpc11-blink motion-reduce:animate-none">_</span></button>
        <button type="button" aria-label="Send encrypted message" class="grid size-12 shrink-0 cursor-pointer place-items-center border-2 border-tpc11-mag text-tpc11-mag-ink shadow-[4px_4px_0_var(--color-tpc11-cyan)] transition-[translate,box-shadow,background-color,color] duration-100 hover:bg-tpc11-mag hover:text-white active:translate-1 active:shadow-none focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-tpc11-mag motion-reduce:transition-none motion-reduce:active:translate-0"><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" focusable="false"><path d="M3 5h14v10H3zM3 5l7 6 7-6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="miter"/></svg></button>
      </div>
    </div>
    <footer class="relative z-10 flex justify-between gap-3 border-t-2 border-dashed border-tpc11-mag/60 px-5 py-2.5 text-[10.5px] tracking-[0.12em] text-tpc11-mut">
      <span>LOC: NEO-KOWLOON</span><time datetime="03:14:07" class="tabular-nums">03:14:07</time>
    </footer>
  </article>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tpc11-bg: #f1ecfa;
  --color-tpc11-bg: oklch(0.951 0.019 302);
  --color-tpc11-grid: #8a5cd02e;
  --color-tpc11-grid: oklch(0.579 0.173 299 / 0.18);
  --color-tpc11-card: #fffbff;
  --color-tpc11-card: oklch(0.992 0.007 326);
  --color-tpc11-ink: #1d0b2e;
  --color-tpc11-ink: oklch(0.199 0.068 305);
  --color-tpc11-mut: #574a6b;
  --color-tpc11-mut: oklch(0.436 0.056 302);
  --color-tpc11-cyan: #00c9d8;
  --color-tpc11-cyan: oklch(0.762 0.13 204);
  --color-tpc11-cyan-ink: #00707b;
  --color-tpc11-cyan-ink: oklch(0.498 0.085 207);
  --color-tpc11-mag: #e0109b;
  --color-tpc11-mag: oklch(0.604 0.248 348);
  --color-tpc11-vio: #7c4dff;
  --color-tpc11-vio: oklch(0.579 0.247 288);
  --color-tpc11-mag-ink: #b0007a;
  --color-tpc11-mag-ink: oklch(0.502 0.212 347);
  --color-tpc11-on: #12001f;
  --color-tpc11-on: oklch(0.141 0.072 309);
  --color-tpc11-glow: #e0109b59;
  --color-tpc11-glow: oklch(0.604 0.248 348 / 0.35);
  --color-tpc11-ok: #00875a;
  --color-tpc11-ok: oklch(0.551 0.122 161);
  --font-tpc11-display: 'Chakra Petch', 'Arial Narrow', sans-serif;
  --font-tpc11-mono: 'JetBrains Mono', ui-monospace, 'Courier New', monospace;
  --shadow-tpc11-card: 8px 8px 0 var(--color-tpc11-cyan), 0 0 44px -8px var(--color-tpc11-glow);
  --animate-tpc11-scan: tpc11-scan 3.2s linear infinite;
  --animate-tpc11-g1: tpc11-g1 2.6s steps(2) infinite;
  --animate-tpc11-g2: tpc11-g2 3.1s steps(2) infinite;
  --animate-tpc11-blink: tpc11-blink 1.1s steps(1) infinite;

  @keyframes tpc11-scan {
    from {
      top: 0;
    }

    to {
      top: 100%;
    }
  }

  @keyframes tpc11-g1 {
    0%,
        90%,
        100% {
      translate: 0 0;
    }

    92% {
      translate: -3px -1px;
    }

    96% {
      translate: 3px 1px;
    }
  }

  @keyframes tpc11-g2 {
    0%,
        88%,
        100% {
      translate: 0 0;
    }

    91% {
      translate: 3px 1px;
    }

    95% {
      translate: -3px -1px;
    }
  }

  @keyframes tpc11-blink {
    50% {
      opacity: 0;
    }
  }
}
/* Root rule: the full-bleed contract, stated in CSS as well as in the markup's utilities. */

.tpc-11 {
  width: 100%;
  min-height: 100svh;
}

@media (prefers-color-scheme: dark) {
  .tpc-11:not([data-theme="light"]) {
    --color-tpc11-bg: #0a0012;
    --color-tpc11-bg: oklch(0.11 0.055 312);
    --color-tpc11-grid: #ff2bd61f;
    --color-tpc11-grid: oklch(0.691 0.282 338 / 0.12);
    --color-tpc11-card: #13001f;
    --color-tpc11-card: oklch(0.143 0.072 311);
    --color-tpc11-ink: #f4ebff;
    --color-tpc11-ink: oklch(0.953 0.028 306);
    --color-tpc11-mut: #bba6d6;
    --color-tpc11-mut: oklch(0.759 0.071 305);
    --color-tpc11-cyan: #00f0ff;
    --color-tpc11-cyan: oklch(0.87 0.148 203);
    --color-tpc11-cyan-ink: #5ff6ff;
    --color-tpc11-cyan-ink: oklch(0.897 0.127 201);
    --color-tpc11-mag: #ff2bd6;
    --color-tpc11-mag: oklch(0.691 0.282 338);
    --color-tpc11-vio: #9d6bff;
    --color-tpc11-vio: oklch(0.651 0.211 296);
    --color-tpc11-mag-ink: #ff7ae6;
    --color-tpc11-mag-ink: oklch(0.768 0.203 335);
    --color-tpc11-on: #0a0012;
    --color-tpc11-on: oklch(0.11 0.055 312);
    --color-tpc11-glow: #ff2bd673;
    --color-tpc11-glow: oklch(0.691 0.282 338 / 0.45);
    --color-tpc11-ok: #3dffa8;
    --color-tpc11-ok: oklch(0.887 0.193 158);
  }
}

.tpc-11[data-theme="dark"] {
  --color-tpc11-bg: #0a0012;
  --color-tpc11-bg: oklch(0.11 0.055 312);
  --color-tpc11-grid: #ff2bd61f;
  --color-tpc11-grid: oklch(0.691 0.282 338 / 0.12);
  --color-tpc11-card: #13001f;
  --color-tpc11-card: oklch(0.143 0.072 311);
  --color-tpc11-ink: #f4ebff;
  --color-tpc11-ink: oklch(0.953 0.028 306);
  --color-tpc11-mut: #bba6d6;
  --color-tpc11-mut: oklch(0.759 0.071 305);
  --color-tpc11-cyan: #00f0ff;
  --color-tpc11-cyan: oklch(0.87 0.148 203);
  --color-tpc11-cyan-ink: #5ff6ff;
  --color-tpc11-cyan-ink: oklch(0.897 0.127 201);
  --color-tpc11-mag: #ff2bd6;
  --color-tpc11-mag: oklch(0.691 0.282 338);
  --color-tpc11-vio: #9d6bff;
  --color-tpc11-vio: oklch(0.651 0.211 296);
  --color-tpc11-mag-ink: #ff7ae6;
  --color-tpc11-mag-ink: oklch(0.768 0.203 335);
  --color-tpc11-on: #0a0012;
  --color-tpc11-on: oklch(0.11 0.055 312);
  --color-tpc11-glow: #ff2bd673;
  --color-tpc11-glow: oklch(0.691 0.282 338 / 0.45);
  --color-tpc11-ok: #3dffa8;
  --color-tpc11-ok: oklch(0.887 0.193 158);
}
```
