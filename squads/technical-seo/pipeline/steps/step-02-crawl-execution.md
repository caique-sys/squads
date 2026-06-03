---
step: "02"
name: "Crawl Execution (Screaming Frog MCP)"
type: agent
agent: crawler
outputFile: squads/technical-seo/output/crawl-export/
---

# Step 02: Crawl Execution with Screaming Frog (MCP)

## For the Pipeline Runner

Activate **Carlos Crawler** (🕷️) to run a real crawl of the site using the native MCP
server of Screaming Frog SEO Spider. This step **produces the data**; Step 03 analyzes it.

Run the task: `agents/crawler/tasks/run-screaming-frog-crawl.md`.

Prerequisite: the **screaming-frog** skill (`skills/screaming-frog/SKILL.md`). Read it if you
don't yet know the tool names (`sf_*`) and the limitations.

## Inputs

- `output/intake-brief.md` — domain, crawl mode (headless vs. GUI), scope limits.

## Procedure (summary — details in the task)

1. **Validate the connection** with `sf_list_crawls`. If it fails, stop and instruct the user
   (is the app open? v24+? license? Configuration → MCP Server enabled?). Do **not** estimate data.
2. **Start the crawl** according to the mode defined in the brief:
   - **Headless:** `sf_crawl(url=...)` with the applicable scope limits.
   - **GUI/JS:** the user ran the crawl in the GUI; load it with `sf_load_crawl`.
3. **Monitor** with `sf_crawl_progress` until 100% (large sites take minutes — warn the user).
4. **Export the key reports** (`sf_list_available_reports` → `sf_generate_report`) and the
   raw data (`sf_export_seo_element_urls` / `sf_generate_bulk_export`) to
   `output/crawl-export/`.
5. **Record the crawl summary** (URLs found, % by response code, time) in
   `output/crawl-export/crawl-summary.md`.

## Implicit Human Checkpoint

If the crawl exceeds the scope limits or the site requires JS rendering not anticipated in the brief,
**pause and confirm with the user** before continuing — don't waste time/bandwidth.

## Expected Output

- `output/crawl-export/` with the Screaming Frog reports and raw exports.
- `output/crawl-export/crawl-summary.md` with the crawl numbers.

Proceed to Step 03 (Crawl Analysis).
