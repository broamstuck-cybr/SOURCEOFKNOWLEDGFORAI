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

## 2. Inventory before this refresh (2026-11-24)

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

`verify.py` requires: CodeFronts 5,089; Lucian 480; MotionSites 985 rows / 440 free;
ThreeUI 43 with matching hashes; GetLayers 1,374 unique routes.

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

## 7. Refresh 2026-12-26 — all six sources

Every public catalogue was read again in full. Only free or openly licensed material was added;
no paid MotionSites prompt and no gated GetLayers preview was fetched.

| Source | Before (2026-11-24) | After (2026-12-26) | What changed |
|---|---:|---:|---|
| CodeFronts | 5,047 items | 5,089 items | 42 new component pages (22 gradient buttons, 20 profile cards); none removed. Manifest and sitemap match 1:1. |
| LucianLabs | 480 items | 480 items | Nothing changed: upstream commit `8749838` (2026-11-23) still matches the archive file for file. |
| MotionSites | 826 rows, 354 free, 250 videos checked | 985 rows, 440 free, 336 videos checked | 161 new rows (88 free, 73 paid); `look-circle` and `sea-ring` are gone. The 321 free prompt files were left untouched. |
| Pin UI | 42 items (31 + 11 Blocx), 98 code files | 52 items (41 + 11 Blocx), 152 code files | Ten new components, each with its registry item and code. Nothing removed. |
| ThreeUI | 43 components, 2,470 routes | 43 components, 2,483 routes | Same 43 MIT files with the same hashes; 13 new site routes, stored as links only. |
| GetLayers | 966 routes, 861 previews verified, 69 gated | 1,374 routes, 1,268 previews verified, 69 gated | 408 new public `/layer/` pages; none removed. |
| Skills | 6 entries, 2 copied | 8 entries, 4 copied | MotionSites Web Builder got a newer `SKILL.md` and `LICENSE`; `cinematic-scroll-websites` and `walk-in` were added. |

Public reference records: 6,932 before, 7,478 after (CodeFronts + LucianLabs + MotionSites free
rows + Pin UI + ThreeUI components + GetLayers routes).

Also in this refresh:

- `scripts/collect_motionsites_v2.py` and `scripts/fetch_motionsites.py` no longer hold a key.
  The MotionSites publishable key is read when the script runs, from `MOTIONSITES_PUBLISHABLE_KEY`
  or from the live site, through the new `scripts/motionsites_key.py`.
- Local home paths in the docs and scripts were replaced by repository-relative links.
- `scripts/build_source_indexes.py` now builds the LucianLabs (480), ThreeUI (961 item pages) and
  GetLayers (1,374 routes) `INDEX.md` files from the data files that hold those sets. Run it for one
  source with `python3 scripts/build_source_indexes.py <source>`. The Pin UI and MotionSites
  `INDEX.md` files already matched their data. The root `INDEX.md` and `catalog.json` are rebuilt by
  `scripts/build_index.py`.

Known limits on this date:

- 121 free MotionSites items are listed without a prompt file, because prompt files were not fetched for them.
- 2 MotionSites prompt files (`look-circle`, `sea-ring`) belong to items no longer listed upstream and are kept.
- One newer free MotionSites item (`window-walk-in-tower`) appeared after collection and is not yet in the index.
- The GetLayers manifest has a prompt file for only 2 rows (`flow-wave`, `soda`); the other 890 rows have no prompt file.
