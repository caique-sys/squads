---
step: "06"
name: "Quality Review"
type: agent
agent: reviewer
inputFile: squads/data-analyst/output/analysis-report.md
on_reject: step-04
---

# Quality Review — Renata Revisão

## Context

Read:
1. `output/analysis-report.md` — the complete report with analysis + strategy
2. `pipeline/data/quality-criteria.md` — the required checklist and scoring scale
3. `pipeline/data/anti-patterns.md` — mistakes to identify in the report

---

## Execution Instructions

### Task: review-report

**Phase 1 — Checking Veto Conditions**
Before any scoring, check the 6 automatic veto conditions:
1. Data without comparison (a table missing a previous-period or benchmark column)?
2. Recommendations without supporting data?
3. Correlation presented as causation?
4. Vague qualifiers ("significant", "good", "reasonable")?
5. A suggestion to imitate a competitor without differentiation?
6. Paid-traffic ROAS not cross-referenced with GA4?

If ANY veto condition is found → reject immediately with specific feedback.

**Phase 2 — Quality Checklist**
Apply the complete checklist from `quality-criteria.md` (5 categories, 20+ criteria).
Mark each item as ✅ passed / ❌ failed / ⚠️ partial.

**Phase 3 — Weighted Scoring**
Calculate the total score using the scoring scale in `quality-criteria.md`:
- Structure and completeness (1x)
- Metric accuracy (1.5x)
- Insight quality (1.5x)
- Recommendation quality (2x)
- Analytical integrity (1x)

**Minimum score for approval: 80% (≥ 24 of 30 weighted points)**

**Phase 4 — Decision**
- Score ≥ 80%: APPROVED → advance to Step 07
- Score < 80%: REJECTED → return to Step 04 with detailed feedback

---

## Output

Save the result in `output/review-feedback.md`:

```markdown
# Quality Review — [Date]

## Result: [APPROVED ✅ / REJECTED ❌]

## Score: [X / 30 points] ([Y%])

## Veto Conditions: None / [list of veto conditions found]

## Quality Checklist
[table with each item marked]

## Score by Category
| Category | Weight | Score (0-3) | Weighted |
|----------|--------|-------------|----------|

## Feedback for Revision (if rejected)
[specific list of what needs to be fixed, with its location in the report]
```

If APPROVED: do not modify `analysis-report.md`. Advance to Step 07.
If REJECTED: include the feedback in the output and return to Step 04.
