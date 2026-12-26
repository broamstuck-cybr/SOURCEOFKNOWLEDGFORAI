#!/usr/bin/env python3
"""Build INDEX.md and catalog.json from the six collection manifests."""

from __future__ import annotations

import json
import time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "sources"


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else []


def main() -> int:
    codefronts = load(SOURCES / "codefronts" / "manifest.json")
    lucian = load(SOURCES / "lucianlabs" / "manifest.json")
    motionsites = load(SOURCES / "motionsites" / "index.json")
    motionsites_prompts = load(SOURCES / "motionsites" / "manifest.json")
    pinui = load(SOURCES / "pinui" / "catalog.json")
    threeui = load(SOURCES / "threeui" / "manifest.json")
    threeui_routes = load(SOURCES / "threeui" / "catalog.json")
    getlayers = load(SOURCES / "getlayers" / "index.json")
    skills = load(SOURCES / "skills" / "manifest.json")
    copied = [row for row in skills if row.get("path") and str(row["path"]).startswith("sources/skills/")]

    ms_free = sum(1 for row in motionsites if row.get("is_free"))
    gl_video = sum(1 for row in getlayers if row.get("video_status") == "ok")
    gl_gated = sum(1 for row in getlayers if row.get("video_status") == "gated")
    lucian_collections = Counter(row["collection"] for row in lucian)

    rows = [
        ("`sources/codefronts/`", f"{len(codefronts):,}", "MIT components/layouts/navigation/motion/snippets, one prompt per page"),
        ("`sources/lucianlabs/`", f"{len(lucian):,}", f"MIT UI elements with runnable demos in {len(lucian_collections)} collections"),
        ("`sources/motionsites/`", f"{ms_free:,} free", "Index + official links; 321 existing prompt files kept; media local-only"),
        ("`sources/pinui/`", f"{len(pinui):,}", "MIT registry items + code (41 components, 11 Blocx); clips local-only"),
        ("`sources/threeui/`", f"{len(threeui):,} components", f"MIT Community source; {len(threeui_routes):,} site routes indexed"),
        ("`sources/getlayers/`", f"{len(getlayers):,}", f"Public layer index, {gl_video:,} previews verified, {gl_gated} gradient previews gated"),
        ("`sources/skills/`", f"{len(copied)} skills", f"MIT agent skills ({', '.join(row['id'] for row in copied)})"),
    ]

    table = ["| Folder | Items | What it is |", "|---|---:|---|"]
    table += [f"| {a} | {b} | {c} |" for a, b, c in rows]

    index = f"""# INDEX

Auto-generated entry point for the archive. Last build: {time.strftime('%Y-%m-%d')}.

{"\n".join(table)}

**Public reference items: {len(codefronts) + len(lucian) + len(pinui) + len(threeui) + len(getlayers) + ms_free:,}**
(MotionSites-only prompt files already in the tree: {len(motionsites_prompts)}.)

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
"""
    (ROOT / "INDEX.md").write_text(index, encoding="utf-8")

    summary = {
        "generated": time.strftime("%Y-%m-%d"),
        "totals": {
            "codefronts": len(codefronts),
            "lucianlabs": len(lucian),
            "motionsites_free": ms_free,
            "motionsites_prompt_files": len(motionsites_prompts),
            "pinui": len(pinui),
            "threeui_components": len(threeui),
            "threeui_routes": len(threeui_routes),
            "getlayers": len(getlayers),
            "getlayers_videos_verified": gl_video,
            "getlayers_videos_gated": gl_gated,
        },
        "sources": {
            "codefronts": {"manifest": "sources/codefronts/manifest.json"},
            "lucianlabs": {"manifest": "sources/lucianlabs/manifest.json"},
            "motionsites": {"index": "sources/motionsites/index.json", "manifest": "sources/motionsites/manifest.json"},
            "pinui": {"catalog": "sources/pinui/catalog.json"},
            "threeui": {"manifest": "sources/threeui/manifest.json", "catalog": "sources/threeui/catalog.json"},
            "getlayers": {"index": "sources/getlayers/index.json"},
        },
    }
    (ROOT / "catalog.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("index built:", json.dumps(summary["totals"], ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
