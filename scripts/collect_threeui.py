#!/usr/bin/env python3
"""Archive the MIT ThreeUI Community release, not the paid ThreeUI library.

Source: https://github.com/MengTo/threeui (MIT) and https://threeui.com/sitemap.xml
The repo's public/source-code.json is the authoritative Community snapshot: 43
components, each with its full working files. Catalog thumbnails/previews are
loaded from threeui.com and are explicitly NOT MIT (see ASSET-LICENSES.md), so
they are recorded as links only and never copied here.
"""

from __future__ import annotations

import hashlib
import json
import re
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlparse

import httpx

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "sources" / "threeui"
REPO = ROOT / ".work" / "repos" / "threeui"
UA = "SOURCEOFKNOWLEDGFORAI/2.0 (ThreeUI MIT community archive)"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def site_index() -> list[dict]:
    xml = httpx.get("https://threeui.com/sitemap.xml", timeout=90, headers={"User-Agent": UA}).text
    urls = [node.text.strip() for node in ET.fromstring(xml).iter() if node.tag.endswith("loc") and node.text]
    rows = []
    for url in urls:
        parts = [p for p in urlparse(url).path.split("/") if p]
        if not parts:
            continue
        rows.append(
            {
                "url": url,
                "section": parts[0],
                "slug": "/".join(parts[1:]) or parts[0],
                "title": (parts[-1] if parts else parts[0]).replace("-", " ").title(),
                "license": "Link to threeui.com catalogue entry; preview media not MIT",
            }
        )
    return rows


def browse_descriptions() -> dict[str, dict]:
    page = httpx.get("https://threeui.com/browse?sort=recent", timeout=90, headers={"User-Agent": UA}).text
    found: dict[str, dict] = {}
    for match in re.finditer(r'<li><a href="([^"]+)">(.*?)</a><p>(.*?)</p></li>', page, re.S):
        href, title, description = match.groups()
        found[href.rstrip("/")] = {
            "title": re.sub(r"<[^>]+>", "", title).strip(),
            "description": re.sub(r"<[^>]+>", "", description).strip(),
        }
    return found


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    snapshot = json.loads((REPO / "public" / "source-code.json").read_text(encoding="utf-8"))
    components = snapshot["components"]
    descriptions = browse_descriptions()

    manifest = []
    for component in components:
        cid = component["id"]
        files = []
        for item in component.get("files") or []:
            content = item.get("code")
            rel = item.get("path")
            if not isinstance(content, str) or not rel:
                continue
            target = OUT / "components" / cid / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            data = content.encode("utf-8")
            target.write_bytes(data)
            files.append(
                {
                    "path": str(target.relative_to(ROOT)),
                    "language": item.get("language"),
                    "role": item.get("role"),
                    "bytes": len(data),
                    "lines": data.count(b"\n") + 1,
                    "sha256": sha256(data),
                }
            )
        manifest.append(
            {
                "id": cid,
                "export_name": component.get("exportName"),
                "runtime": component.get("runtime"),
                "source_commit": component.get("sourceCommit"),
                "shared_file_paths": component.get("sharedFilePaths") or [],
                "url": f"https://threeui.com/browse/{cid}",
                "files": files,
                "license": "MIT (ThreeUI Community, (c) MengTo) — see LICENSES/threeui-MIT.txt",
            }
        )
        print(f"  {cid}: {len(files)} files", flush=True)

    catalog = site_index()
    for row in catalog:
        rel = "/" + row["slug"]
        extra = descriptions.get(rel) or descriptions.get("/" + "/".join([row["section"], row["slug"]]))
        if extra:
            row.update({k: v for k, v in extra.items() if k != "url"})

    (OUT / "catalog.json").write_text(json.dumps(catalog, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    license_dir = ROOT / "LICENSES"
    license_dir.mkdir(exist_ok=True)
    shutil.copy2(REPO / "LICENSE", license_dir / "threeui-MIT.txt")
    for name in ("ASSET-LICENSES.md", "THIRD_PARTY_NOTICES.md", "FONT-LICENSES.md"):
        if (REPO / name).is_file():
            shutil.copy2(REPO / name, OUT / name)
    print(f"threeui components={len(manifest)} site_routes={len(catalog)}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
