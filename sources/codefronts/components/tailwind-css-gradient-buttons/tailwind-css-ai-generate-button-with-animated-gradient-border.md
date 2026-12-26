---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-ai-generate-button-with-animated-gradient-border/"
title: "Tailwind CSS AI Generate Button with Animated Gradient Border"
section: "components"
category: "tailwind-css-gradient-buttons"
category_name: "Tailwind CSS Gradient Buttons"
description: "An AI image studio's Generate button where every colour &mdash; the hairline gradient border, the glow, the scanline, the status text and even the four…"
has_js: "true"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS AI Generate Button with Animated Gradient Border
Source: https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-ai-generate-button-with-animated-gradient-border/

An AI image studio's Generate button where every colour &mdash; the hairline gradient border, the glow, the scanline, the status text and even the four result tiles &mdash; derives from one @property-registered OKLCH hue that drifts round the whole wheel. Press it (or &#8984;/Ctrl + Enter in the prompt) and the script sets aria-busy and data-state; utilities such as group-aria-busy:right-[8%] and group-data-[state=busy]/c:opacity-100 draw the faster scan, the progress rail and the shimmering tiles.
## HTML
```html
<section class="tgb-13 w-full min-h-svh grid place-items-center bg-tgb13-bg bg-[radial-gradient(70%_55%_at_50%_105%,var(--color-tgb13-glow),transparent_70%)] px-4 py-14 font-tgb13-sans text-tgb13-ink antialiased animate-tgb13-drift motion-reduce:animate-none" aria-label="Tailwind CSS AI generate button with animated gradient border demo">
  <div id="tgb-13-console" data-state="idle" class="group/c w-full max-w-[31rem] rounded-[22px] bg-tgb13-card p-2 shadow-tgb13-card ring-1 ring-tgb13-line">
    <div class="flex items-center gap-1.5 px-3 pt-2 pb-3">
      <span aria-hidden="true" class="size-2.5 rounded-full bg-tgb13-line"></span>
      <span aria-hidden="true" class="size-2.5 rounded-full bg-tgb13-line"></span>
      <span aria-hidden="true" class="size-2.5 rounded-full bg-tgb13-acc/60"></span>
      <p class="ms-2 font-tgb13-mono text-[11px] font-medium tracking-[0.16em] text-tgb13-mut uppercase">Studio · lumen-2</p>
      <p class="ms-auto inline-flex items-center gap-1.5 rounded-full bg-tgb13-acc/10 px-2.5 py-1 font-tgb13-mono text-[11px] font-medium text-tgb13-acc-ink tabular-nums ring-1 ring-tgb13-acc/20 ring-inset"><svg viewBox="0 0 16 16" width="11" height="11" aria-hidden="true" focusable="false"><path d="M8 1.5 9.6 6.4 14.5 8 9.6 9.6 8 14.5 6.4 9.6 1.5 8l4.9-1.6Z" fill="currentColor"/></svg>118 credits</p>
    </div>
    <div class="rounded-[16px] bg-tgb13-field p-4 ring-1 ring-tgb13-line transition-shadow duration-300 focus-within:ring-2 focus-within:ring-tgb13-acc sm:p-5">
      <label for="tgb-13-prompt" class="flex items-center justify-between text-[11.5px] font-semibold tracking-[0.14em] text-tgb13-mut uppercase">Prompt <span class="font-tgb13-mono text-[11px] font-normal tracking-normal normal-case max-sm:hidden"><kbd class="font-tgb13-mono">⌘</kbd>/<kbd class="font-tgb13-mono">Ctrl</kbd> + <kbd class="font-tgb13-mono">↵</kbd> to run</span></label>
      <textarea id="tgb-13-prompt" rows="3" spellcheck="false" class="mt-2.5 block w-full resize-none field-sizing-content bg-transparent font-tgb13-mono text-[14px] leading-[1.7] text-tgb13-ink outline-none placeholder:text-tgb13-mut">Photoreal glass sculpture of a hummingbird mid-flight, studio rim lighting, 8k</textarea>
      <ul class="mt-3 flex flex-wrap gap-1.5 font-tgb13-mono text-[11.5px] text-tgb13-mut" aria-label="Generation settings">
        <li class="rounded-md bg-tgb13-card px-2 py-1 ring-1 ring-tgb13-line">16:9</li>
        <li class="rounded-md bg-tgb13-card px-2 py-1 tabular-nums ring-1 ring-tgb13-line">24 steps</li>
        <li class="rounded-md bg-tgb13-card px-2 py-1 ring-1 ring-tgb13-line">guidance 7.5</li>
        <li class="rounded-md bg-tgb13-card px-2 py-1 ring-1 ring-tgb13-line">4 variations</li>
      </ul>
    </div>
    <div class="grid grid-cols-4 gap-2 px-1 pt-3" aria-hidden="true">
      <div class="relative aspect-square overflow-hidden rounded-[11px] border border-dashed border-tgb13-line bg-tgb13-field">
        <svg viewBox="0 0 24 24" width="20" height="20" focusable="false" class="absolute inset-0 m-auto text-tgb13-mut/40"><rect x="3.5" y="4.5" width="17" height="15" rx="2.5" fill="none" stroke="currentColor" stroke-width="1.5"/><circle cx="9" cy="10" r="1.6" fill="currentColor"/><path d="m4 17 5-4.5 4 3.5 3-2.5 4.5 3.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></svg>
        <span class="absolute inset-0 bg-linear-100 from-transparent from-30% via-tgb13-acc/25 via-50% to-transparent to-70% bg-[length:250%_100%] opacity-0 transition-opacity duration-300 group-data-[state=busy]/c:animate-tgb13-shimmer group-data-[state=busy]/c:opacity-100 motion-reduce:animate-none"></span>
        <span class="absolute inset-0 scale-90 bg-[radial-gradient(circle_at_30%_28%,var(--color-tgb13-acc2),transparent_55%),linear-gradient(135deg,var(--color-tgb13-acc),var(--color-tgb13-btn))] opacity-0 transition-[opacity,scale] duration-500 ease-[cubic-bezier(.16,1,.3,1)] group-data-[state=done]/c:scale-100 group-data-[state=done]/c:opacity-100 motion-reduce:transition-none"></span>
      </div>
      <div class="relative aspect-square overflow-hidden rounded-[11px] border border-dashed border-tgb13-line bg-tgb13-field">
        <svg viewBox="0 0 24 24" width="20" height="20" focusable="false" class="absolute inset-0 m-auto text-tgb13-mut/40"><rect x="3.5" y="4.5" width="17" height="15" rx="2.5" fill="none" stroke="currentColor" stroke-width="1.5"/><circle cx="9" cy="10" r="1.6" fill="currentColor"/><path d="m4 17 5-4.5 4 3.5 3-2.5 4.5 3.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></svg>
        <span class="absolute inset-0 bg-linear-100 from-transparent from-30% via-tgb13-acc/25 via-50% to-transparent to-70% bg-[length:250%_100%] opacity-0 transition-opacity duration-300 [animation-delay:.15s] group-data-[state=busy]/c:animate-tgb13-shimmer group-data-[state=busy]/c:opacity-100 motion-reduce:animate-none"></span>
        <span class="absolute inset-0 scale-90 bg-[radial-gradient(circle_at_72%_62%,var(--color-tgb13-acc),transparent_60%),linear-gradient(200deg,var(--color-tgb13-acc2),var(--color-tgb13-btn))] opacity-0 transition-[opacity,scale] delay-75 duration-500 ease-[cubic-bezier(.16,1,.3,1)] group-data-[state=done]/c:scale-100 group-data-[state=done]/c:opacity-100 motion-reduce:transition-none"></span>
      </div>
      <div class="relative aspect-square overflow-hidden rounded-[11px] border border-dashed border-tgb13-line bg-tgb13-field">
        <svg viewBox="0 0 24 24" width="20" height="20" focusable="false" class="absolute inset-0 m-auto text-tgb13-mut/40"><rect x="3.5" y="4.5" width="17" height="15" rx="2.5" fill="none" stroke="currentColor" stroke-width="1.5"/><circle cx="9" cy="10" r="1.6" fill="currentColor"/><path d="m4 17 5-4.5 4 3.5 3-2.5 4.5 3.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></svg>
        <span class="absolute inset-0 bg-linear-100 from-transparent from-30% via-tgb13-acc/25 via-50% to-transparent to-70% bg-[length:250%_100%] opacity-0 transition-opacity duration-300 [animation-delay:.3s] group-data-[state=busy]/c:animate-tgb13-shimmer group-data-[state=busy]/c:opacity-100 motion-reduce:animate-none"></span>
        <span class="absolute inset-0 scale-90 bg-[conic-gradient(from_120deg_at_50%_62%,var(--color-tgb13-acc),var(--color-tgb13-acc2),var(--color-tgb13-btn),var(--color-tgb13-acc))] opacity-0 transition-[opacity,scale] delay-150 duration-500 ease-[cubic-bezier(.16,1,.3,1)] group-data-[state=done]/c:scale-100 group-data-[state=done]/c:opacity-100 motion-reduce:transition-none"></span>
      </div>
      <div class="relative aspect-square overflow-hidden rounded-[11px] border border-dashed border-tgb13-line bg-tgb13-field">
        <svg viewBox="0 0 24 24" width="20" height="20" focusable="false" class="absolute inset-0 m-auto text-tgb13-mut/40"><rect x="3.5" y="4.5" width="17" height="15" rx="2.5" fill="none" stroke="currentColor" stroke-width="1.5"/><circle cx="9" cy="10" r="1.6" fill="currentColor"/><path d="m4 17 5-4.5 4 3.5 3-2.5 4.5 3.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></svg>
        <span class="absolute inset-0 bg-linear-100 from-transparent from-30% via-tgb13-acc/25 via-50% to-transparent to-70% bg-[length:250%_100%] opacity-0 transition-opacity duration-300 [animation-delay:.45s] group-data-[state=busy]/c:animate-tgb13-shimmer group-data-[state=busy]/c:opacity-100 motion-reduce:animate-none"></span>
        <span class="absolute inset-0 scale-90 bg-[radial-gradient(120%_80%_at_50%_100%,var(--color-tgb13-acc2),transparent_60%),linear-gradient(0deg,var(--color-tgb13-btn),var(--color-tgb13-acc))] opacity-0 transition-[opacity,scale] delay-200 duration-500 ease-[cubic-bezier(.16,1,.3,1)] group-data-[state=done]/c:scale-100 group-data-[state=done]/c:opacity-100 motion-reduce:transition-none"></span>
      </div>
    </div>
    <div class="px-1 pt-3 pb-1">
      <button id="tgb-13-generate" type="button" aria-keyshortcuts="Meta+Enter Control+Enter" class="group relative isolate flex min-h-[52px] w-full items-center justify-center gap-2.5 overflow-hidden rounded-[14px] border border-transparent px-6 text-[15.5px] font-semibold tracking-[0.01em] text-white [background:linear-gradient(var(--color-tgb13-btn),var(--color-tgb13-btn))_padding-box,linear-gradient(100deg,var(--color-tgb13-acc),var(--color-tgb13-acc2))_border-box] shadow-[0_16px_36px_-16px_var(--color-tgb13-acc),0_0_0_4px_color-mix(in_oklab,var(--color-tgb13-acc)_10%,transparent)] transition-[translate,scale,box-shadow] duration-300 ease-[cubic-bezier(.16,1,.3,1)] hover:-translate-y-0.5 hover:shadow-[0_22px_46px_-16px_var(--color-tgb13-acc),0_0_0_4px_color-mix(in_oklab,var(--color-tgb13-acc)_18%,transparent)] active:translate-y-0 active:scale-[.99] focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-tgb13-acc aria-busy:cursor-progress aria-busy:hover:translate-y-0 motion-reduce:transition-none motion-reduce:hover:translate-y-0">
        <span aria-hidden="true" class="pointer-events-none absolute inset-0 -z-10 bg-linear-100 from-transparent from-30% via-tgb13-acc/35 via-50% to-transparent to-70% bg-[length:250%_100%] animate-tgb13-scan group-aria-busy:[animation-duration:.9s] motion-reduce:animate-none"></span>
        <span aria-hidden="true" class="pointer-events-none absolute inset-x-8 top-0 h-px bg-linear-to-r from-transparent via-white/45 to-transparent"></span>
        <svg viewBox="0 0 20 20" width="17" height="17" aria-hidden="true" focusable="false" class="shrink-0 text-tgb13-acc2 group-aria-busy:animate-spin motion-reduce:animate-none"><path d="M10 1.8 11.9 8.1 18.2 10 11.9 11.9 10 18.2 8.1 11.9 1.8 10 8.1 8.1Z" fill="currentColor"/></svg>
        <span class="group-aria-busy:hidden">Generate</span>
        <span class="hidden group-aria-busy:inline">Generating…</span>
        <kbd aria-hidden="true" class="ms-1 rounded-md bg-white/10 px-1.5 py-0.5 font-tgb13-mono text-[11px] font-medium text-white/75 ring-1 ring-white/15 group-aria-busy:hidden max-sm:hidden">⌘ ↵</kbd>
        <span aria-hidden="true" class="pointer-events-none absolute bottom-0 left-[8%] right-[92%] h-0.5 rounded-full bg-linear-to-r from-tgb13-acc to-tgb13-acc2 opacity-0 transition-[right,opacity] [transition-duration:2.4s,.3s] ease-[cubic-bezier(.3,.6,.3,1)] group-aria-busy:right-[8%] group-aria-busy:opacity-100 motion-reduce:transition-none"></span>
      </button>
      <p id="tgb-13-status" role="status" aria-live="polite" class="mt-3 min-h-5 px-1 font-tgb13-mono text-[12px] text-tgb13-acc-ink tabular-nums">Ready · ~2.4s per batch</p>
    </div>
  </div>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tgb13-bg: #f4f3fa;
  --color-tgb13-bg: oklch(0.967 0.009 292.8);
  --color-tgb13-card: #ffffff;
  --color-tgb13-card: oklch(1.000 0.000 0.0);
  --color-tgb13-field: #f8f7fc;
  --color-tgb13-field: oklch(0.978 0.007 295.5);
  --color-tgb13-line: #e1dfee;
  --color-tgb13-line: oklch(0.910 0.020 292.1);
  --color-tgb13-ink: #16142c;
  --color-tgb13-ink: oklch(0.208 0.047 285.4);
  --color-tgb13-mut: #57546f;
  --color-tgb13-mut: oklch(0.459 0.044 289.7);
  --color-tgb13-btn: #17152e;
  --color-tgb13-btn: oklch(0.213 0.048 285.2);
  --color-tgb13-acc: #6e67f8;
  --color-tgb13-acc: oklch(0.6 0.21 var(--tgb13-hue));
  --color-tgb13-acc2: #e9548d;
  --color-tgb13-acc2: oklch(0.66 0.19 calc(var(--tgb13-hue) + 80));
  --color-tgb13-acc-ink: #5449d0;
  --color-tgb13-acc-ink: oklch(0.5 0.2 var(--tgb13-hue));
  --color-tgb13-glow: #c5cbffb2;
  --color-tgb13-glow: oklch(0.86 0.09 var(--tgb13-hue) / 0.7);
  --font-tgb13-sans: 'Space Grotesk', system-ui, sans-serif;
  --font-tgb13-mono: 'JetBrains Mono', ui-monospace, monospace;
  --shadow-tgb13-card: 0 1px 2px oklch(0.3 0.05 280 / 0.06), 0 32px 64px -32px oklch(0.3 0.12 280 / 0.38);
  --animate-tgb13-drift: tgb13-drift 14s linear infinite;
  --animate-tgb13-scan: tgb13-scan 3s linear infinite;
  --animate-tgb13-shimmer: tgb13-shimmer 1.3s ease-in-out infinite;

  @keyframes tgb13-drift {
    from {
      --tgb13-hue: 280;
    }

    to {
      --tgb13-hue: 640;
    }
  }

  @keyframes tgb13-scan {
    from {
      background-position: 200% 0;
    }

    to {
      background-position: -100% 0;
    }
  }

  @keyframes tgb13-shimmer {
    from {
      background-position: 150% 0;
    }

    to {
      background-position: -50% 0;
    }
  }
}
/* @property is an at-rule utilities can't emit: it types the hue as a <number> so the drift interpolates. */

@property --tgb13-hue {
  syntax: '<number>';
  inherits: true;
  initial-value: 280;
}
/* Root rule: the full-bleed contract, plus the hue-driven tokens re-declared on the element that
   animates, so every utility reading them follows the drift frame by frame. */

.tgb-13 {
  width: 100%;
  min-height: 100svh;
  --color-tgb13-acc: #6e67f8;
  --color-tgb13-acc: oklch(0.6 0.21 var(--tgb13-hue));
  --color-tgb13-acc2: #e9548d;
  --color-tgb13-acc2: oklch(0.66 0.19 calc(var(--tgb13-hue) + 80));
  --color-tgb13-acc-ink: #5449d0;
  --color-tgb13-acc-ink: oklch(0.5 0.2 var(--tgb13-hue));
  --color-tgb13-glow: #c5cbffb2;
  --color-tgb13-glow: oklch(0.86 0.09 var(--tgb13-hue) / 0.7);
}
/* Dark palette: the same tokens re-pointed, so every utility (and every /opacity modifier) follows. */

@media (prefers-color-scheme: dark) {
  .tgb-13:not([data-theme="light"]) {
    --color-tgb13-bg: #07080f;
    --color-tgb13-bg: oklch(0.137 0.016 276.8);
    --color-tgb13-card: #0e0f1c;
    --color-tgb13-card: oklch(0.175 0.027 279.8);
    --color-tgb13-field: #131426;
    --color-tgb13-field: oklch(0.200 0.036 280.2);
    --color-tgb13-line: #272941;
    --color-tgb13-line: oklch(0.291 0.044 279.6);
    --color-tgb13-ink: #eef0ff;
    --color-tgb13-ink: oklch(0.958 0.020 279.9);
    --color-tgb13-mut: #a7aac7;
    --color-tgb13-mut: oklch(0.745 0.042 280.7);
    --color-tgb13-btn: #0a0b16;
    --color-tgb13-btn: oklch(0.155 0.024 279.3);
    --color-tgb13-acc: #9193ff;
    --color-tgb13-acc: oklch(0.72 0.18 var(--tgb13-hue));
    --color-tgb13-acc2: #ff88b3;
    --color-tgb13-acc2: oklch(0.78 0.16 calc(var(--tgb13-hue) + 80));
    --color-tgb13-acc-ink: #b9c0ff;
    --color-tgb13-acc-ink: oklch(0.83 0.11 var(--tgb13-hue));
    --color-tgb13-glow: #2f297899;
    --color-tgb13-glow: oklch(0.34 0.13 var(--tgb13-hue) / 0.6);
  }
}

.tgb-13[data-theme="dark"] {
  --color-tgb13-bg: #07080f;
  --color-tgb13-bg: oklch(0.137 0.016 276.8);
  --color-tgb13-card: #0e0f1c;
  --color-tgb13-card: oklch(0.175 0.027 279.8);
  --color-tgb13-field: #131426;
  --color-tgb13-field: oklch(0.200 0.036 280.2);
  --color-tgb13-line: #272941;
  --color-tgb13-line: oklch(0.291 0.044 279.6);
  --color-tgb13-ink: #eef0ff;
  --color-tgb13-ink: oklch(0.958 0.020 279.9);
  --color-tgb13-mut: #a7aac7;
  --color-tgb13-mut: oklch(0.745 0.042 280.7);
  --color-tgb13-btn: #0a0b16;
  --color-tgb13-btn: oklch(0.155 0.024 279.3);
  --color-tgb13-acc: #9193ff;
  --color-tgb13-acc: oklch(0.72 0.18 var(--tgb13-hue));
  --color-tgb13-acc2: #ff88b3;
  --color-tgb13-acc2: oklch(0.78 0.16 calc(var(--tgb13-hue) + 80));
  --color-tgb13-acc-ink: #b9c0ff;
  --color-tgb13-acc-ink: oklch(0.83 0.11 var(--tgb13-hue));
  --color-tgb13-glow: #2f297899;
  --color-tgb13-glow: oklch(0.34 0.13 var(--tgb13-hue) / 0.6);
}
```

