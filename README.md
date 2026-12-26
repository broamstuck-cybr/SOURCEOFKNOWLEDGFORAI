# SOURCEOFKNOWLEDGFORAI

An agent-ready front-end knowledge base: **7,478 public reference records** from six design
libraries, normalised into prompts, code, metadata and verified demo-video links.

Built to be cloned by an AI coding agent (Arena, Claude Code, Codex, Cursor, OpenCode) so it can look up a
real pattern before writing UI code instead of inventing one.

![Liquid glass button](assets/previews/v2/lucian-liquid-glass-button.png)
![ThreeUI Kage landing page](assets/previews/v2/threeui-kage.png)

## What is inside

| Source | Items | What you get | Public media | License |
|---|---:|---|---|---|
| [`sources/codefronts/`](sources/codefronts/) | 5,089 | One AI prompt per component/page, full HTML/CSS/JS inside. Manifest matches the sitemap 1:1. | none published | MIT per page |
| [`sources/lucianlabs/`](sources/lucianlabs/) | 480 | Rebuilt from the official API: prompt + working code + 480 runnable HTML demos. | demos (MIT) | MIT (c) 2026 Seokwoooo |
| [`sources/pinui/`](sources/pinui/) | 52 | 41 components + 11 Blocx: official shadcn registry JSON and 152 extracted code files. | code only | MIT code; recordings excluded |
| [`sources/threeui/`](sources/threeui/) | 43 | Full MIT Community source (160 files) + 2,483-route site index. | code only | MIT Community |
| [`sources/motionsites/`](sources/motionsites/) | 440 free | Index of 985 rows with the official URL, video kind and free flag. 321 existing prompt files kept. | links only | © MotionSites |
| [`sources/getlayers/`](sources/getlayers/) | 1,374 | Every `/layer/` route, its own preview URL, tier and metadata. 1,268 previews verified. | links only | © GetLayers |

Plus `sources/skills/`: 8 entries (4 copied skills, 4 link-only entries); the copied ones come from MotionSites and Lucian (39 files incl. licences).

## Video correctness

The previous report called any `video_preview_url` a video. In the live MotionSites data
**55 free rows are `.webp` and 3 are `.gif`**. Those are images. The new rule is extension-first:

- `.mp4` / `.webm` / `.mov` / `.m4v` → video, downloaded and probed with ffprobe.
- `.m3u8` → HLS, recorded to MP4.
- `.webp` / `.gif` / `.png` / `.jpg` → image, never counted as video.
- GetLayers: only the requested slug's own record is read, never the related-card rail.

Every decision is in [`reports/video-review.csv`](reports/video-review.csv); the statistics workbook is
[`reports/SOURCEOFKNOWLEDGFORAI-stats.xlsx`](reports/SOURCEOFKNOWLEDGFORAI-stats.xlsx).

**1,604 preview videos verified** (336 MotionSites + 1,268 GetLayers) and **41 PinUI clips mapped**.
2 MotionSites Mux streams return 403; 69 GetLayers gradients are gated, 6 more expose only an app-relative preview and were not guessed. Both are marked, not bypassed.

## Local-only boundary

MotionSites media/free prompts, GetLayers previews and PinUI demo recordings are copyrighted and are
**not** in the public tree. They live in `_local_archive/` (about 1.3 GB) and are git-ignored. The public
repo carries metadata, links and MIT-licensed code only. Read [`NOTICE.md`](NOTICE.md) before reusing
anything. GitHub has two DMCA notices against MotionSites mirrors (`github/dmca`, 2026-05 and 2026-09).

## Quick start

```bash
git clone https://github.com/broamstuck-cybr/SOURCEOFKNOWLEDGFORAI.git
cd SOURCEOFKNOWLEDGFORAI
```

1. Read [`AGENT.md`](AGENT.md) — rules an agent must follow.
2. Browse [`INDEX.md`](INDEX.md) — counts, picks and search recipes.
3. Read [`docs/collection-v2.md`](docs/collection-v2.md) — method, video rule, limits.
4. Check [`docs/github-source-audit.md`](docs/github-source-audit.md) — three passes per site.

Minimal agent message:

```
Read AGENT.md in broamstuck-cybr/SOURCEOFKNOWLEDGFORAI.
Build <feature> using at most two references from sources/.
Keep licence headers, use design tokens, verify 390/768/1440 + reduced motion.
```

## Repository map

```text
.
├── AGENT.md                     # retrieval + build rules
├── INDEX.md                     # generated entry point
├── NOTICE.md                    # licences, local-only boundary, DMCA note
├── catalog.json                 # machine summary
├── sources/
│   ├── codefronts/              # 5,089 prompts
│   ├── lucianlabs/              # 480 prompts + 480 demos + tokens.css
│   ├── pinui/                   # registry/, code/, meta/, catalog.json
│   ├── threeui/                 # components/, catalog.json, licences
│   ├── motionsites/             # index.json + existing prompts/
│   ├── getlayers/               # index.json
│   └── skills/                  # MIT agent skills
├── reports/                     # video audit CSV + Excel with chart
├── docs/                        # method, audit, recipes, setup
├── scripts/                     # collectors, index builder, verifier, report
└── assets/previews/v2/          # MIT-source screenshots
```

## Refresh

```bash
python3 scripts/collect_pinui.py
python3 scripts/collect_threeui.py
python3 scripts/collect_lucian_official.py
python3 scripts/collect_motionsites_v2.py
python3 scripts/collect_getlayers.py
python3 scripts/build_index.py
python3 scripts/build_report.py
python3 scripts/verify.py
```

`verify.py` checks counts, files, SHA-256 hashes, video classification and that no restricted media
leaked into the public tree.

## Scope and honesty

- This is a **learning reference**. Adapt patterns; do not ship demo copy or third-party assets.
- Demo recordings from PinUI, MotionSites and GetLayers remain their owners' property.
- The archive is a snapshot; sites change, so re-run the collectors when a link is stale.
- If you own content here and want it removed, open an issue.

## Tóm tắt tiếng Việt

Kho tham chiếu front-end cho AI agent: 7.478 bản ghi công khai từ 6 nguồn. CodeFronts 5.089 prompt;
LucianLabs 480 prompt + 480 demo chạy được; PinUI 52 registry MIT + 152 file code; ThreeUI 43 component
MIT đầy đủ; MotionSites 440 item free (giữ 321 prompt cũ) + 336 video xác minh; GetLayers 1.374 route +
1.268 preview xác minh. Video được phân loại theo đuôi file nên không còn ghi nhận webp/gif là video.
Media của MotionSites, GetLayers và clip PinUI chỉ nằm local, không push public. Đọc `AGENT.md` trước,
tra `manifest.json`/`index.json`, mở tối đa 2–3 file rồi mới code.

## License

Archive structure, docs and scripts: MIT. Third-party content keeps its original license and attribution —
see [`NOTICE.md`](NOTICE.md).
