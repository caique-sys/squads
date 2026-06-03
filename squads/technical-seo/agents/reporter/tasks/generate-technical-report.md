---
task: "generate-technical-report"
order: 1
agent: reporter
input: "crawl-issues.md + gsc-analysis.md + priority-matrix.md + fix-log.md + crawl-summary.md"
output: "output/technical-report.md"
---

# Task: Technical SEO Report Generation

## Process

1. **Build the report** in the standard structure (from `reporter.custom.md`):
   Executive Summary → Critical Errors (P1) → High Errors (P2) → Performance (CWV) →
   Indexing → Fixes Implemented → Technical Roadmap (30/60/90).

2. **Technical health score** at the top: **Critical / Needs Attention / Good / Excellent**,
   with a one-line justification — the client needs a quick gauge.

3. **Re-audit:** if there's an `output/` from a previous audit, compare — errors resolved,
   new errors, overall trend.

4. **Actionable roadmap:** always end with the **next 3 concrete actions** (for the client
   or for the squad itself to execute).

5. Pull real numbers from `crawl-summary.md` and what was actually fixed from `fix-log.md`.

## Output Format

```yaml
type: technical_report
domain: "https://domain.com"
date: "YYYY-MM-DD"
health_score: "Critical | Needs Attention | Good | Excellent"
top_issues: ["[3]"]
fixes_applied: ["[3]"]
roadmap:
  d30: ["[action]"]
  d60: ["[action]"]
  d90: ["[action]"]
next_3_actions: ["[action]"]
```

## Output Example

```markdown
# Technical SEO Audit — client.com — 2026-06-03

## Executive Summary
**Technical health: Needs Attention.** 12 commercial categories were out of the index
(accidental noindex) and 47 redirect chains were diluting equity. Crawl of 2,126 URLs.

**Top 3 issues:** noindex on categories · 4xx with backlinks · poor mobile LCP.
**Top 3 fixes:** noindex removed · direct redirects · alt text on the 47 commercial pages.

## Critical Errors (P1)
| Error | Pages | Impact | Status |
|---|---|---|---|
| Noindex on categories | 12 | Direct loss of traffic | Fixed |

## Performance (Core Web Vitals)
LCP mobile "Poor" on 12 pages → recommend image optimization (P2).

## Indexing
Valid 1,640 · Excluded 980 (410 due to canonical — being fixed).

## Fixes Implemented
See fix-log: 2 applied, 4 recommended to the client's dev team.

## Technical Roadmap
- **30d:** fix duplicate canonicals, optimize mobile LCP.
- **60d:** review crawl budget (the ?sort= parameter).
- **90d:** comparative re-audit.

## Next 3 Actions
1. Apply the 4 recommended fixes. 2. Submit the updated sitemap in GSC.
3. Schedule a re-audit in 90 days.
```

## Quality Criteria

- [ ] Technical health score with justification at the top
- [ ] Errors by priority with a status column
- [ ] The fixes section reflects the real fix-log
- [ ] 30/60/90 roadmap + next 3 concrete actions
- [ ] Comparison with the previous audit (if a re-audit)

## Veto Conditions

- A report without a health score → add one
- A report without 3 actionable next actions → add them
