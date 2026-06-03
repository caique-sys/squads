---
step: "03"
name: "Crawl Analysis"
type: agent
agent: crawler
outputFile: squads/technical-seo/output/crawl-issues.md
---

# Step 03: Crawl Analysis

## For the Pipeline Runner

Activate **Carlos Crawler** (🕷️) to analyze the data exported in Step 02 (or a Screaming Frog
CSV provided by the user as a fallback), classifying every technical error by severity
(P1–P4) and business impact.

Run the task: `agents/crawler/tasks/analyze-crawl.md`.

## Inputs

- `output/crawl-export/` — reports and exports from Step 02.
- `output/crawl-export/crawl-summary.md` — crawl numbers.
- (fallback) a Screaming Frog CSV export pasted by the user.

## Procedure (summary — details in the task)

1. Work through the agent's **Technical Error Checklist** (P1 critical → P4 backlog).
2. For each error found: count the affected pages and **contextualize it with business value**
   (e.g., "47 of the 342 images without alt text are on product pages that rank for commercial
   keywords — prioritize those 47").
3. Identify **crawl budget** problems on large sites (parameters, faceted nav, duplication).
4. Consolidate into `output/crawl-issues.md` with errors grouped by priority.

## Expected Output

`output/crawl-issues.md` — a table of errors by priority (P1–P4), each with affected pages,
impact, and examples. Don't dump everything into a single table without prioritization.

Proceed to Step 04 (GSC Analysis) — which can run in parallel, since it depends only on Step 01.
