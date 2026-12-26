# NOTICE — sources, licenses and attribution

This repository is a **learning archive**. It indexes public front-end patterns and keeps the
original attribution next to every file. Nothing here is sold, relicensed or presented as original work.

## 1. CodeFronts — `sources/codefronts/`

- Source: <https://codefronts.com/>
- Collected: 5,089 public component pages (live demo + code + built-in "AI prompt" block).
  The sitemap currently lists exactly 5,089 item URLs; the manifest matches it one-to-one.
- License: each archived prompt keeps the site's own line: **"MIT licensed."**
- Preserved per file: source URL, title, section, category, description, full prompt.

## 2. lucianLabs UX/UI Prompt — `sources/lucianlabs/`

- Source: <https://lucianlabs.dev/en/uxui-prompt/> and <https://github.com/Seokwoooo/lucian-uxui-prompt>
- Collected: all **480** elements from the official API (`api/v1/en/e/<id>.txt`), English prompt,
  working code, theme tokens, and one runnable HTML demo per element.
- License: **MIT (c) 2026 Seokwoooo**. Full text: [`LICENSES/lucianlabs-MIT.txt`](LICENSES/lucianlabs-MIT.txt).
- Preserved per file: element id, canonical URL, license comment, tags, category, source hash.

## 3. MotionSites AI — `sources/motionsites/`

- Source: <https://motionsites.ai/>
- Public listing: 985 rows; **440** are flagged free.
- Rights: prompts and media remain © MotionSites and their authors. The official skill licence says
  they "may not resell or redistribute them as a prompt or media collection."
- The repository keeps the previously collected 321 free prompt files unchanged. Newly downloaded
  media and refreshed prompts live under `_local_archive/motionsites/` and are git-ignored.
- `index.json` publishes only listing metadata and the official page/video URL. `video_kind` separates
  real videos (`.mp4`/`.webm`/`.m3u8`) from images (`.webp`/`.gif`) so a poster is never reported as a video.
- GitHub's DMCA repository records two notices against MotionSites mirrors (2026-05-26 and 2026-09-09).
  If you are the rights holder and want an entry removed, open an issue.

## 4. Pin UI — `sources/pinui/`

- Source: <https://www.pinui.xyz/> and <https://github.com/shadcn-labs/Pin-UI>
- Collected: 52 official shadcn registry items (41 components + 11 Blocx) and the 152 code files inside
  them, plus page metadata and the exact demo-clip URL.
- License: components are **MIT** under the site Terms (2026-09-22). The Terms explicitly exclude
  "any photograph or recording used to demonstrate a component", so demo MP4/WebP files are **not**
  in the public tree. They are kept only in `_local_archive/pinui/` and git-ignored.

## 5. ThreeUI Community — `sources/threeui/`

- Source: <https://threeui.com/> and <https://github.com/MengTo/threeui>
- Collected: all **43** Community components with their complete working files (160 files), extracted
  from the upstream `public/source-code.json`, plus a 2,483-route site index.
- License: **MIT**. Full text: [`LICENSES/threeui-MIT.txt`](LICENSES/threeui-MIT.txt).
- Catalogue thumbnails and preview videos are hosted by threeui.com and are **not** MIT
  (`ASSET-LICENSES.md`); they are linked, never copied.

## 6. GetLayers — `sources/getlayers/`

- Source: <https://www.getlayers.ai/> (1,374 `/layer/` routes).
- Collected: public metadata for each layer, plus the page's own preview video URL and poster URL.
- Rights: the library is a paid product with no public redistribution licence. Prompts and source are
  account/premium gated; none were fetched or bypassed. Preview media and hashes stay under
  `_local_archive/getlayers/` and are git-ignored. `index.json` carries links only.

## 7. Agent skills — `sources/skills/`

- `motionsites-web-builder`: MIT instructions only (15 files). Its `examples/` and `media/` folders are
  excluded by the upstream licence and are not copied.
- `cinematic-scroll-websites` (14 files) and `walk-in` (3 files): MIT instructions only, named in the
  same upstream licence; `examples/` and `media/` are not copied.
- `lucian-uxui`: MIT (3 files).
- GetLayers plugin: no licence; linked in `manifest.json`, not copied.

## 8. Generated / original material

Files under `docs/`, the repository structure, the index files and `scripts/` are original work for this
archive and may be reused under MIT. They do not relicense any third-party content listed above.

## 9. External assets referenced inside prompts

Some prompts reference third-party images, fonts, videos or CDN URLs (for example `images.higgs.ai`,
`cloudfront.net`, Google Fonts). Those URLs belong to their owners, may expire, and are **not** bundled
here. Replace them with your own assets before shipping anything.

## 10. No affiliation

This repository is not affiliated with CodeFronts, lucianLabs, MotionSites AI, Pin UI, ThreeUI or
GetLayers. Names and links are used for attribution only.
