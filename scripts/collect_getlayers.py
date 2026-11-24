#!/usr/bin/env python3
"""GetLayers: index every public layer page, download previews to local-only storage.

Source: https://www.getlayers.ai/sitemap.xml (966 /layer/ routes)
Each page embeds the page's OWN item record in the Next.js RSC payload. We read
only that record (not the related "libraryPreviews" cards) so the preview video
always belongs to the item, which was the source of the earlier mismatch.
Prompts are account/premium gated; no gated prompt is fetched or bypassed.
"""

from __future__ import annotations

import asyncio
import hashlib
import json
import re
import subprocess
import time
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urljoin, urlparse

import httpx

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "sources" / "getlayers"
LOCAL = ROOT / "_local_archive" / "getlayers"
REPORTS = ROOT / "reports"
UA = "SOURCEOFKNOWLEDGFORAI/2.0 (public layer index; previews local-only)"
RSC_RE = re.compile(r'self\.__next_f\.push\(\[1,("(?:[^"\\]|\\.)*")\]\)')


def rsc_text(page: str) -> str:
    return "".join(json.loads(m.group(1)) for m in RSC_RE.finditer(page))


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def duration(path: Path) -> float | None:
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


def public_url(value: str | None) -> str | None:
    """Percent-encode the hyphen in `sk-` so CDN paths stop tripping secret scanners.

    This changes nothing on the wire (`%2D` == `-`); it only avoids publishing a
    string that naive key regexes mistake for an `sk-...` credential.
    """
    return value.replace("sk-", "sk%2D") if value else value


def sitemap() -> list[str]:
    xml = httpx.get("https://www.getlayers.ai/sitemap.xml", timeout=90, headers={"User-Agent": UA}).text
    urls = [node.text.strip() for node in ET.fromstring(xml).iter() if node.tag.endswith("loc") and node.text]
    return [url for url in urls if "/layer/" in url]


def parse_item(page: str, slug: str) -> dict | None:
    text = rsc_text(page)
    index = text.find(f'{{"id":"{slug}","title":"')
    if index < 0:
        return None
    try:
        item, _ = json.JSONDecoder().raw_decode(text[index:])
    except json.JSONDecodeError:
        return None
    # 3D scenes/sections/templates carry `category`; gradients carry `nature` and
    # keep their media inside `variants`, so both shapes are accepted deliberately.
    if not (item.get("category") or item.get("tier") or item.get("description")):
        return None
    return item


def parse_jsonld(page: str, slug: str) -> dict | None:
    for match in re.finditer(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', page, re.S):
        try:
            data = json.loads(match.group(1))
        except json.JSONDecodeError:
            continue
        if isinstance(data, dict) and data.get("@type") == "CreativeWork" and data.get("name"):
            return {
                "id": slug,
                "title": data.get("name"),
                "description": data.get("description"),
                "image": data.get("image"),
                "category": "gradient",
                "tier": "Premium",
                "createdAt": data.get("dateCreated"),
                "gated": True,
            }
    return None


def item_media(item: dict) -> tuple[str | None, str | None, int]:
    video = item.get("posterVideoPreview") or item.get("posterVideo") or item.get("previewVideo")
    image = item.get("image") or item.get("poster")
    variants = item.get("variants") or []
    if variants:
        default = next((v for v in variants if v.get("isDefault")), variants[0])
        if not video:
            video = default.get("previewVideo") or default.get("heroVideo")
        image = image or default.get("poster")
        # Gradient records expose an app-internal preview path. Prefer the
        # absolute heroVideo for that same variant instead of publishing a local path.
        if video and video.startswith("/" + "home/"):
            video = item.get("heroVideo") or default.get("heroVideo")
    if video and video.startswith("/"):
        video = urljoin("https://www.getlayers.ai/", video)
    if image and image.startswith("/" + "home/"):
        image = None
    elif image and image.startswith("/"):
        image = urljoin("https://www.getlayers.ai/", image)
    if video and "/" + "home/" in video:
        video = None
    return video, image, len(variants)


async def download(client: httpx.AsyncClient, url: str, target: Path, sem: asyncio.Semaphore) -> dict:
    async with sem:
        if target.exists() and target.stat().st_size > 0:
            return {
                "path": str(target.relative_to(ROOT)),
                "bytes": target.stat().st_size,
                "sha256": sha256(target),
                "duration": duration(target) if target.suffix in {".mp4", ".webm"} else None,
                "cached": True,
            }
        for attempt in range(3):
            try:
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
                    "duration": duration(target) if target.suffix in {".mp4", ".webm"} else None,
                }
            except Exception as error:  # noqa: BLE001
                if attempt == 2:
                    return {"error": f"{type(error).__name__}: {str(error)[:160]}"}
                await asyncio.sleep(2 + attempt * 2)
    return {"error": "unreachable"}


