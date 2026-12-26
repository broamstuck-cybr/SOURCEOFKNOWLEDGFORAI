# INDEX

Auto-generated entry point for the archive. Last build: 2026-12-26.

| Folder | Items | What it is |
|---|---:|---|
| `sources/codefronts/` | 5,089 | MIT components/layouts/navigation/motion/snippets, one prompt per page |
| `sources/lucianlabs/` | 480 | MIT UI elements with runnable demos in 27 collections |
| `sources/motionsites/` | 440 free | Index + official links; 321 existing prompt files kept; media local-only |
| `sources/pinui/` | 52 | MIT registry items + code (41 components, 11 Blocx); clips local-only |
| `sources/threeui/` | 43 components | MIT Community source; 2,483 site routes (961 item pages) indexed |
| `sources/getlayers/` | 1,374 | Public layer index, 1,268 previews verified, 69 gradient previews gated |
| `sources/skills/` | 8 entries (4 copied skills, 4 link-only entries) | MIT agent skills (motionsites-web-builder, cinematic-scroll-websites, walk-in, lucian-uxui) plus 4 link-only entries |

**Public reference items: 7,478**
(MotionSites-only prompt files already in the tree: 321.)

## Start here

- [`docs/collection-v2.md`](docs/collection-v2.md) — what was collected, the video rule and the limits.
- [`docs/github-source-audit.md`](docs/github-source-audit.md) — three GitHub passes per site.
- [`NOTICE.md`](NOTICE.md) — licences and the local-only boundary.
- [`reports/video-review.csv`](reports/video-review.csv) — every video row, with status.
- [`reports/SOURCEOFKNOWLEDGFORAI-stats.xlsx`](reports/SOURCEOFKNOWLEDGFORAI-stats.xlsx) — statistics + chart.

## Highest-value picks

| Pattern | File | Why |
|---|---|---|
| Liquid glass button | `sources/lucianlabs/prompts/buttons/001-liquid-glass-button.md` | magnetic glass button with loading/success states |
| Sling slider | `sources/pinui/code/sling-slider/components/pinui/SlingSlider.tsx` | spring physics + slingshot interaction |
| Kage landing page | `sources/threeui/components/kage-landing-page/public/landing-pages/kage.html` | full WebGL night-walk scene |
| Course skill learning card | `sources/codefronts/components/css-3d-tilt-hover-cards/course-skill-learning-card.md` | 3D tilt card where progress is the hero |
| MotionSites free hero | `sources/motionsites/index.json` | official link + verified video kind |

## How to search without loading everything

```bash
# prompts: filter title/category/tags across MIT sources
for f in sources/lucianlabs/manifest.json sources/codefronts/manifest.json; do
  jq -r --arg q "dashboard" '.[] | select((.title + " " + (.category // "") + " " + ((.tags // []) | join(" "))) | test($q; "i")) | [.title, .prompt_path // .path] | @tsv' "$f"
done

# links: filter the two link-only indexes
jq -r '.[] | select(.is_free) | select((.title + " " + .category) | test("hero"; "i")) | [.id, .video_kind, .official_url] | @tsv' sources/motionsites/index.json
jq -r '.[] | select(.video_status == "ok") | [.id, .tier, .video_url] | @tsv' sources/getlayers/index.json
```

## License

Each file keeps its origin and licence. See [`NOTICE.md`](NOTICE.md). Media for
MotionSites, GetLayers and PinUI demo recordings is local-only and not published.
