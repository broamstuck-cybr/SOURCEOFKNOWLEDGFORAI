#!/usr/bin/env python3
"""Build reports/video-review.csv and reports/SOURCEOFKNOWLEDGFORAI-stats.xlsx."""

from __future__ import annotations

import csv
import hashlib
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"
LOCAL = ROOT / "_local_archive"


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else []


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def human_mb(path: Path) -> float:
    if not path.exists():
        return 0.0
    return round(sum(p.stat().st_size for p in path.rglob("*") if p.is_file()) / 1e6, 1)


def build_video_rows() -> list[dict]:
    rows: list[dict] = []
    pinui = load(ROOT / "sources" / "pinui" / "catalog.json")
    for item in pinui:
        clip = item.get("local_clip")
        if clip:
            path = ROOT / clip
            rows.append(
                {
                    "source": "pinui",
                    "id": item["id"],
                    "title": item["name"],
                    "kind": "mp4",
                    "status": "local_only_license_excluded",
                    "bytes": path.stat().st_size,
                    "duration": "",
                    "url": item.get("clip_url") or "",
                    "notes": "Pin UI Terms exclude demo recordings from MIT; not published",
                }
            )
        else:
            rows.append(
                {
                    "source": "pinui",
                    "id": item["id"],
                    "title": item["name"],
                    "kind": "none",
                    "status": "no_video",
                    "bytes": "",
                    "duration": "",
                    "url": "",
                    "notes": "Blocx block has a live demo and poster, no recording",
                }
            )

    ms = LOCAL / "motionsites" / "review.json"
    for item in load(ms):
        rows.append(
            {
                "source": "motionsites",
                "id": item.get("id"),
                "title": item.get("title"),
                "kind": item.get("classified_as"),
                "status": item.get("status"),
                "bytes": item.get("bytes", ""),
                "duration": item.get("duration", ""),
                "url": item.get("declared_video_url") or "",
                "notes": item.get("error", ""),
            }
        )

    gl_csv = REPORTS / "video-review-getlayers.csv"
    if gl_csv.exists():
        with gl_csv.open(encoding="utf-8", newline="") as handle:
            for item in csv.DictReader(handle):
                rows.append(
                    {
                        "source": "getlayers",
                        "id": item.get("id"),
                        "title": item.get("title"),
                        "kind": "mp4" if item.get("video_url") else "none",
                        "status": item.get("video_status"),
                        "bytes": item.get("bytes", ""),
                        "duration": item.get("duration", ""),
                        "url": item.get("video_url", ""),
                        "notes": item.get("error", "") or ("video gated" if item.get("video_status") == "gated" else ""),
                    }
                )

    for item in load(ROOT / "sources" / "threeui" / "manifest.json"):
        rows.append(
            {
                "source": "threeui",
                "id": item["id"],
                "title": item["id"].replace("-", " ").title(),
                "kind": "none",
                "status": "no_published_video",
                "bytes": "",
                "duration": "",
                "url": item["url"],
                "notes": "Community demo is interactive HTML/WebGL; catalogue previews are not MIT",
            }
        )
    return rows


