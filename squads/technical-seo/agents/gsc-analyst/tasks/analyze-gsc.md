---
task: "analyze-gsc"
order: 1
agent: gsc-analyst
input: "GSC CSV exports (Performance, Coverage, Enhancements, Core Web Vitals)"
output: "output/gsc-analysis.md"
---

# Task: Google Search Console Analysis

## Process

1. **Indexing Coverage.** Valid vs. excluded vs. error pages. Flag patterns
   of unintended exclusion. "Discovered — currently not indexed" at scale → crawl budget
   or quality. "Duplicate without user-selected canonical" → a canonical problem.

2. **Performance (Clicks, Impressions, CTR, Position).**
   - Queries with **>500 impressions and CTR <3%** → a title/meta description opportunity.
   - Queries in **position 8–15** → an opportunity to push to top 5 with a content improvement.
   - Sudden click drops on specific pages → algorithm or cannibalization.

3. **Core Web Vitals.** Pages "Poor" on LCP/INP/CLS → escalate to Felipe Fix urgently.
   Identify whether it's mobile-specific or also affects desktop.

4. **Mandatory correlation:**
   - Clicks down + impressions **up** = a **CTR** problem (titles).
   - Clicks down + impressions **down** = a **ranking** problem (content/links).

5. **Enhancements / Rich Results.** Don't ignore structured data, breadcrumbs, FAQ — rich results
   increase CTR.

6. **Trend > snapshot.** Compare equivalent periods (week/week, month/month YoY) to
   eliminate seasonality. Don't raise alarms over 1–2 days (GSC's natural delay and volatility).

## Output Format

```yaml
type: gsc_analysis
period: "[period compared]"
indexing:
  valid: 0
  excluded: 0
  errors: 0
  unintended_exclusions: ["[pattern]"]
ctr_opportunities:
  - query: "[query]"
    impressions: 0
    ctr: "0%"
    position: 0
push_opportunities:
  - query: "[query]"
    position: 0
core_web_vitals:
  poor: ["[url]"]
  device: "mobile | desktop | both"
correlations: ["[clicks×impressions insight]"]
```

## Output Example

```markdown
## Indexing
Valid: 1,640 · Excluded: 980 · Errors: 23
⚠️ 410 pages "Duplicate without canonical" — a canonical problem (escalate P2).

## CTR Opportunities (>500 impr., CTR <3%)
| Query | Impressions | CTR | Position |
|---|---|---|---|
| "japan rail pass price" | 8,200 | 2.1% | 4.3 |
→ Rewrite the title/meta to raise CTR without touching the ranking.

## Push to Top 5 (position 8–15)
| Query | Position |
|---|---|
| "is jr pass worth it" | 11.2 |

## Core Web Vitals
12 pages with LCP "Poor" (mobile) — escalate to Felipe Fix.

## Correlation
Page /blog/x: clicks −38% with impressions +12% → a CTR problem, not a ranking one.
```

## Quality Criteria

- [ ] Indexing broken down into valid/excluded/error with unintended patterns
- [ ] CTR and push opportunities separated with numbers
- [ ] CWV with device and escalation to the fixer
- [ ] Clicks×impressions correlation applied
- [ ] Equivalent periods compared

## Veto Conditions

- Raising alarms over 1–2 days of data → use stable windows
- Treating a page in position 50+ as "indexed and fine" → mark it as an opportunity
