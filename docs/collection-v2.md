# Collection v2 — what changed, and why the videos are now right

Date: 2026-11-24. Six sites, three GitHub passes per site, one canonical copy per item.

## 1. What the old archive got wrong

| Problem | Evidence | Fix |
|---|---|---|
| Three of six sites were missing entirely | no `pinui`, `threeui`, `getlayers` folders | added from official registry / MIT repo / sitemap |
| MotionSites "video" field was trusted blindly | 55 free rows are `.webp`, 3 are `.gif` | strict extension classification; images go to `image`, never `video` |
| GetLayers related cards could be mistaken for the item | each page embeds hundreds of `libraryPreviews` | parser matches the URL's own slug only |
| Lucian was 400 items, not the current 480 | official catalogue says `count=480` | rebuilt from `api/v1/en/e/*.txt` |
| CodeFronts coverage was unproven | sitemap 5,047 vs manifest 5,047 | confirmed 1:1, zero missing, zero extra |

## 2. Final inventory

| Source | Public tree | Items | Video | Local-only |
|---|---|---:|---|---|
| CodeFronts | prompts + metadata | 5,047 | none published | — |
| LucianLabs | prompts + 480 runnable demos | 480 | none published | — |
| MotionSites | index + official links | 354 free of 826 | 250 MP4/WebM verified | prompts + media |
| Pin UI | registry + code | 42 (31 + 11 Blocx) | 31 clips mapped | clips + posters |
| ThreeUI | MIT Community source | 43 components / 2,470 routes | interactive, no per-item video | — |
| GetLayers | index + links | 966 routes | 861 previews verified, 69 gated | previews + posters |

## 3. The video rule (the actual bug fix)

A row is only a video when the URL path ends in `.mp4`, `.webm`, `.mov` or `.m4v`.
`.m3u8` is HLS and is recorded with ffmpeg. `.webp`, `.gif`, `.png`, `.jpg` are
images. Every accepted file gets a SHA-256 and an ffprobe duration; every rejected
one keeps a reason in `reports/video-review.csv`.

For GetLayers, the page contains its own item plus a “related” rail. The parser
decodes the RSC payload, finds `{"id":"<slug>"...}` for the **requested slug**, and
takes only that record. A related card's video can no longer be filed under the
wrong item.

## 4. Rights boundary

- **Public tree**: code and prompts with an explicit MIT grant (CodeFronts, Lucian,
  ThreeUI Community, Pin UI code), plus link-only indexes for MotionSites and
  GetLayers.
- **Local only** (`_local_archive/`, git-ignored): MotionSites media/free prompts,
  GetLayers previews, Pin UI demo recordings. These are not committed or served.
- **Not fetched**: GetLayers gated prompts, MotionSites paid rows, ThreeUI Pro/Beta,
  MotionSites Mux streams that return 403.
- The 321 MotionSites prompt files already in the public repo were left untouched
  at the owner's request; the risk is documented in `NOTICE.md`.

## 5. Verification

```bash
python3 scripts/verify.py        # counts, files, hashes, classification
python3 scripts/build_index.py   # INDEX.md + catalog.json
python3 scripts/build_report.py  # video-review.csv + stats xlsx
```

`verify.py` requires: CodeFronts 5,047; Lucian 480; Pin UI 42; ThreeUI 43 with
matching hashes; MotionSites 826/354; GetLayers 966 unique routes.

## 6. Known limitations, stated plainly

- MotionSites rows `no-code-waitlist` and `visual-hero` use Mux HLS URLs that return
  403. They are classified as HLS, marked failed, and not bypassed.
- GetLayers gradient records use app-relative media paths; the absolute `heroVideo` is
  preferred, and rows with no absolute URL are marked `none` instead of published as a
  local path.
- 69 GetLayers gradients expose only JSON-LD metadata; their preview API is gated.
  They are indexed, with `video_status: "gated"`. Six more publish only an app-relative
  an app-relative preview; they are indexed as `none` rather than guessing a CDN URL.
- ThreeUI publishes interactive scenes, not per-item MP4 trailers. The MIT repo's
  own preview files are site-level, not item-level.
- CodeFronts and Lucian publish no video; their demos are code/live HTML.
- No sub-agent tool exists in this environment; the six sources were collected with
  independent parallel processes and merged by manifest.

## 7. Refresh 2026-12-26 — MotionSites and GetLayers

Both catalogues were read in full; media was only fetched for items that are new or changed.
Unchanged previews keep the size, duration and SHA-256 already recorded in `reports/video-review*.csv`.
No prompt or gated content was fetched.

| Source | Before | After | Why |
|---|---:|---:|---|
| MotionSites catalogue rows | 826 | 985 | 161 new rows (88 free, 73 paid), 2 rows gone (`look-circle`, `sea-ring`) |
| MotionSites free rows | 354 | 440 | 88 new free rows, no free flag changed |
| MotionSites free preview videos checked | 250 | 336 | 85 new free rows with a video, 1 existing row (`luxury-focus`) moved from a blocked Mux stream to an MP4 |
| GetLayers layer pages | 966 | 1,374 | 408 new public `/layer/` pages, none removed |
| GetLayers previews verified | 861 | 1,268 | 406 new pages with a preview, 5 existing pages now expose one, 4 existing pages (`quicksilver`, `serigraph`, `tombac`, `tress`) no longer do |
| GetLayers gated previews | 69 | 69 | unchanged |

Other changes in the same pass: MotionSites renamed 697 entries and changed the price field on 365
paid rows (metadata only); 697 GetLayers pages show a different like count and 9 existing pages changed
their preview link, so each of those 9 was downloaded and hashed again. The two blocked MotionSites
streams (`no-code-waitlist`, `visual-hero`) still return an error and were not bypassed. The 321
MotionSites prompt files and the GetLayers `manifest.json` / `items/` set were not touched.
