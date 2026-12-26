# Scripts

Python 3.10+, standard library plus `httpx`. No API keys required: the collectors use the same public
endpoints the websites use in a browser.

| Script | Purpose |
|---|---|
| `crawl_codefronts.py` | Reads `sitemap-0.xml`, extracts the AI prompt and metadata from each component page, writes one markdown file per item and rebuilds `manifest.json`. |
| `fetch_lucian.py` | Reads the catalog + preview JSON bundles, localises Korean copy to English, writes 480 prompts, 480 standalone demos and `tokens.css`. |
| `fetch_motionsites.py` | Reads the public catalogue, fetches **only** `is_free = true` prompts, writes markdown files. Paid prompts are never requested. |
| `build_index.py` | Regenerates `INDEX.md`, per-source `README.md` files and `catalog.json`. |
| `verify.py` | Validates counts, files, frontmatter, demos and the free/paid boundary. |

## Usage

```bash
# CodeFronts — resumable
python3 scripts/crawl_codefronts.py --resume --concurrency 12

# lucianLabs — fast, ~5s
python3 scripts/fetch_lucian.py

# MotionSites — concurrency, optional limit for a test run
python3 scripts/fetch_motionsites.py 4
python3 scripts/fetch_motionsites.py 4 5   # only 5 free prompts

# Rebuild + verify
python3 scripts/build_index.py
python3 scripts/verify.py
```

## Refresh on GitHub

The refresh can run on GitHub instead of a laptop. Open the **Actions** tab, pick **Refresh sources**,
click **Run workflow**, choose one source (or **all**) and start it. The workflow only runs when started
this way: nothing starts it on a push, a pull request or a schedule. Each collector gets a time budget
and the whole run stops after about 25 minutes. When it ends, a pull request appears on the branch
`refresh/<date>-<run number>` (for example `refresh/2026-12-26-3`, one branch per run), listing what finished, what was stopped early and
what failed. The run logs are kept as an artifact of the run. Check the pull request before merging.
The workflow file is `.github/workflows/refresh-sources.yml`.

## Notes

- `crawl_codefronts.py` appends to `_manifest.jsonl` as a checkpoint. Do not delete it mid-run; it is the
  resume log and is git-ignored.
- The collectors are polite: bounded concurrency, retries with backoff, a descriptive User-Agent.
- Re-running a collector overwrites files for the same item. Counts in `manifest.json` always reflect the
  last completed run.
- If a site changes its markup, `verify.py` will flag missing or short files before you commit.
