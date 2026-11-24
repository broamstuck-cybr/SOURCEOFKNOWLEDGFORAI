#!/usr/bin/env python3
"""MotionSites: correct the video mapping, keep restricted media local only.

Public index: sources/motionsites/index.json (metadata + official links, no prompt text,
no copied media). Local archive: _local_archive/motionsites/ (free prompts and media).

The site's `video_preview_url` column is not always a video: at the time of writing
55 of 312 free rows are .webp and 3 are .gif. Those are classified as images and are
never written into the video folder, which is what produced the earlier bad report.
"""

from __future__ import annotations

import asyncio
import hashlib
import json
import re
import subprocess
import time
from pathlib import Path
from urllib.parse import urlparse

import httpx

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "sources" / "motionsites"
LOCAL = ROOT / "_local_archive" / "motionsites"
REPORTS = ROOT / "reports"
SB = "https://mjofeydconwqhnyyylsd.supabase.co"
KEY = "sb_publishable_m58T-CGj4u5RoaWo2-1ILw_meZ7yjDk"
HEADERS = {"apikey": KEY, "Authorization": f"Bearer {KEY}"}
UA = "SOURCEOFKNOWLEDGFORAI/2.0 (free-item study archive)"

VIDEO_EXT = {".mp4", ".webm", ".mov", ".m4v"}
IMAGE_EXT = {".webp", ".gif", ".png", ".jpg", ".jpeg", ".avif"}
HLS_EXT = {".m3u8"}


def classify(url: str | None) -> str:
    if not url:
        return "none"
    path = urlparse(url).path.lower()
    suffix = Path(path).suffix
    if suffix in VIDEO_EXT:
        return "video"
    if suffix in HLS_EXT:
        return "hls"
    if suffix in IMAGE_EXT:
        return "image"
    return "other"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def probe_duration(path: Path) -> float | None:
    try:
        result = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(path)],
            capture_output=True,
            text=True,
            timeout=30,
        )
        return round(float(result.stdout.strip()), 3) if result.stdout.strip() else None
    except (ValueError, subprocess.SubprocessError):
        return None


async def fetch_catalog(client: httpx.AsyncClient) -> list[dict]:
    for attempt in range(5):
        try:
            response = await client.get(
                f"{SB}/rest/v1/prompts_public",
                params={"select": "*", "order": "sort_order.asc", "limit": "2000"},
                headers=HEADERS,
            )
            response.raise_for_status()
            return response.json()
        except (httpx.TimeoutException, httpx.TransportError) as error:
            if attempt == 4:
                raise
            print(f"  catalog retry {attempt + 1}: {type(error).__name__}", flush=True)
            await asyncio.sleep(3 + attempt * 2)
    return []


async def fetch_prompt(client: httpx.AsyncClient, prompt_id: str) -> str | None:
    response = await client.post(
        f"{SB}/functions/v1/get-prompt",
        json={"prompt_id": prompt_id},
        headers={**HEADERS, "Content-Type": "application/json"},
    )
    if response.status_code == 200:
        return (response.json() or {}).get("prompt_text")
    return None


async def download(client: httpx.AsyncClient, url: str, target: Path, sem: asyncio.Semaphore) -> dict:
    async with sem:
        for attempt in range(3):
            try:
                if urlparse(url).path.lower().endswith(".m3u8"):
                    target = target.with_suffix(".mp4")
                    result = subprocess.run(
                        ["ffmpeg", "-y", "-loglevel", "error", "-i", url, "-c", "copy", str(target)],
                        capture_output=True,
                        timeout=600,
                    )
                    if result.returncode != 0 or not target.exists():
                        raise RuntimeError(result.stderr.decode(errors="replace")[:200])
                else:
                    async with client.stream("GET", url) as response:
                        response.raise_for_status()
                        target.parent.mkdir(parents=True, exist_ok=True)
                        with target.open("wb") as handle:
                            async for chunk in response.aiter_bytes(1 << 16):
                                handle.write(chunk)
                return {
                    "path": str(target.relative_to(ROOT)),
                    "bytes": target.stat().st_size,
                    "sha256": sha256(target),
                    "duration": probe_duration(target),
                }
            except Exception as error:  # noqa: BLE001 - recorded per item
                if attempt == 2:
                    return {"error": f"{type(error).__name__}: {str(error)[:200]}"}
                await asyncio.sleep(2 + attempt * 2)
    return {"error": "unreachable"}


