# ThreeUI Community — MIT source archive

Source: <https://threeui.com/> · Code: <https://github.com/MengTo/threeui> (MIT)

The public ThreeUI repository ships the complete **Community** catalogue, not the
paid library. This archive extracts that Community snapshot into ordinary files so
an agent can read one component without cloning the whole 142 MB repository.

| What | Where |
|---|---|
| 43 Community components, full working files | [`components/`](components/) |
| Site route index (2,483 URLs, refreshed 2026-12-26) | [`catalog.json`](catalog.json) |
| Per-component file hashes, runtime and source commit | [`manifest.json`](manifest.json) |
| Upstream licence and asset notices | [`LICENSES/threeui-MIT.txt`](../../LICENSES/threeui-MIT.txt), `ASSET-LICENSES.md` |

## What is collected

- Every file in `public/source-code.json` for every Community component:
  HTML scenes, Three.js renderers, shaders, CSS and component assets included.
- The site's route list with section/slug/title so a reader can jump to the live
  interactive demo.
- Only Community (MIT) work. Pro and Beta sources are excluded upstream and here.

## What is not copied

`ASSET-LICENSES.md` states that catalogue thumbnails and preview videos hosted on
threeui.com are **not** MIT. They are recorded as links in `catalog.json` and are
not downloaded into the public tree. Live demos are the actual experience: open
the `threeui.com` URL for a component, or serve an extracted HTML file locally.

## Known limits on 2026-12-26

`INDEX.md` is generated from `manifest-site.json` and lists all 961 item pages.