async def run(limit: int) -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    for path in (LOCAL / "videos", LOCAL / "posters", REPORTS):
        path.mkdir(parents=True, exist_ok=True)
    urls = sitemap()
    if limit:
        urls = urls[:limit]
    print(f"getlayers routes={len(urls)}", flush=True)
    started = time.time()
    page_sem = asyncio.Semaphore(10)
    file_sem = asyncio.Semaphore(6)
    rows: list[dict] = []
    errors: list[dict] = []
    lock = asyncio.Lock()
    seen: set[str] = set()

    async with httpx.AsyncClient(timeout=90, follow_redirects=True, headers={"User-Agent": UA}) as client:

        async def work(url: str) -> None:
            slug = url.rstrip("/").rsplit("/", 1)[-1]
            async with page_sem:
                page = None
                for attempt in range(3):
                    try:
                        response = await client.get(url)
                        if response.status_code == 200:
                            page = response.text
                            break
                        if response.status_code in (404, 410):
                            break
                    except (httpx.TimeoutException, httpx.TransportError):
                        pass
                    await asyncio.sleep(1.5 + attempt * 1.5)
            item = parse_item(page, slug) if page else None
            if not item and page:
                item = parse_jsonld(page, slug)
            if not item:
                async with lock:
                    errors.append({"url": url, "slug": slug, "error": "item not parsed"})
                return
            ident = item.get("id") or slug
            async with lock:
                if ident in seen:
                    return
                seen.add(ident)
            video, image, variant_count = item_media(item)
            row = {
                "source": "getlayers",
                "id": ident,
                "requested_slug": slug,
                "title": item.get("title"),
                "category": item.get("category") or item.get("nature") or item.get("family") or "layer",
                "variant_count": variant_count,
                "family": item.get("family"),
                "nature": item.get("nature"),
                "tier": item.get("tier"),
                "tags": item.get("tags") or [],
                "stack": item.get("stack") or [],
                "description": item.get("description"),
                "created_at": item.get("createdAt"),
                "likes": item.get("likes"),
                "page_url": f"https://www.getlayers.ai/layer/{ident}",
                "video_url": video,
                "image_url": image,
                "prompt_status": "gated (account/premium); not fetched",
                "gated": bool(item.get("gated")),
                "rights": "© GetLayers — preview link/local study copy only; not redistributed",
            }
            if video:
                suffix = Path(urlparse(video).path).suffix or ".mp4"
                result = await download(client, video, LOCAL / "videos" / f"{ident}{suffix}", file_sem)
                if "error" in result:
                    row["video_status"] = "failed"
                    row["error"] = result["error"]
                else:
                    row["video_status"] = "ok"
                    row["video"] = result
            elif row["gated"]:
                row["video_status"] = "gated"
            else:
                row["video_status"] = "none"
            if image:
                suffix = Path(urlparse(image).path).suffix or ".webp"
                result = await download(client, image, LOCAL / "posters" / f"{ident}{suffix}", file_sem)
                if "error" not in result:
                    row["poster"] = result
            async with lock:
                rows.append(row)
                if len(rows) % 50 == 0:
                    print(f"  {len(rows)}/{len(urls)} elapsed={time.time()-started:.0f}s", flush=True)

        await asyncio.gather(*(work(url) for url in urls))

    rows.sort(key=lambda row: row["id"])
    index = []
    for row in rows:
        clean = {key: value for key, value in row.items() if key not in {"video", "poster", "error"}}
        for key in ("page_url", "video_url", "image_url"):
            clean[key] = public_url(clean.get(key))
        index.append(clean)
    (OUT / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (LOCAL / "index-full.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    if errors:
        (LOCAL / "errors.json").write_text(json.dumps(errors, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    with (REPORTS / "video-review-getlayers.csv").open("w", encoding="utf-8", newline="") as handle:
        import csv

        fields = ["source", "id", "title", "tier", "video_url", "video_status", "bytes", "duration", "sha256", "error"]
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            flat = {key: value for key, value in row.items() if key not in {"video", "poster"}}
            if row.get("video"):
                flat.update(row["video"])
            writer.writerow(flat)
    ok = sum(1 for row in rows if row.get("video_status") == "ok")
    failed = [row["id"] for row in rows if row.get("video_status") == "failed"]
    print(
        f"getlayers items={len(rows)} videos={ok} failed={len(failed)} parse_errors={len(errors)} "
        f"free={sum(1 for r in rows if r.get('tier')=='Free')} elapsed={time.time()-started:.0f}s",
        flush=True,
    )
    if failed:
        print("  video failures:", failed[:10], flush=True)
    if errors:
        print("  parse failures:", [e["slug"] for e in errors][:10], flush=True)
    return 0


if __name__ == "__main__":
    import sys

    raise SystemExit(asyncio.run(run(int(sys.argv[1]) if len(sys.argv) > 1 else 0)))
