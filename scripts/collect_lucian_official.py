#!/usr/bin/env python3
"""Rebuild lucianLabs from the official MIT repository (480 elements).

Source: https://github.com/Seokwoooo/lucian-uxui-prompt (MIT)
        https://lucianlabs.dev/en/uxui-prompt/
Each element ships as the site's own English prompt + working code (api/v1/en/e/<id>.txt).
The previous 400-item scrape is moved to _local_archive/lucianlabs_v1/ so the
published tree contains one canonical copy only.
"""

from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "sources" / "lucianlabs"
REPO = ROOT / ".work" / "repos" / "lucian-uxui-prompt"
LOCAL = ROOT / "_local_archive"


def slugify(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def parse_catalog() -> list[dict]:
    lines = (REPO / "api" / "v1" / "en" / "catalog.tsv").read_text(encoding="utf-8").splitlines()
    header = next(line for line in lines if line and not line.startswith("#"))
    keys = header.split("\t")
    rows = []
    for line in lines:
        if not line or line.startswith("#") or line == header:
            continue
        values = line.split("\t")
        if len(values) != len(keys):
            continue
        row = dict(zip(keys, values))
        row["tags"] = [tag for tag in row.get("tags", "").split() if tag]
        rows.append(row)
    return rows


def demo_html(prompt: str, title: str, ident: str, tokens: str) -> str:
    body = prompt
    body = re.sub(r"^<!--.*?-->\s*", "", body, count=1, flags=re.S)
    return (
        "<!doctype html>\n"
        f"<!-- Lucian UX/UI Prompt #{ident} · MIT License (c) 2026 Seokwoooo · "
        f"https://lucianlabs.dev/uxui-prompt/#{ident} -->\n"
        '<html lang="en" data-theme="light">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
        f"<title>{title} · lucianLabs UI</title>\n<style>\n{tokens}\n</style>\n"
        "<style>\nbody{margin:0;min-height:100vh;display:grid;place-items:center;padding:48px 24px;"
        "background:var(--ux-page);box-sizing:border-box}\n"
        ".ux-theme-btn{position:fixed;top:16px;right:16px;height:38px;padding:0 16px;border-radius:999px;"
        "border:1px solid var(--ux-line-2);background:var(--ux-surface);color:var(--ux-ink);"
        "font:600 13px/1 system-ui,sans-serif;cursor:pointer}\n</style>\n</head>\n<body>\n"
        '<button class="ux-theme-btn" type="button" onclick="document.documentElement.dataset.theme='
        "document.documentElement.dataset.theme==='dark'?'light':'dark'\">Light / Dark</button>\n"
        f"{body}\n</body>\n</html>\n"
    )


def main() -> int:
    tokens = (REPO / "api" / "v1" / "en" / "tokens.css").read_text(encoding="utf-8").strip()
    catalog = parse_catalog()
    if len(catalog) != 480:
        raise SystemExit(f"expected 480 catalog rows, got {len(catalog)}")

    if (OUT / "prompts").exists() or (OUT / "demos").exists():
        backup = LOCAL / "lucianlabs_v1"
        backup.mkdir(parents=True, exist_ok=True)
        for name in ("prompts", "demos"):
            if (OUT / name).exists():
                target = backup / name
                if target.exists():
                    shutil.rmtree(target)
                shutil.move(str(OUT / name), str(target))

    (OUT / "tokens.css").write_text(tokens + "\n", encoding="utf-8")
    manifest = []
    for row in catalog:
        ident = row["id"]
        prompt_path = REPO / "api" / "v1" / "en" / "e" / f"{ident}.txt"
        prompt = prompt_path.read_text(encoding="utf-8").strip()
        category = row["category"]
        folder = slugify(row["cat"])
        stem = f"{ident}-{slugify(row['title'])}"
        title = row["title"]

        prompt_dir = OUT / "prompts" / folder
        prompt_dir.mkdir(parents=True, exist_ok=True)
        front = [
            "---",
            'source: "lucianlabs"',
            f'id: "{ident}"',
            f"title: {json.dumps(title, ensure_ascii=False)}",
            f"category: {json.dumps(category, ensure_ascii=False)}",
            f"collection: \"{folder}\"",
            f"tags: {json.dumps(row['tags'], ensure_ascii=False)}",
            f'url: "https://lucianlabs.dev/en/uxui-prompt/#{ident}"',
            f'source_file: "api/v1/en/e/{ident}.txt"',
            f'sha256_source: "{row["hash"]}"',
            'license: "MIT (c) 2026 Seokwoooo"',
            "---",
        ]
        prompt_file = prompt_dir / f"{stem}.md"
        prompt_file.write_text("\n".join(front) + "\n\n" + prompt + "\n", encoding="utf-8")

        demo_dir = OUT / "demos" / folder
        demo_dir.mkdir(parents=True, exist_ok=True)
        demo_file = demo_dir / f"{stem}.html"
        demo_file.write_text(demo_html(prompt, title, ident, tokens), encoding="utf-8")

        manifest.append(
            {
                "id": ident,
                "title": title,
                "category": category,
                "collection": folder,
                "tags": row["tags"],
                "shape": row.get("shape"),
                "summary": row.get("summary"),
                "url": f"https://lucianlabs.dev/en/uxui-prompt/#{ident}",
                "prompt_path": str(prompt_file.relative_to(ROOT)),
                "demo_path": str(demo_file.relative_to(ROOT)),
                "prompt_chars": len(prompt),
                "license": "MIT (c) 2026 Seokwoooo",
            }
        )
        if len(manifest) % 80 == 0:
            print(f"  {len(manifest)}/480", flush=True)

    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (OUT / "catalog.json").write_text(
        json.dumps({"count": len(catalog), "source": "api/v1/en/catalog.tsv", "items": catalog}, ensure_ascii=False, indent=1)
        + "\n",
        encoding="utf-8",
    )
    license_dir = ROOT / "LICENSES"
    license_dir.mkdir(exist_ok=True)
    shutil.copy2(REPO / "LICENSE", license_dir / "lucianlabs-MIT.txt")
    print(f"lucian items={len(manifest)} tokens={len(tokens)}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
