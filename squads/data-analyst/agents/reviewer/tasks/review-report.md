---
task: "review-report"
order: 1
agent: reviewer
input: "analysis-report.md (complete, with analysis + recommendations)"
output: "review-feedback.md with outcome, score, and feedback"
---

# Task: Report Quality Review

## Process

1. **Check the 6 Veto Conditions** (from `pipeline/data/quality-criteria.md`):
   - [ ] A table without a comparison column (prior period or benchmark)?
   - [ ] A recommendation without supporting data?
   - [ ] Correlation presented as causation ("caused", "resulted in", "led to")?
   - [ ] Vague qualifiers ("significant", "good", "reasonable", "quite")?
   - [ ] A suggestion to imitate a competitor without differentiation?
   - [ ] Paid traffic ROAS without a cross-reference to GA4?

   If any veto is found → reject immediately, list the vetoes with their location.
   Do not proceed to scoring.

2. **Apply the quality checklist** (5 categories) and score each category from 0-3:
   - 0 = absent / critical errors
   - 1 = partial / inaccuracies
   - 2 = present / correct
   - 3 = excellent / rigorous

3. **Calculate the weighted score**:
   - Structure and completeness: score × 1 = max 3
   - Metric accuracy: score × 1.5 = max 4.5
   - Insight quality: score × 1.5 = max 4.5
   - Recommendation quality: score × 2 = max 6
   - Analytical integrity: score × 1 = max 3
   Total: max 21 points × weights = max 30

4. **Determine the outcome**:
   - Score ≥ 24/30 (≥80%): APPROVED
   - Score < 24/30 (<80%): REJECTED

5. **If rejected**: write specific feedback with a location for each failure.
6. **If approved**: record strengths and any non-blocking suggestions.

## Output Format

```yaml
type: quality_review
result: "APPROVED / REJECTED"
score: 27
score_max: 30
score_pct: "90%"
veto_conditions_found: []
category_scores:
  structure: {raw: 3, weight: 1, weighted: 3}
  metric_precision: {raw: 3, weight: 1.5, weighted: 4.5}
  insight_quality: {raw: 3, weight: 1.5, weighted: 4.5}
  recommendation_quality: {raw: 3, weight: 2, weighted: 6}
  analytical_integrity: {raw: 3, weight: 1, weighted: 3}
feedback:
  critical: []
  improvements: []
  strengths: []
```

## Output Example

```markdown
# Quality Review — 2026-03-01

## Outcome: APPROVED ✅

## Score: 26/30 (87%)

## Veto Conditions: None

## Checklist

### Structure and Completeness — 3/3
- ✅ Executive summary with 3 independent bullets
- ✅ All standard sections present
- ✅ Recommendations ordered by priority (P1 first)

### Metric Accuracy — 4/4.5
- ✅ All changes to one decimal place
- ✅ Anomalies marked with a status (🔴/⚠️/✅)
- ⚠️ GA4 attribution lookback window mentioned but not specified (suggestion: add "30 days")

### Insight Quality — 4/4.5
- ✅ All 5 insights with data + implication + suggests
- ✅ Confidence levels assigned with justification
- ⚠️ Insight 4 has "High" confidence but is based on 2 periods — "Medium" would be more accurate

### Recommendation Quality — 6/6
- ✅ 4 recommendations within the limit
- ✅ All with the 6 mandatory fields filled in
- ✅ Impact quantified in 4 of 4
- ✅ Specific and actionable next steps

### Analytical Integrity — 3/3
- ✅ Complete methodology with period, sources, attribution models, limitations
- ✅ ROAS cross-referenced with GA4 and the gap documented
- ✅ No correlation as causation

## Suggestions (did not block approval)

1. Insight 4: change confidence from "High" to "Medium" (2 periods, not 3+)
2. Methodology: specify the GA4 lookback window (e.g., "30-day click, 1-day view")
```

## Quality Criteria

- [ ] Veto conditions checked before any scoring
- [ ] Score calculated with the correct weights
- [ ] Rejection feedback includes the exact location and a correction instruction for each failure
- [ ] Outcome stated unambiguously (APPROVED or REJECTED)

## Veto Conditions

- Approving a report with any veto condition present → reject and re-run the review
- Calculating the score without applying weights → redo with the correct weights
