# Pin UI — MIT component registry

Source: <https://www.pinui.xyz/> · Code: <https://github.com/shadcn-labs/Pin-UI>

Pin UI publishes every component as a shadcn registry item. This archive stores
those items byte-for-byte, plus the page metadata and the exact demo-clip URL for
each item.

| What | Where |
|---|---|
| Official registry item (code included) | [`registry/`](registry/) |
| Extracted code files | [`code/`](code/) |
| Page metadata from the site's RSC payload | [`meta/`](meta/) |
| Index with clip/poster URLs and local paths | [`catalog.json`](catalog.json) |

## What is collected

- 41 components and 11 Blocx page blocks (52 items), refreshed 2026-12-26.
- Every registry JSON and every code file it contains.
- The site's own title, category, tagline, blurb, props, usage and file list.
- `clip_url` and `poster_url` pointing at the exact demo recording for that item.

## What is deliberately not in this repository

Pin UI's Terms (22 Sep 2026) license the **components** under MIT, but state that
"any photograph or recording used to demonstrate a component" is **not** covered.
The MP4/WebP demo recordings therefore stay in `_local_archive/pinui/` and are
git-ignored; only their URLs are published. Code redistribution keeps the MIT
notice, as the Terms require.

## Use a component

```bash
npx shadcn@latest add "https://pinui.xyz/r/<slug>.json"
```

Blocx blocks use `https://pinui.xyz/r/blocx/<slug>.json`.

The site's page-level claim is "free, open-source"; the written MIT grant is in
the Terms page, and `LICENSES/pinui-MIT.txt` keeps the standard MIT text used by
the archive.