async def run(limit: int) -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    for path in (LOCAL / "videos", LOCAL / "posters", LOCAL / "prompts", REPORTS):
        path.mkdir(parents=True, exist_ok=True)
    started = time.time()
    sem = asyncio.Semaphore(4)
    review: list[dict] = []

    async with httpx.AsyncClient(timeout=120, follow_redirects=True, headers={"User-Agent": UA}) as client:
        catalog = await fetch_catalog(client)
        free = [item for item in catalog if item.get("is_free")]
        if limit:
            free = free[:limit]
        print(f"motionsites catalog={len(catalog)} free={len(free)}", flush=True)

        (OUT / "catalog.json").write_text(json.dumps(catalog, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

        async def work(item: dict) -> None:
            try:
                await work_inner(item)
            except Exception as error:  # noqa: BLE001 - one bad item must not kill the run
                review.append({"source": "motionsites", "id": item.get("id"), "status": "error", "error": f"{type(error).__name__}: {str(error)[:200]}"})

        async def work_inner(item: dict) -> None:
            ident = item["id"]
            video_url = item.get("video_preview_url")
            image_url = item.get("image_preview_url")
            video_kind = classify(video_url)
            image_kind = classify(image_url)
            row = {
                "source": "motionsites",
                "id": ident,
                "title": item.get("title"),
                "category": item.get("category"),
                "free": True,
                "declared_video_url": video_url,
                "classified_as": video_kind,
                "official_url": f"https://motionsites.ai/sections#{ident}",
                "status": "pending",
            }
            prompt_text = await fetch_prompt(client, ident)
            if prompt_text:
                prompt_file = LOCAL / "prompts" / f"{ident}.md"
                prompt_file.write_text(prompt_text.strip() + "\n", encoding="utf-8")
                row["prompt_chars"] = len(prompt_text)
            else:
                row["prompt_chars"] = 0
                row["prompt_error"] = "get-prompt did not return text"

            if video_kind in {"video", "hls"}:
                suffix = ".mp4" if video_kind == "hls" else Path(urlparse(video_url).path).suffix
                result = await download(client, video_url, LOCAL / "videos" / f"{ident}{suffix}", sem)
                if "error" in result:
                    row.update({"status": "video_failed", "error": result["error"]})
                else:
                    row.update({"status": "video_ok", **result})
            elif video_kind == "image":
                result = await download(client, video_url, LOCAL / "posters" / f"{ident}{Path(urlparse(video_url).path).suffix}", sem)
                row.update({"status": "image_not_video", **({"poster": result} if "error" not in result else {"error": result["error"]})})
            else:
                row["status"] = "no_video"

            if image_url and image_kind == "image":
                result = await download(client, image_url, LOCAL / "posters" / f"{ident}-cover{Path(urlparse(image_url).path).suffix}", sem)
                if "error" not in result:
                    row["cover"] = result
            review.append(row)

        await asyncio.gather(*(work(item) for item in free))

    review.sort(key=lambda row: row["id"])
    index = []
    for item in catalog:
        video_url = item.get("video_preview_url")
        image_url = item.get("image_preview_url")
        index.append(
            {
                "id": item["id"],
                "title": item.get("title"),
                "category": item.get("category"),
                "type": item.get("type"),
                "types": item.get("types"),
                "page_type": item.get("page_type"),
                "is_free": bool(item.get("is_free")),
                "has_assets": bool(item.get("has_assets")),
                "official_url": f"https://motionsites.ai/sections#{item['id']}",
                "video_preview_url": video_url,
                "video_kind": classify(video_url),
                "image_preview_url": image_url,
                "rights": "© MotionSites — link only; not redistributed by this repository",
            }
        )
    (OUT / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (REPORTS / "video-review-motionsites.csv").write_text(to_csv(review), encoding="utf-8")
    (LOCAL / "review.json").write_text(json.dumps(review, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    ok = sum(1 for row in review if row["status"] == "video_ok")
    failed = [row for row in review if row["status"] == "video_failed"]
    print(f"motionsites free={len(review)} videos={ok} failed={len(failed)} images={sum(1 for r in review if r['status']=='image_not_video')} elapsed={time.time()-started:.0f}s", flush=True)
    if failed:
        print("  failures:", [row["id"] for row in failed][:10], flush=True)
    return 0


def to_csv(rows: list[dict]) -> str:
    import csv
    import io

    buffer = io.StringIO()
    fields = [
        "source", "id", "title", "category", "free", "declared_video_url", "classified_as",
        "official_url", "status", "bytes", "duration", "sha256", "error",
    ]
    writer = csv.DictWriter(buffer, fieldnames=fields, extrasaction="ignore")
    writer.writeheader()
    for row in rows:
        writer.writerow(row)
    return buffer.getvalue()


if __name__ == "__main__":
    import sys

    raise SystemExit(asyncio.run(run(int(sys.argv[1]) if len(sys.argv) > 1 else 0)))
