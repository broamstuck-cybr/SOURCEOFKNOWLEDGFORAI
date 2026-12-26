---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-profile-cards/expandable-tailwind-profile-card-with-show-more-bio-toggle/"
title: "Expandable Tailwind Profile Card with Show More Bio Toggle"
section: "components"
category: "tailwind-css-profile-cards"
category_name: "Tailwind CSS Profile Cards"
description: "A compact profile that expands to its true height to reveal a bio, linked handles and stats."
has_js: "true"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Expandable Tailwind Profile Card with Show More Bio Toggle
Source: https://codefronts.com/components/tailwind-css-profile-cards/expandable-tailwind-profile-card-with-show-more-bio-toggle/

A compact profile that expands to its true height to reveal a bio, linked handles and stats. The reveal is the grid-rows-[0fr] &rarr; group-data-open/card:grid-rows-[1fr] trick, so there's no max-height guess; the script only flips data-open, aria-expanded and inert. The markup ships expanded, so without JavaScript the whole profile is simply visible.
## HTML
```html
<section class="tpc-19 w-full min-h-svh grid place-items-center bg-tpc19-bg bg-[radial-gradient(65%_55%_at_50%_0%,var(--color-tpc19-glow),transparent_72%)] px-4 py-14 font-tpc19-sans text-tpc19-ink antialiased" aria-label="Expandable Tailwind profile card with show more bio toggle demo">
  <article id="tpc-19-card" data-open aria-labelledby="tpc-19-name" class="group/card w-full max-w-[24.5rem] rounded-[1.6rem] bg-tpc19-card p-5 shadow-tpc19-card ring-1 ring-tpc19-line transition-shadow duration-500 data-open:shadow-tpc19-open motion-reduce:transition-none sm:p-6">
    <div class="flex items-center gap-3.5">
      <div class="relative shrink-0">
        <span role="img" aria-label="Omar Tahir" class="grid size-14 place-items-center rounded-[1.1rem] bg-linear-to-br from-tpc19-acc to-tpc19-acc2 font-tpc19-display text-[1.2rem] font-bold text-white shadow-tpc19-avatar">OT</span>
        <span aria-hidden="true" class="absolute -right-0.5 -bottom-0.5 size-3.5 rounded-full bg-tpc19-live ring-[3px] ring-tpc19-card"></span>
      </div>
      <div class="min-w-0 flex-1">
        <h2 id="tpc-19-name" class="font-tpc19-display text-[1.2rem] leading-tight font-bold tracking-[-0.02em]">Omar Tahir</h2>
        <p class="mt-0.5 text-[13px] text-tpc19-mut">Data Scientist · Causal inference</p>
      </div>
      <button type="button" data-toggle aria-expanded="true" aria-controls="tpc-19-more" class="grid size-11 shrink-0 cursor-pointer place-items-center rounded-full bg-tpc19-chip text-tpc19-acc-ink ring-1 ring-tpc19-line transition-[background-color,color,box-shadow] duration-200 hover:bg-tpc19-acc/12 aria-expanded:bg-tpc19-acc aria-expanded:text-white aria-expanded:ring-tpc19-acc aria-expanded:shadow-tpc19-avatar focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc19-ring motion-reduce:transition-none">
        <span class="sr-only">Omar's full profile</span>
        <svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" class="transition-transform duration-500 ease-[cubic-bezier(.34,1.4,.5,1)] group-data-open/card:rotate-180 motion-reduce:transition-none"><path d="m5.5 8 4.5 4.5L14.5 8" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>
      </button>
    </div>

    <ul class="mt-4 flex flex-wrap gap-1.5" aria-label="Core skills">
      <li class="rounded-full bg-tpc19-chip px-2.5 py-1 font-tpc19-mono text-[11.5px] text-tpc19-acc-ink ring-1 ring-tpc19-line">python</li>
      <li class="rounded-full bg-tpc19-chip px-2.5 py-1 font-tpc19-mono text-[11.5px] text-tpc19-acc-ink ring-1 ring-tpc19-line">dbt</li>
      <li class="rounded-full bg-tpc19-chip px-2.5 py-1 font-tpc19-mono text-[11.5px] text-tpc19-acc-ink ring-1 ring-tpc19-line">causal-ml</li>
      <li class="rounded-full bg-tpc19-chip px-2.5 py-1 font-tpc19-mono text-[11.5px] text-tpc19-acc-ink ring-1 ring-tpc19-line">bayesian</li>
    </ul>

    <div id="tpc-19-more" class="grid grid-rows-[0fr] transition-[grid-template-rows] duration-500 ease-[cubic-bezier(.4,0,.2,1)] group-data-open/card:grid-rows-[1fr] motion-reduce:transition-none">
      <div class="-mx-2 min-h-0 overflow-hidden px-2">
        <div class="pt-5 pb-1 opacity-0 transition-[opacity,translate] duration-500 ease-[cubic-bezier(.16,1,.3,1)] -translate-y-1 group-data-open/card:translate-y-0 group-data-open/card:opacity-100 motion-reduce:transition-none">
          <p class="border-t border-tpc19-line pt-4 text-[14px] leading-relaxed text-pretty text-tpc19-mut">Turning messy event data into decisions. I build experimentation platforms and uplift models for growth teams &mdash; currently at Ledgerly in Toronto.</p>
          <ul class="mt-3 grid gap-0.5" aria-label="Elsewhere">
            <li><a href="#" class="group/h flex min-h-11 items-center gap-3 rounded-xl px-2 -mx-2 transition-colors duration-200 hover:bg-tpc19-chip focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc19-ring motion-reduce:transition-none"><span aria-hidden="true" class="grid size-8 shrink-0 place-items-center rounded-lg bg-tpc19-chip text-tpc19-acc-ink ring-1 ring-tpc19-line group-hover/h:bg-tpc19-card"><svg viewBox="0 0 20 20" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M7.5 16c-3 .9-3-1.5-4.2-1.8M12.5 18v-2.6a2.3 2.3 0 0 0-.6-1.7c2.1-.2 4.3-1 4.3-4.7a3.6 3.6 0 0 0-1-2.5 3.4 3.4 0 0 0-.1-2.5s-.8-.2-2.6 1a9 9 0 0 0-4.6 0C6.1 3.8 5.3 4 5.3 4a3.4 3.4 0 0 0-.1 2.5 3.6 3.6 0 0 0-1 2.5c0 3.7 2.2 4.5 4.3 4.7a2.3 2.3 0 0 0-.6 1.7V18"/></svg></span><span class="min-w-0 flex-1"><span class="block text-[13.5px] font-medium">GitHub</span><span class="block truncate font-tpc19-mono text-[11.5px] text-tpc19-mut">github.com/omartahir</span></span><svg viewBox="0 0 20 20" width="15" height="15" aria-hidden="true" class="shrink-0 text-tpc19-mut transition-transform duration-200 group-hover/h:translate-x-0.5 motion-reduce:transition-none"><path d="M6 14 14 6m-6.5 0H14v6.5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg></a></li>
            <li><a href="#" class="group/h flex min-h-11 items-center gap-3 rounded-xl px-2 -mx-2 transition-colors duration-200 hover:bg-tpc19-chip focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc19-ring motion-reduce:transition-none"><span aria-hidden="true" class="grid size-8 shrink-0 place-items-center rounded-lg bg-tpc19-chip text-tpc19-acc-ink ring-1 ring-tpc19-line group-hover/h:bg-tpc19-card"><svg viewBox="0 0 20 20" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="14" height="14" rx="3"/><path d="M7 9v4.5M7 6.5v.01M10 13.5V9m0 2a2 2 0 0 1 4 0v2.5"/></svg></span><span class="min-w-0 flex-1"><span class="block text-[13.5px] font-medium">LinkedIn</span><span class="block truncate font-tpc19-mono text-[11.5px] text-tpc19-mut">linkedin.com/in/omartahir</span></span><svg viewBox="0 0 20 20" width="15" height="15" aria-hidden="true" class="shrink-0 text-tpc19-mut transition-transform duration-200 group-hover/h:translate-x-0.5 motion-reduce:transition-none"><path d="M6 14 14 6m-6.5 0H14v6.5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg></a></li>
            <li><a href="#" class="group/h flex min-h-11 items-center gap-3 rounded-xl px-2 -mx-2 transition-colors duration-200 hover:bg-tpc19-chip focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc19-ring motion-reduce:transition-none"><span aria-hidden="true" class="grid size-8 shrink-0 place-items-center rounded-lg bg-tpc19-chip text-tpc19-acc-ink ring-1 ring-tpc19-line group-hover/h:bg-tpc19-card"><svg viewBox="0 0 20 20" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M10 17.5a7.5 7.5 0 1 0 0-15 7.5 7.5 0 0 0 0 15zM2.5 10h15M10 2.5a11.5 11.5 0 0 1 0 15 11.5 11.5 0 0 1 0-15z"/></svg></span><span class="min-w-0 flex-1"><span class="block text-[13.5px] font-medium">Notebook</span><span class="block truncate font-tpc19-mono text-[11.5px] text-tpc19-mut">omar.data/notes</span></span><svg viewBox="0 0 20 20" width="15" height="15" aria-hidden="true" class="shrink-0 text-tpc19-mut transition-transform duration-200 group-hover/h:translate-x-0.5 motion-reduce:transition-none"><path d="M6 14 14 6m-6.5 0H14v6.5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg></a></li>
          </ul>
          <dl class="mt-4 grid grid-cols-3 divide-x divide-tpc19-line rounded-2xl bg-tpc19-chip py-3 text-center ring-1 ring-tpc19-line">
            <div class="flex flex-col-reverse"><dt class="text-[11.5px] text-tpc19-mut">Models</dt><dd class="font-tpc19-display text-[1.15rem] font-bold tabular-nums">47</dd></div>
            <div class="flex flex-col-reverse"><dt class="text-[11.5px] text-tpc19-mut">Papers</dt><dd class="font-tpc19-display text-[1.15rem] font-bold tabular-nums">9</dd></div>
            <div class="flex flex-col-reverse"><dt class="text-[11.5px] text-tpc19-mut">Followers</dt><dd class="font-tpc19-display text-[1.15rem] font-bold tabular-nums">3.2k</dd></div>
          </dl>
        </div>
      </div>
    </div>
  </article>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tpc19-bg: #eaf8f6;
  --color-tpc19-bg: oklch(0.968 0.014 190);
  --color-tpc19-glow: #ace9dcb3;
  --color-tpc19-glow: oklch(0.89 0.065 180 / 0.7);
  --color-tpc19-card: #fafffe;
  --color-tpc19-card: oklch(0.995 0.005 185);
  --color-tpc19-chip: #e3f6f3;
  --color-tpc19-chip: oklch(0.958 0.02 185);
  --color-tpc19-ink: #062427;
  --color-tpc19-ink: oklch(0.24 0.035 205);
  --color-tpc19-mut: #3f6264;
  --color-tpc19-mut: oklch(0.47 0.04 200);
  --color-tpc19-line: #cee5e3;
  --color-tpc19-line: oklch(0.905 0.025 188);
  --color-tpc19-acc: #007d71;
  --color-tpc19-acc: oklch(0.52 0.11 185);
  --color-tpc19-acc2: #00774b;
  --color-tpc19-acc2: oklch(0.5 0.12 160);
  --color-tpc19-acc-ink: #00655e;
  --color-tpc19-acc-ink: oklch(0.45 0.09 188);
  --color-tpc19-ring: #007d71;
  --color-tpc19-ring: oklch(0.52 0.11 185);
  --color-tpc19-live: #0fa05c;
  --color-tpc19-live: oklch(0.62 0.15 155);
  --font-tpc19-sans: 'Onest', system-ui, sans-serif;
  --font-tpc19-display: 'Space Grotesk', 'Onest', system-ui, sans-serif;
  --font-tpc19-mono: 'JetBrains Mono', ui-monospace, monospace;
  --shadow-tpc19-card: 0 1px 2px oklch(0.3 0.04 200 / 0.06), 0 22px 50px -28px oklch(0.35 0.07 195 / 0.38);
  --shadow-tpc19-open: 0 1px 2px oklch(0.3 0.04 200 / 0.06), 0 36px 70px -30px oklch(0.4 0.1 185 / 0.5);
  --shadow-tpc19-avatar: 0 10px 22px -10px oklch(0.52 0.11 185 / 0.8);
}
/* Root rule: the full-bleed contract, stated in CSS as well as in the markup's utilities, so the
   stage is sized before the browser build compiles. */

.tpc-19 {
  width: 100%;
  min-height: 100svh;
}
/* Dark "deep tide": the same tokens re-pointed; the accent ink and focus ring turn to pale aqua for 9:1+. */

@media (prefers-color-scheme: dark) {
  .tpc-19:not([data-theme="light"]) {
    --color-tpc19-bg: #021213;
    --color-tpc19-bg: oklch(0.165 0.025 200);
    --color-tpc19-glow: #00383280;
    --color-tpc19-glow: oklch(0.3 0.065 185 / 0.5);
    --color-tpc19-card: #051d1d;
    --color-tpc19-card: oklch(0.21 0.03 195);
    --color-tpc19-chip: #0a2827;
    --color-tpc19-chip: oklch(0.255 0.035 192);
    --color-tpc19-ink: #ebf6f4;
    --color-tpc19-ink: oklch(0.965 0.012 180);
    --color-tpc19-mut: #98bdb9;
    --color-tpc19-mut: oklch(0.77 0.04 188);
    --color-tpc19-line: #1a3c3a;
    --color-tpc19-line: oklch(0.33 0.04 190);
    --color-tpc19-acc: #007d71;
    --color-tpc19-acc: oklch(0.52 0.11 185);
    --color-tpc19-acc2: #00774b;
    --color-tpc19-acc2: oklch(0.5 0.12 160);
    --color-tpc19-acc-ink: #74e2c6;
    --color-tpc19-acc-ink: oklch(0.84 0.11 175);
    --color-tpc19-ring: #6ddcc0;
    --color-tpc19-ring: oklch(0.82 0.11 175);
    --color-tpc19-live: #56db8f;
    --color-tpc19-live: oklch(0.8 0.16 155);
  }
}

.tpc-19[data-theme="dark"] {
  --color-tpc19-bg: #021213;
  --color-tpc19-bg: oklch(0.165 0.025 200);
  --color-tpc19-glow: #00383280;
  --color-tpc19-glow: oklch(0.3 0.065 185 / 0.5);
  --color-tpc19-card: #051d1d;
  --color-tpc19-card: oklch(0.21 0.03 195);
  --color-tpc19-chip: #0a2827;
  --color-tpc19-chip: oklch(0.255 0.035 192);
  --color-tpc19-ink: #ebf6f4;
  --color-tpc19-ink: oklch(0.965 0.012 180);
  --color-tpc19-mut: #98bdb9;
  --color-tpc19-mut: oklch(0.77 0.04 188);
  --color-tpc19-line: #1a3c3a;
  --color-tpc19-line: oklch(0.33 0.04 190);
  --color-tpc19-acc: #007d71;
  --color-tpc19-acc: oklch(0.52 0.11 185);
  --color-tpc19-acc2: #00774b;
  --color-tpc19-acc2: oklch(0.5 0.12 160);
  --color-tpc19-acc-ink: #74e2c6;
  --color-tpc19-acc-ink: oklch(0.84 0.11 175);
  --color-tpc19-ring: #6ddcc0;
  --color-tpc19-ring: oklch(0.82 0.11 175);
  --color-tpc19-live: #56db8f;
  --color-tpc19-live: oklch(0.8 0.16 155);
}
```

## JavaScript
```js
(() => {
  const card = document.getElementById('tpc-19-card');
  if (!card || card.dataset.wired) return;
  card.dataset.wired = '1';
  const btn = card.querySelector('[data-toggle]');
  const more = card.querySelector('#tpc-19-more');
  if (!btn || !more) return;
  const set = (open) => {
    card.toggleAttribute('data-open', open);
    btn.setAttribute('aria-expanded', String(open));
    more.toggleAttribute('inert', !open);
  };
  // Markup ships expanded (the no-JS fallback); collapse once the script is here to toggle it.
  set(false);
  btn.addEventListener('click', () => set(!card.hasAttribute('data-open')));
  card.addEventListener('keydown', (e) => {
    if (e.key !== 'Escape' || !card.hasAttribute('data-open')) return;
    set(false);
    btn.focus();
  });
})();
```