def build_excel(rows: list[dict]) -> None:
    import sys

    sys.path.insert(0, str(ROOT / ".work" / "pylibs"))
    from openpyxl import Workbook
    from openpyxl.chart import BarChart, Reference
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter

    codefronts = load(ROOT / "sources" / "codefronts" / "manifest.json")
    lucian = load(ROOT / "sources" / "lucianlabs" / "manifest.json")
    pinui = load(ROOT / "sources" / "pinui" / "catalog.json")
    threeui = load(ROOT / "sources" / "threeui" / "manifest.json")
    threeui_routes = load(ROOT / "sources" / "threeui" / "catalog.json")
    ms_index = load(ROOT / "sources" / "motionsites" / "index.json")
    gl_index = load(ROOT / "sources" / "getlayers" / "index.json")

    by_source: dict[str, list[dict]] = {}
    for row in rows:
        by_source.setdefault(row["source"], []).append(row)

    def vcount(source: str, ok: set[str]) -> int:
        return sum(1 for row in by_source.get(source, []) if row["status"] in ok)

    summary = [
        {
            "source": "CodeFronts",
            "items": len(codefronts),
            "files": len(codefronts),
            "videos": 0,
            "images": 0,
            "local_mb": 0,
            "public": "yes",
            "license": "MIT per page",
        },
        {
            "source": "LucianLabs",
            "items": len(lucian),
            "files": len(lucian) * 2,
            "videos": 0,
            "images": 0,
            "local_mb": 0,
            "public": "yes",
            "license": "MIT (Seokwoooo)",
        },
        {
            "source": "MotionSites",
            "items": sum(1 for row in ms_index if row.get("is_free")),
            "files": len(load(ROOT / "sources" / "motionsites" / "manifest.json")),
            "videos": vcount("motionsites", {"video_ok"}),
            "images": sum(1 for row in by_source.get("motionsites", []) if row["status"] == "image_not_video"),
            "local_mb": human_mb(LOCAL / "motionsites"),
            "public": "index only",
            "license": "© MotionSites; media local-only",
        },
        {
            "source": "PinUI",
            "items": len(pinui),
            "files": sum(len(row["code_files"]) for row in pinui),
            "videos": vcount("pinui", {"local_only_license_excluded"}),
            "images": 0,
            "local_mb": human_mb(LOCAL / "pinui"),
            "public": "code yes; media no",
            "license": "MIT code; recordings excluded",
        },
        {
            "source": "ThreeUI",
            "items": len(threeui),
            "files": sum(len(row["files"]) for row in threeui),
            "videos": 0,
            "images": 0,
            "local_mb": 0,
            "public": "yes",
            "license": "MIT Community",
        },
        {
            "source": "GetLayers",
            "items": len(gl_index),
            "files": len(gl_index),
            "videos": vcount("getlayers", {"ok"}),
            "images": len(gl_index),
            "local_mb": human_mb(LOCAL / "getlayers"),
            "public": "index only",
            "license": "© GetLayers; media local-only",
        },
    ]

    wb = Workbook()
    ws = wb.active
    ws.title = "Summary"
    headers = ["Source", "Items", "Prompt/code files", "Videos verified", "Images", "Local media MB", "Public tree", "License"]
    ws.append(headers)
    for row in summary:
        ws.append([row["source"], row["items"], row["files"], row["videos"], row["images"], row["local_mb"], row["public"], row["license"]])
    total_row = [
        "TOTAL",
        sum(row["items"] for row in summary),
        sum(row["files"] for row in summary),
        sum(row["videos"] for row in summary),
        sum(row["images"] for row in summary),
        round(sum(row["local_mb"] for row in summary), 1),
        "",
        "",
    ]
    ws.append(total_row)

    head_fill = PatternFill("solid", fgColor="1F2937")
    for cell in ws[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = head_fill
        cell.alignment = Alignment(vertical="center")
    for cell in ws[ws.max_row]:
        cell.font = Font(bold=True)
    widths = [16, 10, 20, 16, 10, 16, 20, 38]
    for index, width in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(index)].width = width
    ws.freeze_panes = "A2"

    chart = BarChart()
    chart.type = "col"
    chart.style = 10
    chart.title = "Collected items and verified videos by source"
    chart.y_axis.title = "Count"
    chart.x_axis.title = "Source"
    data = Reference(ws, min_col=2, max_col=4, min_row=1, max_row=1 + len(summary))
    cats = Reference(ws, min_col=1, min_row=2, max_row=1 + len(summary))
    chart.add_data(data, titles_from_data=True)
    chart.set_categories(cats)
    chart.height = 9
    chart.width = 20
    ws.add_chart(chart, "J2")

    audit = wb.create_sheet("VideoAudit")
    audit_headers = ["Source", "ID", "Title", "Kind", "Status", "Bytes", "Duration", "URL", "Notes"]
    audit.append(audit_headers)
    for row in rows:
        audit.append([row["source"], row["id"], row["title"], row["kind"], row["status"], row["bytes"], row["duration"], row["url"], row["notes"]])
    for cell in audit[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = head_fill
    for index, width in enumerate([14, 30, 34, 8, 30, 12, 10, 60, 50], 1):
        audit.column_dimensions[get_column_letter(index)].width = width
    audit.freeze_panes = "A2"
    audit.auto_filter.ref = audit.dimensions

    sources = wb.create_sheet("Sources")
    sources.append(["Source", "URL", "Collected", "Public payload", "Local-only", "License / note"])
    source_rows = [
        ("CodeFronts", "https://codefronts.com/", "5,089 item pages, manifest == sitemap", "Prompts + code", "none", "MIT per page"),
        ("LucianLabs", "https://lucianlabs.dev/en/uxui-prompt/", "480/480 official API items", "Prompts + demos", "none", "MIT (c) 2026 Seokwoooo"),
        ("MotionSites", "https://motionsites.ai/", "985 catalogue / 440 free", "Index + links", "prompts + media", "© MotionSites; 2 DMCA notices"),
        ("PinUI", "https://www.pinui.xyz/", "42/42 registry items", "Code + metadata", "clips + posters", "MIT code; recordings excluded"),
        ("ThreeUI", "https://threeui.com/", "43 Community components / 2,483 routes", "Full code", "none", "MIT Community"),
        ("GetLayers", "https://www.getlayers.ai/", "1374/1374 layer routes", "Index + links", "previews", "© GetLayers; prompts gated"),
    ]
    for row in source_rows:
        sources.append(list(row))
    for cell in sources[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = head_fill
    for index, width in enumerate([14, 42, 36, 24, 24, 50], 1):
        sources.column_dimensions[get_column_letter(index)].width = width

    method = wb.create_sheet("Method")
    method_rows = [
        ["Field", "Value"],
        ["Build date", date.today().isoformat()],
        ["Video rule", "Only .mp4/.webm/.mov/.m4v count as video; .m3u8 is HLS; .webp/.gif/.png/.jpg are images"],
        ["Bug fixed", "55 free MotionSites rows were .webp and 3 were .gif; these were previously reported as videos"],
        ["GetLayers rule", "Parse the page's own item by slug, never the related libraryPreviews cards"],
        ["Signature", "SHA-256 per downloaded file plus ffprobe duration for video"],
        ["Local only", "_local_archive/ is git-ignored; the public tree carries indexes and links"],
        ["Video failures", "2 MotionSites Mux HLS URLs return 403 (protected); recorded, not bypassed"],
        ["GetLayers gated", "69 gradient pages expose JSON-LD only; indexed with video_status=gated"],
    ]
    for row in method_rows:
        method.append(row)
    for cell in method[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = head_fill
    method.column_dimensions["A"].width = 22
    method.column_dimensions["B"].width = 120

    REPORTS.mkdir(exist_ok=True)
    target = REPORTS / "SOURCEOFKNOWLEDGFORAI-stats.xlsx"
    wb.save(target)
    print("wrote", target, "summary rows", len(summary), "audit rows", len(rows))


def main() -> int:
    rows = build_video_rows()
    REPORTS.mkdir(exist_ok=True)
    with (REPORTS / "video-review.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["source", "id", "title", "kind", "status", "bytes", "duration", "url", "notes"])
        writer.writeheader()
        writer.writerows(rows)
    build_excel(rows)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
