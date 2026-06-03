---
task: "run-screaming-frog-crawl"
order: 1
agent: crawler
skill: screaming-frog
input: "intake-brief.md (domain, crawl mode, scope limits)"
output: "output/crawl-export/ (reports + raw exports) and crawl-summary.md"
---

# Task: Run Crawl with Screaming Frog (MCP)

This task uses the **screaming-frog** skill (`skills/screaming-frog/SKILL.md`) — the native MCP
server of SEO Spider v24+, SSE at `http://127.0.0.1:11435/mcp`. The tools are prefixed `sf_`.

## Process

1. **Validate the connection.** Call `sf_list_crawls`.
   - Returns (even an empty list) → bridge is active, proceed.
   - Error/timeout → **stop** and instruct the user, without inventing data:
     > Screaming Frog did not respond. Check: app **open**, **v24+**, active **paid license**,
     > and **Configuration → MCP Server** enabled (with the base directory pointing to the
     > project folder). Reopen it and let me know so I can try again.
   - If the user does not have SF, use the **CSV fallback** (see the end of this task).

2. **Choose the crawl mode** from `intake-brief.md`:
   - **Headless** (server-side site, no JS): `sf_crawl(url="https://domain.com")`,
     applying the brief's exclusions/URL limit. Remember: headless = **default** config,
     no JS rendering or custom extraction.
   - **GUI + load** (SPA/JS, faceted nav, or logged-in area): the user runs the crawl in the GUI
     with JS Rendering on and saves the `.seospider`; here use `sf_load_crawl(path=...)`.

3. **Monitor.** If started via `sf_crawl`, poll with `sf_crawl_progress` until 100%.
   Warn the user on large sites ("crawl in progress, ~N% — sites with 10k+ URLs take minutes").

4. **Discover reports.** Call `sf_list_available_reports` — never assume a report name
   exists; they vary by version/config.

5. **Export the key reports** with `sf_generate_report` (those that exist in the list), covering
   the issues that the analysis (Step 03) will prioritize:
   - `Response Codes:Client Error (4xx)` e `Response Codes:Server Error (5xx)`
   - `Response Codes:Redirection (3xx)` + `Redirect & Canonical Chains`
   - `Page Titles:Missing` / `Page Titles:Duplicate`
   - `Meta Description:Missing` / `Meta Description:Duplicate`
   - `H1:Missing` / `H1:Duplicate`
   - `Canonicals:Canonicalised` / `Canonicals:Missing`
   - `Directives:Noindex`
   - `Images:Missing Alt Text`
   - `Security:HTTP URLs` / certificate (when available)
   Save them all in `output/crawl-export/`.

6. **Export raw data** useful for correlation: `sf_export_seo_element_urls` (URLs by
   condition) and, if needed, `sf_generate_bulk_export` (e.g., all inlinks to map which
   pages link to the 4xx).

7. **Record the summary** in `output/crawl-export/crawl-summary.md`.

## Output Format

```yaml
type: crawl_execution
domain: "https://domain.com"
mode: "headless | gui-load"
js_rendering: false
crawl:
  urls_found: 0
  internal_html: 0
  response_codes:
    "2xx": 0
    "3xx": 0
    "4xx": 0
    "5xx": 0
  duration: "[mm:ss]"
exports:
  - "output/crawl-export/response-codes-4xx.csv"
  - "output/crawl-export/page-titles-missing.csv"
  # ...
notes: "[applied limits, JS rendering, anomalies]"
```

## Output Example

```markdown
# Crawl Summary — client.com — 2026-06-03

**Mode:** headless (sf_crawl) · **JS rendering:** no · **Duration:** 04:12

| Response Code | URLs |
|---|---|
| 2xx | 1,842 |
| 3xx | 213 (47 redirect chains) |
| 4xx | 68 |
| 5xx | 3 |

**Exports generated (output/crawl-export/):**
- response-codes-4xx.csv, response-codes-5xx.csv
- redirect-chains.csv, page-titles-missing.csv, page-titles-duplicate.csv
- meta-description-missing.csv, h1-missing.csv, canonicals-canonicalised.csv
- directives-noindex.csv, images-missing-alt.csv

**Anomalies:** 3 5xx errors concentrated in /api/* — confirm whether they should be in the crawl.
```

## Fallback (no Screaming Frog connected)

If the user does not have the SF MCP, ask for the **manual CSV export** from SEO Spider (or another
crawler) and go straight to the analysis in Step 03. Record in `crawl-summary.md` that the
crawl was external. Never replace the real crawl with web_fetch estimates without warning.

## Quality Criteria

- [ ] Connection validated with `sf_list_crawls` before crawling
- [ ] Correct crawl mode for the site type (JS → GUI/load, not headless)
- [ ] `sf_list_available_reports` called before generating reports
- [ ] Exports saved in `output/crawl-export/`
- [ ] `crawl-summary.md` with response code counts and a list of exports

## Veto Conditions

- Reporting crawl data **without** having validated the connection → redo with `sf_list_crawls` first
- Running `sf_crawl` headless on a JS-dependent site and treating missing content as an error → confirm
  the need for JS rendering first
- Replacing the crawl with estimates without warning the user → forbidden
