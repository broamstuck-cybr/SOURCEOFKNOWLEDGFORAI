# MotionSites — free-item index (corrected video mapping)

Source: <https://motionsites.ai/> · Public data: `prompts_public` + `get-prompt`

This folder previously treated `video_preview_url` as "a video" without checking
the file. In the live data 55 free rows point at **.webp** and 3 at **.gif**. Those
are images. Writing them to a video manifest is exactly the mismatch that made the
old report wrong.

## Current files

| What | Where |
|---|---|
| 985 public catalogue rows with official links | [`index.json`](index.json) |
| Video/image classification per row | `index.json` → `video_kind` |
| Free prompts (existing collection, unchanged) | [`prompts/`](prompts/) |
| Media + refreshed free prompts (local only) | `_local_archive/motionsites/` |
| Audit of every free row | `reports/video-review-motionsites.csv` |

## Classification rule

- `.mp4`, `.webm`, `.mov`, `.m4v` → `video`
- `.m3u8` → `hls` (recorded to MP4 with ffmpeg)
- `.webp`, `.gif`, `.png`, `.jpg` → `image`, never counted as a video
- anything else → `other`, reported, not silently accepted

## Rights

MotionSites' own skill licence says prompts and media are © MotionSites and "may
not resell or redistribute them as a prompt or media collection". GitHub's DMCA
repository also contains two notices against mirrors of this library (May and
September 2026). Newly downloaded media and refreshed free prompts are therefore
kept under `_local_archive/motionsites/` and are not added to the public tree. The
earlier 321 prompt files remain untouched, as requested; they carry the same risk.

## Known limits on 2026-12-26

- 121 free items are listed in `index.json` without a prompt file; no prompt files were fetched for them.
- The 2 rows marked `upstream_status: "removed"` (`look-circle`, `sea-ring`) are no longer listed upstream and are kept with their prompt files.
- One newer free item (`window-walk-in-tower`) appeared after collection and is not in `index.json` yet.
