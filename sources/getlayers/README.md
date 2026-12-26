# GetLayers — public layer index

Source: <https://www.getlayers.ai/> · Sitemap: 1,374 `/layer/` routes

GetLayers is a paid design library. Its public pages still expose each layer's
metadata and a short preview video, and this archive records exactly that: the
page's **own** item record, never a related card from the “library previews” rail.

| What | Where |
|---|---|
| 1,374-route public index | [`index.json`](index.json) |
| Preview videos / posters (local only) | `_local_archive/getlayers/` (git-ignored) |
| Per-video audit with size, duration and SHA-256 | `reports/video-review-getlayers.csv` |

## Collection rule

The page embeds both the current item and up to hundreds of related items inside
its RSC payload. The parser matches `{"id":"<slug>"...}` for the URL's own slug and
ignores the related set. That is why the preview video always belongs to the item
it is filed under.

## Rights and prompts

GetLayers has no public redistribution licence for its library; a paid plan is
required for prompts and source. This repository therefore publishes metadata and
links only. Gated prompts are marked `prompt_status: "gated (account/premium); not
fetched"` — nothing is bypassed. Preview media is kept local for study and is not
committed or served publicly.

## Known limits on 2026-12-26

`manifest.json` lists `prompt_path` only where the file exists (2 rows: `flow-wave`, `soda`). `INDEX.md`
lists all 1,374 public routes from `index.json` with their preview status.
