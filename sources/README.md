# sources/ — the six libraries

**7,478 reference items.** Open the `INDEX.md` of a folder to see every item it holds; open `README.md` for how that source was collected and licensed.

## Read in this order

| # | Folder | Items | Read first | Why |
|---|---|---:|---|---|
| 1 | [`pinui/`](pinui/) | 52 | [`INDEX.md`](pinui/INDEX.md) | Real React source, MIT, installable. Start here for interactive components. |
| 2 | [`threeui/`](threeui/) | 43 | [`README.md`](threeui/README.md) | 3D / WebGL / motion: 43 MIT components with full source, plus a 2,483-route site index. |
| 3 | [`motionsites/`](motionsites/) | 440 free | [`README.md`](motionsites/README.md) | Index of 440 free rows (985 in total) with official links; 321 free prompt files kept in the tree. |
| 4 | [`lucianlabs/`](lucianlabs/) | 480 | [`README.md`](lucianlabs/README.md) | Highest craft per element: MIT, working code, runnable demo. |
| 5 | [`codefronts/`](codefronts/) | 5,089 | [`INDEX.md`](codefronts/INDEX.md) | Breadth: CSS/Tailwind components, layouts, motion, design styles. |
| 6 | [`getlayers/`](getlayers/) | 1,374 | [`README.md`](getlayers/README.md) | Five libraries — templates, 3D scenes, sections, backgrounds, gradients — with stack, tone and measured performance. Free prompts + metadata. |

## Choosing rule

1. Interactive component with behaviour → **pinui** (real React source).
2. Micro-interaction, chart, form, dashboard → **lucianlabs** (MIT, working code).
3. Whole section or landing-page structure → **motionsites**.
4. 3D, WebGL, scroll-driven hero → **threeui** for direction, then build.
5. Anything else — layout, navigation, motion, design style → **codefronts**.
6. Whole page or hero with a named stack and a measured perf budget → **getlayers**.

All six must be checked before code is written; the coverage block is defined in [`../START_HERE.md`](../START_HERE.md).

## Machine-readable

- `manifest.json` per folder: id, title, category, tags, path.
- `catalog.json` per folder: original catalogue metadata.
- Root [`catalog.json`](../catalog.json): totals for every source.
