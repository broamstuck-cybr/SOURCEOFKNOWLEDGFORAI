---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-profile-cards/neumorphic-profile-card-in-tailwind-css-with-soft-ui-shadows/"
title: "Neumorphic Profile Card in Tailwind CSS with Soft UI Shadows"
section: "components"
category: "tailwind-css-profile-cards"
category_name: "Tailwind CSS Profile Cards"
description: "A soft-UI researcher profile sculpted from paired light and dark shadows: an extruded avatar ring around a sunken well, inset stat wells, raised pill buttons…"
has_js: "false"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Neumorphic Profile Card in Tailwind CSS with Soft UI Shadows
Source: https://codefronts.com/components/tailwind-css-profile-cards/neumorphic-profile-card-in-tailwind-css-with-soft-ui-shadows/

A soft-UI researcher profile sculpted from paired light and dark shadows: an extruded avatar ring around a sunken well, inset stat wells, raised pill buttons that press inward on click and a neumorphic notification switch. Three shadow tokens (out, in, press) read two colour variables, so the dark theme is a genuinely sculpted graphite surface &mdash; not an inverted one &mdash; and every label clears 4.5:1, which classic neumorphism usually doesn't.
## HTML
```html
<section class="tpc-12 w-full min-h-svh grid place-items-center bg-tpc12-base px-5 py-14 font-tpc12-sans text-tpc12-ink antialiased" aria-label="Neumorphic soft UI profile card demo">
  <article class="w-full max-w-[21.5rem] rounded-[32px] bg-tpc12-base px-6 pt-8 pb-7 text-center shadow-tpc12-out sm:px-7" aria-labelledby="tpc-12-name">
    <div class="mx-auto grid size-28 place-items-center rounded-full bg-tpc12-base shadow-tpc12-out">
      <div class="relative grid size-[5.25rem] place-items-center rounded-full bg-tpc12-base text-[26px] font-extrabold tracking-[-0.02em] text-tpc12-mut shadow-tpc12-in" role="img" aria-label="Grace Sullivan">GS<span aria-hidden="true" class="absolute right-1 bottom-1 size-3.5 rounded-full bg-tpc12-ok ring-4 ring-tpc12-base"></span></div>
    </div>
    <h3 id="tpc-12-name" class="mt-6 text-[23px] leading-tight font-extrabold tracking-[-0.02em] text-balance">Grace Sullivan</h3>
    <p class="mt-1 text-[14px] font-semibold text-tpc12-acc">Senior UX Researcher</p>
    <p class="mt-3.5 text-[14px] leading-relaxed text-tpc12-mut text-pretty">Turning user interviews into product clarity for fintech teams in London and Toronto.</p>
    <dl class="mt-6 grid grid-cols-3 gap-3">
      <div class="grid gap-0.5 rounded-2xl bg-tpc12-base py-3.5 shadow-tpc12-in"><dt class="order-2 text-[11.5px] font-semibold text-tpc12-mut">Studies</dt><dd class="text-[19px] leading-none font-extrabold tabular-nums">84</dd></div>
      <div class="grid gap-0.5 rounded-2xl bg-tpc12-base py-3.5 shadow-tpc12-in"><dt class="order-2 text-[11.5px] font-semibold text-tpc12-mut">Years</dt><dd class="text-[19px] leading-none font-extrabold tabular-nums">15</dd></div>
      <div class="grid gap-0.5 rounded-2xl bg-tpc12-base py-3.5 shadow-tpc12-in"><dt class="order-2 text-[11.5px] font-semibold text-tpc12-mut">Interviews</dt><dd class="text-[19px] leading-none font-extrabold tabular-nums">1.2k</dd></div>
    </dl>
    <div class="mt-6 flex items-center gap-3.5">
      <a href="mailto:[email protected]" class="inline-flex min-h-12 flex-1 items-center justify-center gap-2 rounded-2xl bg-tpc12-base text-[14.5px] font-bold text-tpc12-ink shadow-tpc12-sm transition-[box-shadow,color] duration-200 hover:text-tpc12-acc active:shadow-tpc12-press focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-tpc12-acc motion-reduce:transition-none"><svg viewBox="0 0 20 20" width="17" height="17" aria-hidden="true" focusable="false"><path d="M3.5 5.5h13v9h-13zM3.5 6l6.5 5 6.5-5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>Get in touch</a>
      <a href="#tpc-12-name" aria-label="Book a 30-minute call with Grace" class="grid size-12 shrink-0 place-items-center rounded-2xl bg-tpc12-base text-tpc12-mut shadow-tpc12-sm transition-[box-shadow,color] duration-200 hover:text-tpc12-acc active:shadow-tpc12-press focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-tpc12-acc motion-reduce:transition-none"><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" focusable="false"><path d="M4 5.5h12v10.5H4zM4 9h12M7.5 3.5v3M12.5 3.5v3" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
      <a href="#tpc-12-name" aria-label="Grace Sullivan on LinkedIn" class="grid size-12 shrink-0 place-items-center rounded-2xl bg-tpc12-base text-tpc12-mut shadow-tpc12-sm transition-[box-shadow,color] duration-200 hover:text-tpc12-acc active:shadow-tpc12-press focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-tpc12-acc motion-reduce:transition-none"><svg viewBox="0 0 20 20" width="17" height="17" aria-hidden="true" focusable="false"><path d="M5 8v7M5 5v.01M9 15v-7M9 11a3 3 0 0 1 6 0v4" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
    </div>
    <label class="group/sw mt-6 flex min-h-12 cursor-pointer items-center justify-between gap-3 rounded-2xl px-4 py-2 text-left shadow-tpc12-in has-focus-visible:outline-2 has-focus-visible:outline-offset-4 has-focus-visible:outline-tpc12-acc">
      <span class="grid">
        <span class="text-[13.5px] font-bold">Study alerts</span>
        <span class="text-[12px] text-tpc12-mut">Email me when Grace recruits</span>
      </span>
      <input type="checkbox" role="switch" class="sr-only">
      <span aria-hidden="true" class="relative h-7 w-12 shrink-0 rounded-full bg-tpc12-base shadow-tpc12-press">
        <span class="absolute top-1 left-1 size-5 rounded-full bg-tpc12-base shadow-[2px_2px_5px_var(--color-tpc12-lo),-2px_-2px_5px_var(--color-tpc12-hi)] transition-[translate,background-color] duration-300 ease-[cubic-bezier(.3,1.4,.5,1)] group-has-checked/sw:translate-x-5 group-has-checked/sw:bg-tpc12-acc motion-reduce:transition-none"></span>
      </span>
    </label>
  </article>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tpc12-base: #e3e8ef;
  --color-tpc12-base: oklch(0.929 0.011 257);
  --color-tpc12-hi: #ffffff;
  --color-tpc12-hi: oklch(1 0 0);
  --color-tpc12-lo: #b8c0cd;
  --color-tpc12-lo: oklch(0.806 0.02 260);
  --color-tpc12-ink: #232c3d;
  --color-tpc12-ink: oklch(0.293 0.034 263);
  --color-tpc12-mut: #4f5a70;
  --color-tpc12-mut: oklch(0.467 0.038 264);
  --color-tpc12-acc: #3550c8;
  --color-tpc12-acc: oklch(0.486 0.189 269);
  --color-tpc12-ok: #12805c;
  --color-tpc12-ok: oklch(0.533 0.108 164);
  --font-tpc12-sans: 'Nunito', ui-rounded, system-ui, sans-serif;
  --shadow-tpc12-out: 10px 10px 22px var(--color-tpc12-lo), -10px -10px 22px var(--color-tpc12-hi);
  --shadow-tpc12-sm: 5px 5px 11px var(--color-tpc12-lo), -5px -5px 11px var(--color-tpc12-hi);
  --shadow-tpc12-in: inset 5px 5px 10px var(--color-tpc12-lo), inset -5px -5px 10px var(--color-tpc12-hi);
  --shadow-tpc12-press: inset 4px 4px 8px var(--color-tpc12-lo), inset -4px -4px 8px var(--color-tpc12-hi);
}
/* Root rule: the full-bleed contract, stated in CSS as well as in the markup's utilities. */

.tpc-12 {
  width: 100%;
  min-height: 100svh;
}

@media (prefers-color-scheme: dark) {
  .tpc-12:not([data-theme="light"]) {
    --color-tpc12-base: #272b34;
    --color-tpc12-base: oklch(0.289 0.017 266);
    --color-tpc12-hi: #343a46;
    --color-tpc12-hi: oklch(0.348 0.023 264);
    --color-tpc12-lo: #17191f;
    --color-tpc12-lo: oklch(0.214 0.012 271);
    --color-tpc12-ink: #e9edf4;
    --color-tpc12-ink: oklch(0.945 0.01 262);
    --color-tpc12-mut: #a7b0c2;
    --color-tpc12-mut: oklch(0.756 0.028 264);
    --color-tpc12-acc: #9db2ff;
    --color-tpc12-acc: oklch(0.777 0.113 272);
    --color-tpc12-ok: #5fe0a8;
    --color-tpc12-ok: oklch(0.82 0.141 162);
  }
}

.tpc-12[data-theme="dark"] {
  --color-tpc12-base: #272b34;
  --color-tpc12-base: oklch(0.289 0.017 266);
  --color-tpc12-hi: #343a46;
  --color-tpc12-hi: oklch(0.348 0.023 264);
  --color-tpc12-lo: #17191f;
  --color-tpc12-lo: oklch(0.214 0.012 271);
  --color-tpc12-ink: #e9edf4;
  --color-tpc12-ink: oklch(0.945 0.01 262);
  --color-tpc12-mut: #a7b0c2;
  --color-tpc12-mut: oklch(0.756 0.028 264);
  --color-tpc12-acc: #9db2ff;
  --color-tpc12-acc: oklch(0.777 0.113 272);
  --color-tpc12-ok: #5fe0a8;
  --color-tpc12-ok: oklch(0.82 0.141 162);
}
```
