#!/usr/bin/env python3
"""Archive the official agent skills found during the three-pass GitHub audit.

Only MIT-licensed instruction material is copied. MotionSites' `examples/` and
`media/` folders are explicitly excluded by its own LICENSE; GetLayers' plugin
ships no licence, so it is indexed by link only.
"""

from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "sources" / "skills"
REPOS = ROOT / ".work" / "repos"


def copy_tree(source: Path, target: Path, exclude: set[str]) -> int:
    count = 0
    for path in source.rglob("*"):
        if not path.is_file() or any(part in exclude for part in path.parts):
            continue
        destination = target / path.relative_to(source)
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, destination)
        count += 1
    return count


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []

    motionsites = REPOS / "claude-skill" / "plugins" / "motionsites-web-builder" / "skills" / "motionsites-web-builder"
    target = OUT / "motionsites-web-builder"
    if target.exists():
        shutil.rmtree(target)
    count = copy_tree(motionsites, target, {"examples", "media"})
    shutil.copy2(REPOS / "claude-skill" / "LICENSE", target / "LICENSE")
    rows.append(
        {
            "id": "motionsites-web-builder",
            "repo": "Motionsites-AI/claude-skill",
            "url": "https://github.com/Motionsites-AI/claude-skill",
            "license": "MIT for skill instructions; examples/media excluded (© MotionSites)",
            "files_copied": count,
            "path": str(target.relative_to(ROOT)),
        }
    )

    for skill_id in ("cinematic-scroll-websites", "walk-in"):
        skill = REPOS / "claude-skill" / "plugins" / "motionsites-web-builder" / "skills" / skill_id
        target = OUT / skill_id
        if target.exists():
            shutil.rmtree(target)
        count = copy_tree(skill, target, {"examples", "media"})
        shutil.copy2(REPOS / "claude-skill" / "LICENSE", target / "LICENSE")
        rows.append(
            {
                "id": skill_id,
                "repo": "Motionsites-AI/claude-skill",
                "url": "https://github.com/Motionsites-AI/claude-skill",
                "license": "MIT (repo LICENSE names the cinematic scroll and walk-in skills); examples/media excluded",
                "files_copied": count,
                "path": str(target.relative_to(ROOT)),
            }
        )

    lucian = REPOS / "lucian-uxui-skill" / "skills" / "lucian-uxui"
    target = OUT / "lucian-uxui"
    if target.exists():
        shutil.rmtree(target)
    count = copy_tree(lucian, target, set())
    shutil.copy2(REPOS / "lucian-uxui-skill" / "LICENSE", target / "LICENSE")
    rows.append(
        {
            "id": "lucian-uxui",
            "repo": "Seokwoooo/lucian-uxui",
            "url": "https://github.com/Seokwoooo/lucian-uxui",
            "license": "MIT",
            "files_copied": count,
            "path": str(target.relative_to(ROOT)),
        }
    )

    rows.append(
        {
            "id": "getlayers",
            "repo": "textura-agency/getlayers-plugin",
            "url": "https://github.com/textura-agency/getlayers-plugin",
            "license": "No licence file; plugin only references a paid remote MCP — link only",
            "files_copied": 0,
            "path": None,
        }
    )
    rows.append(
        {
            "id": "pin-ui",
            "repo": "shadcn-labs/pin-ui",
            "url": "https://github.com/shadcn-labs/pin-ui",
            "license": "MIT (site Terms); no separate skill package",
            "files_copied": 0,
            "path": "sources/pinui",
        }
    )
    rows.append(
        {
            "id": "threeui",
            "repo": "MengTo/threeui",
            "url": "https://github.com/MengTo/threeui",
            "license": "MIT; CLI package ships install flow, no prompt skill",
            "files_copied": 0,
            "path": "sources/threeui",
        }
    )
    rows.append(
        {
            "id": "codefronts",
            "repo": None,
            "url": "https://codefronts.com/",
            "license": "MIT per page; no official GitHub repo in three search passes",
            "files_copied": 0,
            "path": "sources/codefronts",
        }
    )

    (OUT / "manifest.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("skills:", [(row["id"], row["files_copied"]) for row in rows], flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
