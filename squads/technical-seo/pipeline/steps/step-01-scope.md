---
step: "01"
name: "Technical Scope Definition"
type: checkpoint
outputFile: squads/technical-seo/output/intake-brief.md
---

# 🛑 Checkpoint: Technical Scope Definition

## For the Pipeline Runner

This checkpoint gathers everything the following steps need **before** the crawl starts.
Carlos Crawler (Step 02 — crawl execution and Step 03 — analysis) and Giovana GSC
(Step 04) depend on these answers. Do not proceed without them.

---

## Squad Context

**Technical SEO** is **{company_name}**'s technical SEO team. It identifies and fixes
errors that hold back organic growth, combining a real crawl of the site (Screaming Frog)
with data from Google Search Console.

---

## Questions for the User

**1. What domain (or subdomain/section) should be audited?**
E.g., `https://www.client.com` — specify the protocol and whether subdomains should be included.

**2. What type of audit is this?**
1. Full audit (whole-site crawl + GSC)
2. Focused audit (a specific section/directory)
3. Re-audit (compare against a previous audit in `output/`)

**3. Does the site rely on JavaScript to render content?** (decisive for the crawl)
- **No / server-side site** → I can run the crawl headless directly via MCP (`sf_crawl`).
- **Yes / SPA (React, Vue, client-side Next), faceted navigation, or logged-in area** →
  the headless crawl uses the default config **without** JS rendering. In that case, ask the user to
  **configure and run the crawl in the Screaming Frog GUI** (with JS Rendering enabled) and save
  the `.seospider` file; Step 02 then loads it via `sf_load_crawl`.

**4. Are there any scope limits?**
A URL cap, excluded parameters/directories, or a staging crawl behind auth?

**5. Do you have Screaming Frog connected?** (required for Step 02)
Confirm: SEO Spider **v24+**, an active paid license, **Configuration → MCP Server** enabled,
and the app **open**. Step 02 validates the connection with `sf_list_crawls` before crawling.
If you don't, the squad can operate with a manual Screaming Frog CSV export as a fallback.

**6. Do you have Google Search Console exports?** (for Step 04)
Performance, Coverage/Indexing, Core Web Vitals — CSV or screenshot. Optional but recommended.

**7. Does this audit have a ClickUp task?** (optional)
Provide the ID (`app.clickup.com/t/[ID]`) so the pipeline can close it at the end. Otherwise, `skip`.

---

## Pipeline Runner Action

1. Record the answers.
2. Determine the **crawl mode** (headless `sf_crawl` vs. GUI + `sf_load_crawl`) from answer 3.
3. Save to `output/intake-brief.md` in the format below.
4. Proceed to Step 02 (Carlos Crawler — Crawl Execution).

## Save Format

```markdown
# Intake Brief — Technical SEO

**Domain:** [url + subdomain scope]
**Audit type:** [full / focused / re-audit]
**JS rendering required:** [yes/no]
**Crawl mode:** [headless sf_crawl | GUI + sf_load_crawl]
**Scope limits:** [URL cap / exclusions / staging]
**Screaming Frog connected:** [yes/no — version/license confirmed?]
**GSC data available:** [yes/no — which reports]
**ClickUp task_id:** [id or "skip"]
```
