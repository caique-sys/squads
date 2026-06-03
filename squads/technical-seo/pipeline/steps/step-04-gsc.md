---
step: "04"
name: "Google Search Console Analysis"
type: agent
agent: gsc-analyst
outputFile: squads/technical-seo/output/gsc-analysis.md
---

# Step 04: Google Search Console Analysis

## For the Pipeline Runner

Activate **Giovana GSC** (📈) to analyze the Search Console data provided by the
user — indexing, performance, CTR, and Core Web Vitals. It depends only on Step 01, so it
can run **in parallel** with Steps 02/03.

Run the task: `agents/gsc-analyst/tasks/analyze-gsc.md`.

## Inputs

- GSC CSV exports (Performance, Coverage/Indexing, Enhancements, Core Web Vitals)
  from `intake-brief.md`. If missing, ask the user or mark the section as "no data".

## Procedure (summary — details in the task)

1. **Indexing coverage:** valid vs. excluded vs. error; patterns of unintended exclusion.
2. **Performance:** queries with >500 impressions and CTR <3% (title/meta opportunity);
   queries in position 8–15 (push to top 5); sudden drops (algorithm/cannibalization).
3. **Core Web Vitals:** pages "Poor" on LCP/INP/CLS → escalate to Felipe Fix; mobile vs. desktop.
4. **Correlate** signals (clicks down + impressions up = CTR; both down = ranking).

## Expected Output

`output/gsc-analysis.md` — indexing, CTR opportunities, push queries, and prioritized CWV
issues. Always comparing equivalent periods (avoid seasonality) and without raising alarms over
1–2 days of data.

When Steps 03 and 04 are complete, proceed to Step 05 (Prioritization).
