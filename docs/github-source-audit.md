# GitHub source audit — 6 sites, 3 passes each

Date: 2026-11-24. Three independent passes per site, in this order:

1. `gh search repos <site name>` — repository name/description search.
2. `gh search code "<domain>"` — code search for the domain string.
3. `gh search repos "<name + product phrase>"` — variant search to catch renamed repos.

A source was accepted only when the repository itself names the site (homepage,
README or site domain) or is linked from the site. Community mirrors of paid
content were found and deliberately **not** used.

| Site | Pass 1 | Pass 2 | Pass 3 | Verdict |
|---|---|---|---|---|
| pinui.xyz | `shadcn-labs/Pin-UI` (289★) | README + `lib/site.ts` reference the domain | no extra official repo | **Official source found** |
| threeui.com | `MengTo/threeui` (7,440★, MIT) | README + `ASSET-LICENSES.md` | `MengTo/threeui` again | **Official source found** |
| lucianlabs.dev | only an unrelated agency repo | `Seokwoooo/lucian-uxui-prompt` (359★, MIT) + `Seokwoooo/lucian-uxui` skill | no extra official repo | **Official source found** |
| motionsites.ai | `Motionsites-AI/claude-skill` (2,488★) + many mirrors | DMCA notices for two mirror repos | mirrors only | **Official skill found; mirrors rejected** |
| getlayers.ai | `textura-agency/getlayers-plugin` | plugin references a paid remote MCP | no library source | **Plugin only; no library repo** |
| codefronts.com | community toolkit, no official repo | no official repo | no official repo | **No GitHub source; scrape site only** |

## What this produced

| Repo | Use in archive |
|---|---|
| `shadcn-labs/Pin-UI` | 52 registry items, 152 code files, MIT component code |
| `MengTo/threeui` | 43 Community components with full source, MIT |
| `Seokwoooo/lucian-uxui-prompt` | 480 MIT prompts + 480 runnable demos |
| `Seokwoooo/lucian-uxui` | MIT agent skill (3 files) |
| `Motionsites-AI/claude-skill` | MIT skill instructions only, 15 files; `examples/` and `media/` excluded |
| `textura-agency/getlayers-plugin` | indexed by link only; no licence, paid MCP |

## Legal findings that changed the plan

- **MotionSites DMCA**: `github/dmca` contains `2026/05/2026-05-26-motionsites.md` and
  `2026/09/2026-09-09-motionsites.md`. The claimant states the prompt library is a paid
  product and that mirrors were unauthorized. Its skill LICENSE also forbids
  redistributing prompts/media as a collection. New media and refreshed prompts are
  therefore local-only.
- **Pin UI Terms (2026-09-22)**: components are MIT, but "any photograph or recording
  used to demonstrate a component" is excluded. Clips/posters stay local-only.
- **GetLayers**: no public licence for the library; a paid plan gates prompts/source.
  Only public metadata and preview links are published; no gated prompt was fetched.
- **CodeFronts**: each page states MIT for the snippet and its AI prompt.
- **Lucian / ThreeUI**: explicit MIT repositories; safe to publish with notices.

## Skills discovered

- `motionsites-web-builder` — official MotionSites skill (MIT instructions).
- `lucian-uxui` — official Lucian skill (MIT).
- `getlayers` — official plugin skill, no licence; link only.
- Pin UI and ThreeUI ship component/CLI artifacts rather than prompt skills.
- CodeFronts has no official skill; prompts live on its pages.
