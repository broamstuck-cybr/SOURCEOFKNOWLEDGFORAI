#!/usr/bin/env python3
"""Archive Pin UI (pinui.xyz) exactly as the site publishes it.

Public output (MIT, safe to redistribute):
  sources/pinui/registry/<slug>.json   official shadcn registry item (code inside)
  sources/pinui/code/<slug>/...        code files extracted from that registry item
  sources/pinui/meta/<slug>.json       the page's own entry metadata
  sources/pinui/catalog.json           index
  sources/pinui/manifest.json          per-item paths, hashes, clip URLs

Local only (Pin UI Terms: photographs and recordings used to demonstrate a
component are NOT covered by the MIT licence):
  _local_archive/pinui/clips/<slug>.mp4
  _local_archive/pinui/posters/<slug>.<ext>
"""

from __future__ import annotations

import asyncio
import hashlib
import json
import re
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

import httpx

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "sources" / "pinui"
LOCAL = ROOT / "_local_archive" / "pinui"
REPO = ROOT / ".work" / "repos" / "Pin-UI"
SITE = "https://www.pinui.xyz"
UA = "SOURCEOFKNOWLEDGFORAI/2.0 (Pin UI MIT archive; +https://github.com/broamstuck-cybr/SOURCEOFKNOWLEDGFORAI)"

RSC_RE = re.compile(r'self\.__next_f\.push\(\[1,("(?:[^"\\]|\\.)*")\]\)')


def rsc_text(page: str) -> str:
    return "".join(json.loads(m.group(1)) for m in RSC_RE.finditer(page))


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def sitemap_targets() -> tuple[list[str], list[str]]:
    xml = httpx.get(f"{SITE}/sitemap.xml", timeout=60, headers={"User-Agent": UA}).text
    urls = [node.text.strip() for node in ET.fromstring(xml).iter() if node.tag.endswith("loc") and node.text]
    components = [u for u in urls if re.fullmatch(r"https://www\.pinui\.xyz/components/[^/]+", u)]
    blocs = [u for u in urls if re.fullmatch(r"https://www\.pinui\.xyz/blocx/[^/]+", u)]
    return components, blocs


def media_from_repo(clip: str | None) -> Path | None:
    if not clip:
        return None
    candidate = REPO / "public" / clip.split("?", 1)[0].lstrip("/")
    return candidate if candidate.is_file() else None


def write_code(slug: str, registry: dict) -> list[dict]:
    written = []
    for item in registry.get("files") or []:
        content = item.get("content")
        rel = item.get("path") or item.get("target")
        if not isinstance(content, str) or not rel:
            continue
        target = OUT / "code" / slug / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
        written.append(
            {
                "path": str(target.relative_to(ROOT)),
                "bytes": target.stat().st_size,
                "sha256": sha256(target),
                "type": item.get("type"),
            }
        )
    return written


async def fetch_page(client: httpx.AsyncClient, url: str, kind: str) -> dict:
    response = await client.get(url)
    response.raise_for_status()
    text = rsc_text(response.text)
    marker = '"entry":{' if kind == "component" else '"block":{'
    index = text.find(marker)
    if index < 0:
        raise ValueError(f"no {kind} payload in {url}")
    start = index + len(marker) - 1
    entry, _ = json.JSONDecoder().raw_decode(text[start:])
    return entry


async def run() -> int:
    for path in (OUT, LOCAL):
        path.mkdir(parents=True, exist_ok=True)
    components, blocs = sitemap_targets()
    print(f"pinui components={len(components)} blocx={len(blocs)}", flush=True)

    rows: list[dict] = []
    async with httpx.AsyncClient(timeout=60, follow_redirects=True, headers={"User-Agent": UA}) as client:
        for kind, urls in (("component", components), ("blocx", blocs)):
            for url in urls:
                slug = url.rstrip("/").rsplit("/", 1)[-1]
                entry = await fetch_page(client, url, kind)
                registry_url = f"{SITE}/r/{'blocx/' if kind == 'blocx' else ''}{slug}.json"
                registry_response = await client.get(registry_url)
                registry = registry_response.json() if registry_response.status_code == 200 else {}
                meta_dir = OUT / "meta"
                meta_dir.mkdir(parents=True, exist_ok=True)
                (meta_dir / f"{slug}.json").write_text(
                    json.dumps(entry, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
                )
                if registry:
                    registry_dir = OUT / "registry"
                    registry_dir.mkdir(parents=True, exist_ok=True)
                    (registry_dir / f"{slug}.json").write_text(
                        json.dumps(registry, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
                    )
                files = write_code(slug, registry) if registry else []

                clip = entry.get("clip") or entry.get("video")
                poster = entry.get("poster")
                if kind == "blocx":
                    clip = entry.get("clip")
                    poster = entry.get("thumb")
                clip_file = media_from_repo(clip)
                poster_file = media_from_repo(poster)
                local_clip = ""
                local_poster = ""
                if clip_file:
                    target = LOCAL / "clips" / f"{slug}{clip_file.suffix}"
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(clip_file, target)
                    local_clip = str(target.relative_to(ROOT))
                if poster_file:
                    target = LOCAL / "posters" / f"{slug}{poster_file.suffix}"
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(poster_file, target)
                    local_poster = str(target.relative_to(ROOT))

                rows.append(
                    {
                        "id": slug,
                        "kind": kind,
                        "name": entry.get("name") or entry.get("title") or slug,
                        "category": entry.get("category"),
                        "url": url,
                        "registry_url": registry_url,
                        "license": "MIT (Pin UI Terms, 2026-09-22) — demo recording excluded",
                        "clip_url": f"{SITE}{clip}" if clip else None,
                        "poster_url": f"{SITE}{poster}" if poster else None,
                        "local_clip": local_clip or None,
                        "local_poster": local_poster or None,
                        "code_files": files,
                        "prompt_chars": len(json.dumps(entry, ensure_ascii=False)),
                    }
                )
                print(f"  {kind} {slug} code={len(files)} clip={bool(clip_file)}", flush=True)

    rows.sort(key=lambda row: (row["kind"], row["category"] or "", row["name"]))
    (OUT / "catalog.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (OUT / "manifest.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"pinui saved={len(rows)} code_files={sum(len(r['code_files']) for r in rows)}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(asyncio.run(run()))
