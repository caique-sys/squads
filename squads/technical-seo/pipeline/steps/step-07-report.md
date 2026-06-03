---
step: "07"
name: "Technical SEO Report"
type: agent
agent: reporter
outputFile: squads/technical-seo/output/technical-report.md
---

# Step 07: Technical SEO Report

## For the Pipeline Runner

Activate **Tereza Técnica** (📄) to consolidate the crawl, GSC, and fixes into a clear
technical report, with a health score, prioritized errors, and a roadmap.

Run the task: `agents/reporter/tasks/generate-technical-report.md`.

## Inputs

- `output/crawl-issues.md`
- `output/gsc-analysis.md`
- `output/priority-matrix.md`
- `output/fix-log.md`
- `output/crawl-export/crawl-summary.md` (crawl numbers)

## Procedure (summary — details in the task)

1. Build the report in the standard structure (Executive Summary → P1 → P2 → CWV → Indexing →
   Fixes Implemented → 30/60/90 Roadmap).
2. Assign a **technical health score** (Critical / Needs Attention / Good / Excellent)
   with justification.
3. If it's a re-audit, **compare against the previous one** (errors resolved, new ones, trend).
4. End with the **next 3 concrete actions**.

## Expected Output

`output/technical-report.md` — a client-ready report, with a quick gauge and an actionable
roadmap.

Proceed to Step 08 (Close ClickUp Task).
