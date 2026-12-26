---
source: "codefronts"
url: "https://codefronts.com/components/tailwind-css-profile-cards/tailwind-css-user-profile-dropdown-menu-for-navbar/"
title: "Tailwind CSS User Profile Dropdown Menu for Navbar"
section: "components"
category: "tailwind-css-profile-cards"
category_name: "Tailwind CSS Profile Cards"
description: "The avatar-triggered account menu from a SaaS navbar, shown in a believable dashboard: profile summary, a Pro plan card with a seats meter, settings /…"
has_js: "true"
---

Here's a working CSS demo from CodeFronts. Use it as-is or adapt to your framework. All classes are scoped under a unique prefix so the code won't collide with your existing styles. MIT licensed.
Demo: Tailwind CSS User Profile Dropdown Menu for Navbar
Source: https://codefronts.com/components/tailwind-css-profile-cards/tailwind-css-user-profile-dropdown-menu-for-navbar/

The avatar-triggered account menu from a SaaS navbar, shown in a believable dashboard: profile summary, a Pro plan card with a seats meter, settings / notifications / billing / help rows and a separated sign-out. It's a proper disclosure button &mdash; click or tap to open, Esc or clicking outside to close &mdash; and the panel springs from the trigger with origin-top-right, driven entirely by group-data-open/menu: variants.
## HTML
```html
<section class="tpc-20 w-full min-h-svh grid place-items-center bg-tpc20-bg bg-[radial-gradient(70%_55%_at_50%_0%,var(--color-tpc20-glow),transparent_72%)] px-3 py-10 font-tpc20-sans text-tpc20-ink antialiased sm:px-6" aria-label="Tailwind CSS user profile dropdown menu for a navbar demo">
  <div class="w-full max-w-[46rem] rounded-[1.4rem] bg-tpc20-app shadow-tpc20-app ring-1 ring-tpc20-line">
    <header class="relative z-10 flex items-center gap-2 rounded-t-[1.4rem] border-b border-tpc20-line bg-tpc20-nav/80 px-3 py-2 backdrop-blur-md sm:gap-3 sm:px-4">
      <a href="#" class="flex min-h-11 items-center gap-2.5 rounded-xl pe-2 font-bold tracking-[-0.02em] focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc20-ring">
        <span aria-hidden="true" class="grid size-8 place-items-center rounded-[0.6rem] bg-linear-to-br from-tpc20-acc to-tpc20-acc2 text-[15px] text-white shadow-tpc20-logo">V</span>Vertex
      </a>
      <nav aria-label="Main" class="max-md:hidden">
        <ul class="flex items-center gap-1 text-[13.5px] font-medium">
          <li><a href="#" aria-current="page" class="inline-flex min-h-9 items-center rounded-lg px-3 text-tpc20-mut transition-colors hover:text-tpc20-ink aria-[current=page]:bg-tpc20-chip aria-[current=page]:text-tpc20-ink focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc20-ring">Overview</a></li>
          <li><a href="#" class="inline-flex min-h-9 items-center rounded-lg px-3 text-tpc20-mut transition-colors hover:text-tpc20-ink focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc20-ring">Projects</a></li>
          <li><a href="#" class="inline-flex min-h-9 items-center rounded-lg px-3 text-tpc20-mut transition-colors hover:text-tpc20-ink focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc20-ring">Reports</a></li>
        </ul>
      </nav>
      <div class="ms-auto flex items-center gap-1.5">
        <button type="button" aria-label="Notifications, 3 unread" class="relative grid size-11 cursor-pointer place-items-center rounded-xl text-tpc20-mut transition-colors hover:bg-tpc20-chip hover:text-tpc20-ink focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc20-ring">
          <svg viewBox="0 0 20 20" width="19" height="19" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 8a5 5 0 0 1 10 0c0 4.5 1.8 6 1.8 6H3.2S5 12.5 5 8zM8.3 16.8a1.9 1.9 0 0 0 3.4 0"/></svg>
          <span aria-hidden="true" class="absolute top-2.5 right-2.5 size-2 rounded-full bg-tpc20-acc2 ring-2 ring-tpc20-nav"></span>
        </button>

        <div id="tpc-20-menu" data-open class="group/menu relative">
          <button type="button" data-trigger aria-expanded="true" aria-controls="tpc-20-panel" class="flex min-h-11 cursor-pointer items-center gap-2 rounded-full bg-tpc20-chip py-1.5 ps-1.5 pe-3 ring-1 ring-tpc20-line transition-[background-color,box-shadow] duration-200 hover:bg-tpc20-skel aria-expanded:ring-tpc20-acc/45 aria-expanded:shadow-[0_0_0_4px] aria-expanded:shadow-tpc20-acc/12 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-tpc20-ring motion-reduce:transition-none">
            <span aria-hidden="true" class="grid size-8 place-items-center rounded-full bg-linear-to-br from-tpc20-acc to-tpc20-acc2 text-[12px] font-bold text-white">DP</span>
            <span class="text-[13.5px] font-semibold max-sm:sr-only">Dana</span><span class="sr-only">, account menu</span>
            <svg viewBox="0 0 20 20" width="14" height="14" aria-hidden="true" class="text-tpc20-mut transition-transform duration-300 group-data-open/menu:rotate-180 motion-reduce:transition-none"><path d="m5.5 8 4.5 4.5L14.5 8" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>
          </button>

          <div id="tpc-20-panel" data-panel class="invisible absolute top-full right-0 mt-2.5 w-[min(18.5rem,calc(100vw-2rem))] origin-top-right -translate-y-1.5 scale-[.97] rounded-2xl bg-tpc20-panel p-1.5 opacity-0 shadow-tpc20-panel ring-1 ring-tpc20-line transition-[opacity,translate,scale,visibility] duration-200 ease-[cubic-bezier(.2,.8,.2,1)] group-data-open/menu:visible group-data-open/menu:translate-y-0 group-data-open/menu:scale-100 group-data-open/menu:opacity-100 motion-reduce:transition-none">
            <div class="flex items-center gap-3 px-2.5 pt-2.5 pb-3">
              <span aria-hidden="true" class="grid size-11 shrink-0 place-items-center rounded-xl bg-linear-to-br from-tpc20-acc to-tpc20-acc2 text-[14px] font-bold text-white shadow-tpc20-logo">DP</span>
              <div class="min-w-0">
                <p class="truncate text-[14.5px] font-semibold tracking-[-0.01em]">Dana Prescott</p>
                <p class="truncate text-[12.5px] text-tpc20-mut">[email protected]</p>
              </div>
            </div>
            <div class="mx-1 rounded-xl bg-tpc20-chip p-3 ring-1 ring-tpc20-line">
              <div class="flex items-center justify-between gap-2 text-[13px]">
                <span class="font-semibold">Pro plan</span>
                <span class="inline-flex items-center gap-1 rounded-full bg-tpc20-ok-bg px-2 py-0.5 text-[11.5px] font-semibold text-tpc20-ok"><span aria-hidden="true" class="size-1.5 rounded-full bg-current"></span>Active</span>
              </div>
              <div class="mt-2.5 flex items-baseline justify-between text-[12px] text-tpc20-mut tabular-nums"><span id="tpc-20-seats">Seats used</span><span><b class="font-semibold text-tpc20-ink">8</b> of 10</span></div>
              <div role="meter" aria-labelledby="tpc-20-seats" aria-valuemin="0" aria-valuemax="10" aria-valuenow="8" aria-valuetext="8 of 10 seats" class="mt-1.5 h-1.5 overflow-hidden rounded-full bg-tpc20-skel"><div class="h-full w-4/5 rounded-full bg-linear-to-r from-tpc20-acc to-tpc20-acc2"></div></div>
            </div>
            <nav aria-label="Account" class="mt-1.5">
              <ul class="grid">
                <li><a href="#" class="group/i tpc20-item"><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" class="shrink-0 text-tpc20-mut group-hover/i:text-tpc20-acc-ink" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="10" cy="10" r="2.6"/><path d="M10 2.5v2M10 15.5v2M2.5 10h2M15.5 10h2M4.7 4.7l1.4 1.4M13.9 13.9l1.4 1.4M4.7 15.3l1.4-1.4M13.9 6.1l1.4-1.4"/></svg>Settings<kbd class="ms-auto rounded-md bg-tpc20-chip px-1.5 py-0.5 font-tpc20-sans text-[11px] text-tpc20-mut ring-1 ring-tpc20-line">⌘ ,</kbd></a></li>
                <li><a href="#" class="group/i tpc20-item"><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" class="shrink-0 text-tpc20-mut group-hover/i:text-tpc20-acc-ink" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 8a5 5 0 0 1 10 0c0 4.5 1.8 6 1.8 6H3.2S5 12.5 5 8zM8.3 16.8a1.9 1.9 0 0 0 3.4 0"/></svg>Notifications<span class="ms-auto grid h-5 min-w-5 place-items-center rounded-full bg-tpc20-acc px-1.5 text-[11px] font-semibold text-white tabular-nums">3<span class="sr-only"> unread</span></span></a></li>
                <li><a href="#" class="group/i tpc20-item"><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" class="shrink-0 text-tpc20-mut group-hover/i:text-tpc20-acc-ink" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="2.5" y="4.5" width="15" height="11" rx="2.5"/><path d="M2.5 8.5h15M5.5 12.5h3"/></svg>Billing</a></li>
                <li><a href="#" class="group/i tpc20-item"><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" class="shrink-0 text-tpc20-mut group-hover/i:text-tpc20-acc-ink" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="10" cy="10" r="7.5"/><path d="M7.8 7.8a2.3 2.3 0 1 1 3.2 2.1c-.6.3-1 .8-1 1.5v.4M10 14.3v.01"/></svg>Help &amp; support</a></li>
              </ul>
            </nav>
            <div class="mx-2 my-1.5 h-px bg-tpc20-line"></div>
            <button type="button" class="group/i tpc20-item w-full cursor-pointer text-tpc20-danger hover:bg-tpc20-danger/10 hover:text-tpc20-danger"><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" class="shrink-0" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M8 17H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h3M13 14l4-4-4-4M17 10H8"/></svg>Sign out</button>
          </div>
        </div>
      </div>
    </header>

    <main class="px-4 pt-6 pb-7 sm:px-6">
      <h2 class="text-[1.25rem] font-bold tracking-[-0.02em] text-balance">Good morning, Dana</h2>
      <p class="mt-1 text-[13.5px] text-tpc20-mut">Here&rsquo;s what changed since Friday.</p>
      <dl class="mt-5 grid grid-cols-1 gap-3 sm:grid-cols-3">
        <div class="flex flex-col-reverse gap-1 rounded-2xl bg-tpc20-nav p-4 ring-1 ring-tpc20-line"><dt class="text-[12.5px] text-tpc20-mut">Monthly revenue</dt><dd class="text-[1.35rem] font-bold tracking-[-0.02em] tabular-nums">$48.2k <span class="text-[12px] font-semibold text-tpc20-ok">+6.4%</span></dd></div>
        <div class="flex flex-col-reverse gap-1 rounded-2xl bg-tpc20-nav p-4 ring-1 ring-tpc20-line"><dt class="text-[12.5px] text-tpc20-mut">Active users</dt><dd class="text-[1.35rem] font-bold tracking-[-0.02em] tabular-nums">2,914</dd></div>
        <div class="flex flex-col-reverse gap-1 rounded-2xl bg-tpc20-nav p-4 ring-1 ring-tpc20-line"><dt class="text-[12.5px] text-tpc20-mut">Churn</dt><dd class="text-[1.35rem] font-bold tracking-[-0.02em] tabular-nums">1.8%</dd></div>
      </dl>
      <div aria-hidden="true" class="mt-3 flex h-48 items-end gap-2 rounded-2xl bg-tpc20-nav px-4 pt-6 pb-4 ring-1 ring-tpc20-line">
        <span class="h-[38%] flex-1 rounded-md bg-tpc20-skel"></span><span class="h-[52%] flex-1 rounded-md bg-tpc20-skel"></span><span class="h-[45%] flex-1 rounded-md bg-tpc20-skel"></span><span class="h-[64%] flex-1 rounded-md bg-tpc20-skel"></span><span class="h-[58%] flex-1 rounded-md bg-tpc20-skel"></span><span class="h-[76%] flex-1 rounded-md bg-tpc20-skel"></span><span class="h-[70%] flex-1 rounded-md bg-tpc20-skel"></span><span class="h-full flex-1 rounded-md bg-linear-to-t from-tpc20-acc to-tpc20-acc2"></span>
      </div>
    </main>
  </div>
</section>
```
## CSS
```css
@import "tailwindcss";

@theme {
  --color-tpc20-bg: #f1f3fd;
  --color-tpc20-bg: oklch(0.965 0.014 278);
  --color-tpc20-glow: #cfd3ffa6;
  --color-tpc20-glow: oklch(0.88 0.07 282 / 0.65);
  --color-tpc20-app: #f9fafe;
  --color-tpc20-app: oklch(0.985 0.006 278);
  --color-tpc20-nav: #fdfeff;
  --color-tpc20-nav: oklch(0.997 0.003 278);
  --color-tpc20-panel: #fdfeff;
  --color-tpc20-panel: oklch(0.997 0.003 278);
  --color-tpc20-chip: #eef0fc;
  --color-tpc20-chip: oklch(0.958 0.016 278);
  --color-tpc20-skel: #e5e7f4;
  --color-tpc20-skel: oklch(0.93 0.018 278);
  --color-tpc20-ink: #171b30;
  --color-tpc20-ink: oklch(0.23 0.04 275);
  --color-tpc20-mut: #575c75;
  --color-tpc20-mut: oklch(0.48 0.04 275);
  --color-tpc20-line: #dee0ef;
  --color-tpc20-line: oklch(0.91 0.02 278);
  --color-tpc20-acc: #4f46e5;
  --color-tpc20-acc: oklch(0.51 0.23 277);
  --color-tpc20-acc2: #b825a3;
  --color-tpc20-acc2: oklch(0.55 0.22 335);
  --color-tpc20-acc-ink: #4641c7;
  --color-tpc20-acc-ink: oklch(0.47 0.2 277);
  --color-tpc20-ring: #524ce3;
  --color-tpc20-ring: oklch(0.52 0.22 277);
  --color-tpc20-ok: #00774b;
  --color-tpc20-ok: oklch(0.5 0.12 160);
  --color-tpc20-ok-bg: #c6f5da;
  --color-tpc20-ok-bg: oklch(0.93 0.06 160);
  --color-tpc20-danger: #c51d28;
  --color-tpc20-danger: oklch(0.53 0.2 25);
  --font-tpc20-sans: 'Plus Jakarta Sans', system-ui, sans-serif;
  --shadow-tpc20-app: 0 1px 2px oklch(0.3 0.06 278 / 0.06), 0 30px 70px -34px oklch(0.35 0.12 278 / 0.4);
  --shadow-tpc20-panel: 0 1px 2px oklch(0.25 0.06 278 / 0.08), 0 8px 16px -6px oklch(0.25 0.08 278 / 0.12), 0 28px 60px -18px oklch(0.25 0.12 278 / 0.38);
  --shadow-tpc20-logo: inset 0 1px 0 oklch(1 0 0 / 0.25), 0 6px 14px -6px oklch(0.51 0.23 277 / 0.7);
}
/* Root rule: the full-bleed contract, stated in CSS as well as in the markup's utilities, so the
   stage is sized before the browser build compiles. */

.tpc-20 {
  width: 100%;
  min-height: 100svh;
}
/* One menu row, defined once: 44px tall, icon + label, tinted hover, visible focus. */

@utility tpc20-item {
  @apply flex min-h-11 items-center gap-3 rounded-xl px-2.5 text-left text-[13.5px] font-medium text-tpc20-ink transition-colors duration-150 hover:bg-tpc20-chip focus-visible:outline-2 focus-visible:-outline-offset-2 focus-visible:outline-tpc20-ring motion-reduce:transition-none;
}
/* Dark "indigo dusk": layered navy surfaces (app < nav < panel < chip) so the dropdown reads as the top layer. */

@media (prefers-color-scheme: dark) {
  .tpc-20:not([data-theme="light"]) {
    --color-tpc20-bg: #090b19;
    --color-tpc20-bg: oklch(0.155 0.03 278);
    --color-tpc20-glow: #28245e80;
    --color-tpc20-glow: oklch(0.3 0.1 282 / 0.5);
    --color-tpc20-app: #0f1121;
    --color-tpc20-app: oklch(0.185 0.032 278);
    --color-tpc20-nav: #131527;
    --color-tpc20-nav: oklch(0.205 0.035 278);
    --color-tpc20-panel: #181a2d;
    --color-tpc20-panel: oklch(0.225 0.038 278);
    --color-tpc20-chip: #202339;
    --color-tpc20-chip: oklch(0.265 0.042 278);
    --color-tpc20-skel: #1f2237;
    --color-tpc20-skel: oklch(0.26 0.04 278);
    --color-tpc20-ink: #f0f1f9;
    --color-tpc20-ink: oklch(0.96 0.01 278);
    --color-tpc20-mut: #aeb2ce;
    --color-tpc20-mut: oklch(0.77 0.04 278);
    --color-tpc20-line: #30334c;
    --color-tpc20-line: oklch(0.33 0.045 278);
    --color-tpc20-acc: #4f46e5;
    --color-tpc20-acc: oklch(0.51 0.23 277);
    --color-tpc20-acc2: #b825a3;
    --color-tpc20-acc2: oklch(0.55 0.22 335);
    --color-tpc20-acc-ink: #aab6ff;
    --color-tpc20-acc-ink: oklch(0.8 0.12 277);
    --color-tpc20-ring: #a3afff;
    --color-tpc20-ring: oklch(0.78 0.13 277);
    --color-tpc20-ok: #59e1a2;
    --color-tpc20-ok: oklch(0.82 0.15 160);
    --color-tpc20-ok-bg: #074029;
    --color-tpc20-ok-bg: oklch(0.33 0.07 160);
    --color-tpc20-danger: #ff8482;
    --color-tpc20-danger: oklch(0.75 0.15 22);
  }
}

.tpc-20[data-theme="dark"] {
  --color-tpc20-bg: #090b19;
  --color-tpc20-bg: oklch(0.155 0.03 278);
  --color-tpc20-glow: #28245e80;
  --color-tpc20-glow: oklch(0.3 0.1 282 / 0.5);
  --color-tpc20-app: #0f1121;
  --color-tpc20-app: oklch(0.185 0.032 278);
  --color-tpc20-nav: #131527;
  --color-tpc20-nav: oklch(0.205 0.035 278);
  --color-tpc20-panel: #181a2d;
  --color-tpc20-panel: oklch(0.225 0.038 278);
  --color-tpc20-chip: #202339;
  --color-tpc20-chip: oklch(0.265 0.042 278);
  --color-tpc20-skel: #1f2237;
  --color-tpc20-skel: oklch(0.26 0.04 278);
  --color-tpc20-ink: #f0f1f9;
  --color-tpc20-ink: oklch(0.96 0.01 278);
  --color-tpc20-mut: #aeb2ce;
  --color-tpc20-mut: oklch(0.77 0.04 278);
  --color-tpc20-line: #30334c;
  --color-tpc20-line: oklch(0.33 0.045 278);
  --color-tpc20-acc: #4f46e5;
  --color-tpc20-acc: oklch(0.51 0.23 277);
  --color-tpc20-acc2: #b825a3;
  --color-tpc20-acc2: oklch(0.55 0.22 335);
  --color-tpc20-acc-ink: #aab6ff;
  --color-tpc20-acc-ink: oklch(0.8 0.12 277);
  --color-tpc20-ring: #a3afff;
  --color-tpc20-ring: oklch(0.78 0.13 277);
  --color-tpc20-ok: #59e1a2;
  --color-tpc20-ok: oklch(0.82 0.15 160);
  --color-tpc20-ok-bg: #074029;
  --color-tpc20-ok-bg: oklch(0.33 0.07 160);
  --color-tpc20-danger: #ff8482;
  --color-tpc20-danger: oklch(0.75 0.15 22);
}
```

## JavaScript
```js
(() => {
  const root = document.getElementById('tpc-20-menu');
  if (!root || root.dataset.wired) return;
  root.dataset.wired = '1';
  const btn = root.querySelector('[data-trigger]');
  const panel = root.querySelector('[data-panel]');
  if (!btn || !panel) return;
  const isOpen = () => root.hasAttribute('data-open');
  const set = (open, refocus) => {
    root.toggleAttribute('data-open', open);
    btn.setAttribute('aria-expanded', String(open));
    panel.toggleAttribute('inert', !open);
    if (!open && refocus) btn.focus();
  };
  set(isOpen());
  btn.addEventListener('click', () => set(!isOpen()));
  document.addEventListener('click', (e) => { if (isOpen() && !root.contains(e.target)) set(false); });
  root.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && isOpen()) { e.preventDefault(); set(false, true); }
  });
  root.addEventListener('focusout', (e) => {
    if (isOpen() && e.relatedTarget && !root.contains(e.relatedTarget)) set(false);
  });
})();
```
