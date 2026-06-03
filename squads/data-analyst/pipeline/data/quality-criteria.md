# Quality Criteria — Data Intelligence Hub

## Quality Criteria for Analysis Reports

This document defines the criteria that EVERY analysis produced by the Data Intelligence Hub
must satisfy before being delivered.

---

## Quality Checklist (mandatory for the Reviewer)

### Structure and Completeness

- [ ] The executive summary contains exactly 3 bullets with a business implication
- [ ] The executive summary can be read independently without the full report
- [ ] All sections of the standard report are present (performance, insights, recommendations, methodology)
- [ ] Recommendations are ordered by priority (P1 first, P4 last)
- [ ] The methodology section specifies the period, sources, attribution models, and limitations

### Metric Accuracy

- [ ] Every metric has at least one comparison column (prior period, benchmark, or goal)
- [ ] All percentage changes use one decimal place consistently (e.g., 12.3%, not "~12%")
- [ ] Anomalies (>25% change) are explicitly flagged as critical
- [ ] No metric is presented as a raw number without narrative context

### Insight Quality

- [ ] Each insight contains: what happened + the business implication + what it suggests
- [ ] No insight begins with vague qualifiers ("significant", "good performance", "relatively")
- [ ] Every insight has a confidence level assigned (High/Medium/Low) with justification
- [ ] Maximum of 6 insights per report — priority over volume

### Recommendation Quality

- [ ] Each recommendation includes all 5 fields: action, expected impact, confidence, effort, priority
- [ ] Expected impact is quantified where possible (not "improve engagement" but "+15% ER estimated")
- [ ] Minimum of 3, maximum of 5 recommendations per report
- [ ] No recommendation proposes copying a competitor — every recommendation must articulate differentiation

### Analytical Integrity

- [ ] Correlation is not presented as causation at any point in the report
- [ ] Paid platform data is compared with GA4 and the attribution discrepancy is documented
- [ ] Outliers (spikes, extreme drops) are investigated and classified: data error / external event / real trend
- [ ] Conflicting sources (when present) are both presented with their evidence

### Format

- [ ] All markdown tables render correctly with consistent columns
- [ ] No vague qualifiers: "significant", "good", "bad", "adequate", "quite", "relatively"
- [ ] Percentage numbers and monetary values have explicit units
- [ ] The report does not exceed 2,500 words in the main body (methodology and raw data can be an appendix)

---

## Quality Scoring Scale

The Reviewer scores the report before final approval:

| Criterion | Weight | Score (0-3) |
|----------|------|-------------|
| Structure and completeness | 1x | 0=absent, 1=partial, 2=present, 3=excellent |
| Metric accuracy | 1.5x | 0=critical errors, 1=inaccuracies, 2=correct, 3=rigorous |
| Insight quality | 1.5x | 0=superficial, 1=descriptive, 2=interpretive, 3=strategic |
| Recommendation quality | 2x | 0=absent, 1=generic, 2=actionable, 3=precise and prioritized |
| Analytical integrity | 1x | 0=serious failures, 1=inaccuracies, 2=solid, 3=impeccable |

**Minimum score for approval**: 80% of the maximum possible (≥ 24 of 30 weighted points)

**Score below 80%**: Return to the responsible agent with specific feedback and a list of failures.

---

## Automatic Rejection Thresholds (Veto Conditions)

The reviewer MUST reject the report automatically if any of the following conditions is true:

1. **Data without comparison**: any metrics table without at least one comparison column
2. **Recommendations without supporting data**: any recommendation that does not cite the metric or insight that originated it
3. **Correlation presented as causation**: use of "caused", "resulted in", "led to" without evidence from a controlled experiment
4. **Vague qualifiers**: the presence of "significant", "good performance", "reasonable", "relatively high" without a numerical data point
5. **Suggestion to imitate a competitor**: any recommendation that proposes replicating what a competitor does without articulating differentiation
6. **ROAS without cross-reference**: a paid traffic report that reports platform-only ROAS without cross-referencing GA4

---

## Reference Benchmarks by Channel

### Social Media

| Metric | Below Average | Average | Good | Excellent |
|---------|----------------|-------|-----|-----------|
| Instagram ER (by Reach, 10K-100K) | <1.5% | 1.5-3% | 3-6% | >6% |
| LinkedIn ER (by Reach) | <2% | 2-4% | 4-7% | >7% |
| Instagram Save Rate | <0.5% | 0.5-1.5% | 1.5-3% | >3% |
| Follower Growth Rate (monthly) | <0.3% | 0.3-0.8% | 0.8-2% | >2% |

### Web (GA4)

| Metric | Below | Average | Good | Excellent |
|---------|--------|-------|-----|-----------|
| Engagement Rate | <40% | 40-55% | 55-70% | >70% |
| Avg. Engagement Time (sessions) | <45s | 45s-2min | 2-4min | >4min |
| Conversion Rate (B2B leads) | <1% | 1-3% | 3-5% | >5% |

### SEO (GSC)

| Metric | Below | Average | Good | Excellent |
|---------|--------|-------|-----|-----------|
| Organic CTR (position #1) | <15% | 15-22% | 22-28% | >28% |
| Organic CTR (position #3-5) | <3% | 3-6% | 6-10% | >10% |

### Paid Traffic

| Metric | Below | Average | Good | Excellent |
|---------|--------|-------|-----|-----------|
| E-commerce ROAS | <2x | 2-3x | 3-5x | >5x |
| Google Search CTR | <2% | 2-5% | 5-10% | >10% |
| Google Quality Score | <4 | 5-6 | 7-8 | 9-10 |
| Meta Feed CTR | <0.5% | 0.5-1% | 1-2.5% | >2.5% |
