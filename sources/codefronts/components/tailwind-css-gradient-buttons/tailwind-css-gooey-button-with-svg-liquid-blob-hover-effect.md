---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-gooey-button-with-svg-liquid-blob-hover-effect/"
title: "Tailwind CSS Gooey Button with SVG Liquid Blob Hover Effect"
section: "components"
category: "tailwind-css-gradient-buttons"
category_name: "Tailwind CSS Gradient Buttons"
description: "A candy-gradient pill whose hidden droplets spring outward on hover and fuse with the body like liquid, thanks to a tiny inline SVG goo filter applied with…"
has_js: "false"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS Gooey Button with SVG Liquid Blob Hover Effect
Source: https://codefronts.com/components/tailwind-css-gradient-buttons/tailwind-css-gooey-button-with-svg-liquid-blob-hover-effect/

A candy-gradient pill whose hidden droplets spring outward on hover and fuse with the body like liquid, thanks to a tiny inline SVG goo filter applied with [filter:url(#tgb-21-goo)]. The core slowly kneads its border-radius like soft jelly, the label sits outside the filtered layer so it stays razor-sharp, and every motion switches off under motion-reduce:.
## HTML
```html
<section class="tgb-21 w-full min-h-svh grid place-items-center overflow-x-clip bg-tgb21-bg bg-[radial-gradient(55%_60%_at_88%_8%,var(--color-tgb21-glow1),transparent_65%),radial-gradient(50%_55%_at_8%_95%,var(--color-tgb21-glow2),transparent_65%)] px-4 py-16 text-center font-tgb21-sans text-tgb21-ink antialiased sm:px-6" aria-label="Tailwind CSS gooey liquid button demo">
  <svg aria-hidden="true" focusable="false" width="0" height="0" class="absolute size-0 overflow-hidden">
    <defs>
      <filter id="tgb-21-goo" x="-20%" y="-20%" width="140%" height="140%" color-interpolation-filters="sRGB">
        <feGaussianBlur in="SourceGraphic" stdDeviation="7" result="blur"/>
        <feColorMatrix in="blur" mode="matrix" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 20 -10" result="goo"/>
        <feComposite in="SourceGraphic" in2="goo" operator="atop"/>
      </filter>
    </defs>
  </svg>

  <div class="grid w-full max-w-[31rem] justify-items-center">
    <p class="inline-flex items-center gap-2.5 rounded-full bg-tgb21-chip py-1.5 ps-2 pe-3.5 text-[14px] font-extrabold tracking-[0.01em] ring-1 ring-tgb21-line backdrop-blur-sm">
      <span aria-hidden="true" class="size-5 rounded-[60%_40%_55%_45%/50%_60%_40%_50%] bg-linear-130 from-tgb21-p1 to-tgb21-p2"></span>Blobby
      <span class="rounded-full bg-tgb21-p2/12 px-2 py-0.5 text-[11px] font-semibold text-tgb21-ink">v3.0</span>
    </p>
    <h2 class="mt-6 text-[clamp(32px,6.4vw,46px)] leading-[1.04] font-extrabold tracking-[-0.035em] text-balance">The to-do app that <span class="bg-linear-115 from-tgb21-p1 via-tgb21-p2 to-tgb21-p3 bg-clip-text text-transparent">celebrates you</span></h2>
    <p class="mt-4 max-w-[36ch] text-[16px] leading-relaxed text-tgb21-mut text-pretty">Finish a task and Blobby throws a tiny party. Miss one and it gently forgets. No streaks, no guilt, no nagging badges.</p>

    <button type="button" class="group relative mt-11 inline-flex min-h-14 cursor-pointer items-center rounded-full px-[46px] py-[19px] text-[16px] font-bold tracking-[0.01em] text-white [-webkit-tap-highlight-color:transparent] focus-visible:outline-3 focus-visible:outline-offset-8 focus-visible:outline-tgb21-focus">
      <span aria-hidden="true" class="pointer-events-none absolute -inset-11 [filter:url(#tgb-21-goo)]">
        <span class="absolute inset-11 animate-tgb21-wobble rounded-full bg-linear-115 from-tgb21-p1 via-tgb21-p2 to-tgb21-p3 transition-[scale] duration-500 ease-tgb21-spring group-hover:scale-[1.045] group-active:scale-[.96] motion-reduce:animate-none motion-reduce:transition-none"></span>
        <span class="absolute top-[46px] left-[64px] size-[26px] scale-[.01] rounded-full bg-tgb21-p1 transition-[translate,scale] duration-[600ms] ease-tgb21-spring group-hover:-translate-x-[26px] group-hover:-translate-y-[30px] group-hover:scale-100 group-focus-visible:-translate-x-[26px] group-focus-visible:-translate-y-[30px] group-focus-visible:scale-100 motion-reduce:hidden"></span>
        <span class="absolute top-[50px] right-[76px] size-5 scale-[.01] rounded-full bg-tgb21-p2 transition-[translate,scale] delay-[50ms] duration-[600ms] ease-tgb21-spring group-hover:translate-x-6 group-hover:-translate-y-[26px] group-hover:scale-100 group-focus-visible:translate-x-6 group-focus-visible:-translate-y-[26px] group-focus-visible:scale-100 motion-reduce:hidden"></span>
        <span class="absolute bottom-[44px] left-[128px] size-[30px] scale-[.01] rounded-full bg-tgb21-p2 transition-[translate,scale] delay-100 duration-[600ms] ease-tgb21-spring group-hover:-translate-x-2.5 group-hover:translate-y-[30px] group-hover:scale-100 group-focus-visible:-translate-x-2.5 group-focus-visible:translate-y-[30px] group-focus-visible:scale-100 motion-reduce:hidden"></span>
        <span class="absolute right-[58px] bottom-[48px] size-[22px] scale-[.01] rounded-full bg-tgb21-p3 transition-[translate,scale] delay-150 duration-[600ms] ease-tgb21-spring group-hover:translate-x-[30px] group-hover:translate-y-[26px] group-hover:scale-100 group-focus-visible:translate-x-[30px] group-focus-visible:translate-y-[26px] group-focus-visible:scale-100 motion-reduce:hidden"></span>
      </span>
      <span class="relative inline-flex items-center gap-2 [text-shadow:0_1px_3px_rgb(59_15_31/0.3)]">
        <svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" focusable="false"><path d="M13.2 10.6c0-1.9 1.6-2.8 1.6-2.8-.9-1.3-2.3-1.5-2.8-1.5-1.2-.1-2.3.7-2.9.7-.6 0-1.5-.7-2.5-.7-1.3 0-2.5.8-3.1 1.9-1.4 2.3-.4 5.8 1 7.7.6.9 1.4 2 2.4 1.9.9 0 1.3-.6 2.5-.6 1.1 0 1.5.6 2.5.6s1.7-.9 2.3-1.8c.7-1 1-2 1-2.1 0 0-2-.7-2-3.3ZM11.3 4.8c.5-.6.9-1.5.8-2.3-.8 0-1.7.5-2.2 1.1-.5.5-.9 1.4-.8 2.2.8.1 1.7-.4 2.2-1Z" fill="currentColor"/></svg>
        Get the app
      </span>
    </button>

    <div class="mt-12 flex flex-wrap items-center justify-center gap-x-4 gap-y-2 text-[13px] text-tgb21-mut">
      <p class="inline-flex items-center gap-1.5"><span class="inline-flex text-tgb21-star" aria-hidden="true"><svg viewBox="0 0 20 20" width="14" height="14"><path d="m10 2 2.4 5 5.4.6-4 3.7 1.1 5.4L10 14l-4.9 2.7 1.1-5.4-4-3.7 5.4-.6L10 2Z" fill="currentColor"/></svg><svg viewBox="0 0 20 20" width="14" height="14"><path d="m10 2 2.4 5 5.4.6-4 3.7 1.1 5.4L10 14l-4.9 2.7 1.1-5.4-4-3.7 5.4-.6L10 2Z" fill="currentColor"/></svg><svg viewBox="0 0 20 20" width="14" height="14"><path d="m10 2 2.4 5 5.4.6-4 3.7 1.1 5.4L10 14l-4.9 2.7 1.1-5.4-4-3.7 5.4-.6L10 2Z" fill="currentColor"/></svg><svg viewBox="0 0 20 20" width="14" height="14"><path d="m10 2 2.4 5 5.4.6-4 3.7 1.1 5.4L10 14l-4.9 2.7 1.1-5.4-4-3.7 5.4-.6L10 2Z" fill="currentColor"/></svg><svg viewBox="0 0 20 20" width="14" height="14"><path d="m10 2 2.4 5 5.4.6-4 3.7 1.1 5.4L10 14l-4.9 2.7 1.1-5.4-4-3.7 5.4-.6L10 2Z" fill="currentColor"/></svg></span><strong class="font-bold text-tgb21-ink tabular-nums">4.9</strong><span class="tabular-nums">· 12,400 ratings</span></p>
      <p>Free forever · iPhone, iPad &amp; Mac</p>
    </div>
  </div>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tgb21-bg: #fff7ef;
  --color-tgb21-bg: oklch(0.98 0.014 67.7);
  --color-tgb21-glow1: #f5c6ff66;
  --color-tgb21-glow1: oklch(0.885 0.092 320.4 / 0.4);
  --color-tgb21-glow2: #ffd2a866;
  --color-tgb21-glow2: oklch(0.892 0.075 64.7 / 0.4);
  --color-tgb21-ink: #3b0f1f;
  --color-tgb21-ink: oklch(0.249 0.071 1.3);
  --color-tgb21-mut: #77505a;
  --color-tgb21-mut: oklch(0.477 0.054 2.5);
  --color-tgb21-line: #f1dccf;
  --color-tgb21-line: oklch(0.908 0.029 54);
  --color-tgb21-chip: #ffffffb3;
  --color-tgb21-chip: oklch(1 0 0 / 0.7);
  --color-tgb21-star: #f59e0b;
  --color-tgb21-star: oklch(0.769 0.165 70.1);
  --color-tgb21-p1: #e11d48;
  --color-tgb21-p1: oklch(0.586 0.222 17.6);
  --color-tgb21-p2: #c026d3;
  --color-tgb21-p2: oklch(0.591 0.257 322.9);
  --color-tgb21-p3: #7c3aed;
  --color-tgb21-p3: oklch(0.541 0.247 293);
  --color-tgb21-focus: #c026d3;
  --color-tgb21-focus: oklch(0.591 0.257 322.9);
  --font-tgb21-sans: 'Bricolage Grotesque', ui-sans-serif, system-ui, sans-serif;
  --ease-tgb21-spring: cubic-bezier(0.34, 1.8, 0.4, 1);
  --animate-tgb21-wobble: tgb21-wobble 7s ease-in-out infinite;

  @keyframes tgb21-wobble {
    0%,
        100% {
      border-radius: 30px;
    }

    30% {
      border-radius: 36px 24px 34px 26px / 32px 26px 34px 24px;
    }

    65% {
      border-radius: 26px 34px 24px 36px / 26px 34px 26px 32px;
    }
  }
}
/* Root rule: the full-bleed contract. */

.tgb-21 {
  width: 100%;
  min-height: 100svh;
}

@media (prefers-color-scheme: dark) {
  .tgb-21:not([data-theme="light"]) {
    --color-tgb21-bg: #160b18;
    --color-tgb21-bg: oklch(0.172 0.031 321.2);
    --color-tgb21-glow1: #7a1f8a59;
    --color-tgb21-glow1: oklch(0.434 0.177 321.1 / 0.35);
    --color-tgb21-glow2: #8a3a1a4d;
    --color-tgb21-glow2: oklch(0.452 0.118 40.7 / 0.3);
    --color-tgb21-ink: #fbeef5;
    --color-tgb21-ink: oklch(0.961 0.017 343.6);
    --color-tgb21-mut: #c9aebd;
    --color-tgb21-mut: oklch(0.779 0.037 343.5);
    --color-tgb21-line: #3a2338;
    --color-tgb21-line: oklch(0.294 0.049 329.8);
    --color-tgb21-chip: #ffffff12;
    --color-tgb21-chip: oklch(1 0 0 / 0.07);
    --color-tgb21-star: #fbbf24;
    --color-tgb21-star: oklch(0.837 0.164 84.4);
    --color-tgb21-focus: #f0abfc;
    --color-tgb21-focus: oklch(0.833 0.132 321.4);
  }
}

.tgb-21[data-theme="dark"] {
  --color-tgb21-bg: #160b18;
  --color-tgb21-bg: oklch(0.172 0.031 321.2);
  --color-tgb21-glow1: #7a1f8a59;
  --color-tgb21-glow1: oklch(0.434 0.177 321.1 / 0.35);
  --color-tgb21-glow2: #8a3a1a4d;
  --color-tgb21-glow2: oklch(0.452 0.118 40.7 / 0.3);
  --color-tgb21-ink: #fbeef5;
  --color-tgb21-ink: oklch(0.961 0.017 343.6);
  --color-tgb21-mut: #c9aebd;
  --color-tgb21-mut: oklch(0.779 0.037 343.5);
  --color-tgb21-line: #3a2338;
  --color-tgb21-line: oklch(0.294 0.049 329.8);
  --color-tgb21-chip: #ffffff12;
  --color-tgb21-chip: oklch(1 0 0 / 0.07);
  --color-tgb21-star: #fbbf24;
  --color-tgb21-star: oklch(0.837 0.164 84.4);
  --color-tgb21-focus: #f0abfc;
  --color-tgb21-focus: oklch(0.833 0.132 321.4);
}
```
