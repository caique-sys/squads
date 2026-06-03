---
task: "build-strategy"
order: 1
agent: strategist
input: "analysis-report.md (Murilo's insights) + analysis-focus.md (business objective)"
output: "Strategic Recommendations section in analysis-report.md"
---

# Task: Build a Data-Driven Strategy

## Process

1. **List all insights** identified by Murilo Métricas in `analysis-report.md`.
   For each insight, identify 1-2 actions it enables.

2. **Score each candidate action**:
   - Impact (1-5): how much does it move the critical KPIs?
   - Confidence (1-5): based on the confidence level of the source insight?
   - Effort (5-1 inverted): 5 = low effort, 1 = high effort
   - Final score = Impact × Confidence / (6 - Effort)

3. **Select the top 3-5** by score. In a tie: prefer lower effort.

4. **For each recommendation, write in the mandatory format**:
   ```
   **[N]. [Action in an imperative verb]**
   Priority: P[N] | Confidence: [High/Medium/Low] | Effort: [Low/Medium/High] (~Xh)
   Origin: [Insight N — the specific data point that generated this recommendation]
   [Description of what to do + justification based on the data]
   Expected impact: [quantified result or grounded estimate]
   Next step: [specific action that can be started within 48h]
   ```

5. **Check competitive differentiation**: for recommendations that respond to competitor data,
   reframe them as exploiting a gap, not imitation.

6. **Add a Methodology section** at the end of the report documenting the period, sources, attribution models, and limitations.

## Output Format

```yaml
type: strategy_recommendations
total_count: 4
recommendations:
  - id: 1
    title: "Clear action in an imperative verb"
    priority: "P1"
    confidence: "High"
    confidence_reason: "3 weeks of consistent pattern + benchmark corroborates"
    effort: "Medium"
    effort_hours: "4-6h"
    origin_insight: 2
    origin_data: "CTR fell 14.2% with stable impressions — a copy problem, not ranking"
    description: "Full description of the action"
    expected_impact: "+400-600 clicks/month estimated"
    next_step: "Specific action within 48h"
  - id: 2
    ...
```

## Output Example

```markdown
## Strategic Recommendations

**1. Optimize titles and meta descriptions for the 5 queries with >2K impressions and CTR <2.5%**
Priority: P1 | Confidence: High | Effort: Low (~3h)
Origin: Insight 2 — stable GSC impressions (+0.5%) with clicks falling 14.2%.
Ranking did not change (average position stable at 8.4). The problem is the SERP copy.
Expected impact: recovery of 400-600 clicks/month if average CTR rises from 2.7% to 3.2%.
Next step: Export the 5 queries from GSC today. Compare our titles with those of
competitors on the same SERPs. Write new versions by Thursday.

**2. Refresh Meta Ads creatives — 4 new creatives in 7 days**
Priority: P1 | Confidence: High | Effort: Medium (~6h of production)
Origin: Insight 3 — Frequency 4.2 + CTR -25% + CPA crossing the threshold (R$46.50 vs. target R$42).
A creative fatigue triad. Continuing without refreshing creatives will accelerate the ROAS decline.
Expected impact: CPA returning to R$35-38 within 2 weeks; Meta ROAS back to >3x.
Next step: Pause the 2 creatives with Frequency >4.5 today.
Brief 4 new creatives based on the top Instagram posts (AI carousels adapted for ads).
```

## Quality Criteria

- [ ] 3-5 recommendations in total
- [ ] Each recommendation includes all 6 mandatory fields (action, priority, confidence, effort, origin, next step)
- [ ] Expected impact quantified in at least 3 recommendations
- [ ] Every recommendation traced to a specific insight
- [ ] No recommendation proposes imitating a competitor

## Veto Conditions

- More than 5 recommendations → filter and keep only the top 5 by score
- A recommendation without traceability to an insight → identify the data point that grounds it or remove it
