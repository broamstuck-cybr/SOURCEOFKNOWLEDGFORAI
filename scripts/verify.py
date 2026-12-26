#!/usr/bin/env python3
"""Validate the six-source archive: counts, files, hashes and video classification."""

from __future__ import annotations

import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "sources"


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else []


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> int:
    errors: list[str] = []
    report: dict[str, object] = {}

    codefronts = load(SOURCES / "codefronts" / "manifest.json")
    lucian = load(SOURCES / "lucianlabs" / "manifest.json")
    pinui = load(SOURCES / "pinui" / "catalog.json")
    threeui = load(SOURCES / "threeui" / "manifest.json")
    ms_index = load(SOURCES / "motionsites" / "index.json")
    ms_prompts = load(SOURCES / "motionsites" / "manifest.json")
    gl_index = load(SOURCES / "getlayers" / "index.json")
    skills = load(SOURCES / "skills" / "manifest.json")

    if len(codefronts) != 5089:
        errors.append(f"codefronts expected 5089, got {len(codefronts)}")
    cf_missing = sum(1 for row in codefronts if not (ROOT / row["path"]).is_file())
    report["codefronts"] = {"rows": len(codefronts), "missing": cf_missing}
    if cf_missing:
        errors.append(f"codefronts missing files: {cf_missing}")

    if len(lucian) != 480:
        errors.append(f"lucian expected 480, got {len(lucian)}")
    lu_missing = sum(1 for row in lucian if not (ROOT / row["prompt_path"]).is_file() or not (ROOT / row["demo_path"]).is_file())
    lu_bad_front = sum(1 for row in lucian if not (ROOT / row["prompt_path"]).read_text(encoding="utf-8", errors="ignore").startswith("---"))
    report["lucianlabs"] = {"rows": len(lucian), "missing": lu_missing, "bad_frontmatter": lu_bad_front}
    if lu_missing:
        errors.append(f"lucian missing prompt/demo: {lu_missing}")

    pin_registry_missing = sum(1 for row in pinui if not (SOURCES / "pinui" / "registry" / f"{row['id']}.json").is_file())
    pin_code_missing = sum(1 for row in pinui for file in row["code_files"] if not (ROOT / file["path"]).is_file())
    pin_local_missing = sum(1 for row in pinui if row.get("local_clip") and not (ROOT / row["local_clip"]).is_file())
    report["pinui"] = {
        "items": len(pinui),
        "components": sum(1 for row in pinui if row["kind"] == "component"),
        "blocx": sum(1 for row in pinui if row["kind"] == "blocx"),
        "registry_missing": pin_registry_missing,
        "code_missing": pin_code_missing,
        "local_clip_missing": pin_local_missing,
    }
    if pin_registry_missing or pin_code_missing:
        errors.append(f"pinui missing registry/code: {pin_registry_missing}/{pin_code_missing}")

    three_missing = 0
    three_hash_bad = 0
    for component in threeui:
        for file in component["files"]:
            path = ROOT / file["path"]
            if not path.is_file():
                three_missing += 1
                continue
            if sha256(path) != file["sha256"]:
                three_hash_bad += 1
    report["threeui"] = {"components": len(threeui), "files": sum(len(row["files"]) for row in threeui), "missing": three_missing, "hash_mismatch": three_hash_bad}
    if three_missing or three_hash_bad:
        errors.append(f"threeui missing/hash: {three_missing}/{three_hash_bad}")

    if len(ms_index) != 985:
        errors.append(f"motionsites index expected 985, got {len(ms_index)}")
    ms_free = sum(1 for row in ms_index if row.get("is_free"))
    ms_kinds = Counter(row.get("video_kind") for row in ms_index)
    bad_kind = [row["id"] for row in ms_index if row.get("video_kind") not in {"video", "hls", "image", "none", "other"}]
    report["motionsites"] = {"index": len(ms_index), "free": ms_free, "prompt_files": len(ms_prompts), "video_kinds": dict(ms_kinds)}
    if ms_free != 440:
        errors.append(f"motionsites free expected 440, got {ms_free}")
    if bad_kind:
        errors.append(f"motionsites invalid video_kind: {bad_kind[:5]}")
    for row in ms_index:
        url = (row.get("video_preview_url") or "").lower()
        if row.get("video_kind") == "image" and any(url.split("?")[0].endswith(ext) for ext in (".mp4", ".webm")):
            errors.append(f"motionsites image misclassified as video: {row['id']}")
            break
    leaked_media = [p for p in (SOURCES / "motionsites").rglob("*") if p.suffix.lower() in {".mp4", ".webm", ".gif", ".webp"}]
    if leaked_media:
        errors.append(f"motionsites public media files: {len(leaked_media)}")
    leaked_pin = [p for p in (SOURCES / "pinui").rglob("*") if p.suffix.lower() in {".mp4", ".webm", ".gif", ".webp"}]
    if leaked_pin:
        errors.append(f"pinui public media files: {len(leaked_pin)}")

    gl_status = Counter(row.get("video_status") for row in gl_index)
    gl_dupes = len(gl_index) - len({row["id"] for row in gl_index})
    report["getlayers"] = {"routes_indexed": len(gl_index), "video_status": dict(gl_status), "duplicate_ids": gl_dupes}
    if len(gl_index) != 1374:
        errors.append(f"getlayers expected 1374, got {len(gl_index)}")
    if gl_dupes:
        errors.append(f"getlayers duplicate ids: {gl_dupes}")

    skill_files = 0
    for row in skills:
        if row.get("path") and str(row["path"]).startswith("sources/skills/"):
            skill_files += sum(1 for path in (ROOT / row["path"]).rglob("*") if path.is_file())
    report["skills"] = {"entries": len(skills), "files": skill_files}

    report["errors"] = errors
    (ROOT / "verify-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for name, stats in report.items():
        if name != "errors":
            print(f"{name}: {stats}")
    print(f"errors: {len(errors)}")
    for error in errors[:20]:
        print(f"  - {error}")
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