## JavaScript
```js
(function () {
  var root = document.getElementById('tgb-13-console');
  var btn = document.getElementById('tgb-13-generate');
  var status = document.getElementById('tgb-13-status');
  if (!root || !btn || !status || root.hasAttribute('data-wired')) return;
  root.setAttribute('data-wired', '');
  var timers = [];
  function run() {
    if (btn.getAttribute('aria-busy') === 'true') return;
    timers.forEach(clearTimeout);
    timers = [];
    root.setAttribute('data-state', 'busy');
    btn.setAttribute('aria-busy', 'true');
    btn.setAttribute('aria-disabled', 'true');
    status.textContent = 'Sampling latents · step 1/24';
    timers.push(setTimeout(function () {
      status.textContent = 'Refining detail · step 18/24';
    }, 1100));
    timers.push(setTimeout(function () {
      root.setAttribute('data-state', 'done');
      btn.removeAttribute('aria-busy');
      btn.removeAttribute('aria-disabled');
      status.textContent = '4 images in 2.4s · seed 90210';
    }, 2500));
  }
  btn.addEventListener('click', run);
  root.addEventListener('keydown', function (e) {
    if (e.key === 'Enter' && (e.metaKey || e.ctrlKey)) { e.preventDefault(); run(); }
  });
})();
```
