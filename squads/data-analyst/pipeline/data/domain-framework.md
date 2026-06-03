# Domain Framework — Data Intelligence Hub

## Operational Framework for Digital Marketing Data Analysis

This document defines the complete operational framework that governs how the Data Intelligence Hub
conducts analyses, interprets data, and generates strategies.

---

## Fundamental Principle: Data without context is noise; interpreted data is intelligence.

Every analysis must answer three questions in order:
1. **What happened?** — the descriptive data
2. **Why does it matter?** — the business implication
3. **What should we do?** — the recommended action with priority and confidence

---

## 6-Phase Analysis Framework

### Phase 1 — Problem Definition and Context Gathering

Before touching the data, define:
- What is the business question we are answering?
- Which data sources are available? (Social, GA4, GSC, Paid, Competitor)
- What is the analysis period? (mandatory comparison: current vs. prior period)
- What are the primary and secondary KPIs?
- What strategic objective does this analysis serve?

### Phase 2 — Data Collection and Validation

- Organize data by source into comparative tables
- Validate consistency across sources (e.g., GA4 sessions vs. GSC clicks — a divergence >15% requires investigation)
- Identify missing data and document it as a methodological limitation
- Verify integrity: excessive sampling, inconsistent attribution windows, zeroed-out data

### Phase 3 — Pattern and Anomaly Analysis

- For each key metric: calculate the change vs. the prior period AND vs. the industry benchmark
- Classify movements:
  - **>+25% or >-25%** = critical anomaly (investigate root cause)
  - **+10% to +25% or -10% to -25%** = significant trend (monitor closely)
  - **-10% to +10%** = stability (the context of other indicators determines the action)
- Identify correlations across channels (e.g., a drop in organic + an increase in direct may indicate a tracking problem)
- Map the top 3 and bottom 3 performers in each category

### Phase 4 — Contextual Benchmarking

Compare each metric against at least two of the three baselines:
- **Historical Baseline**: the same period of the prior year + the immediately preceding period
- **Industry Baseline**: industry benchmarks for the relevant tier and vertical
- **Goal Baseline**: defined objectives or internal OKRs

| Position vs. All Baselines | Classification | Action |
|-------------------------------|--------------|------|
| Above all baselines | Excellent — investigate the cause and replicate |
| Above 2 of 3 baselines | Good — maintain with incremental adjustments |
| Below 2 of 3 baselines | Watch — recommend a strategy adjustment |
| Below all baselines | Critical — recommend immediate action |

### Phase 5 — Insight Synthesis

Each insight must follow the mandatory structure:
```
**[Insight]:** [What happened with the data — a specific data point with a number]
**Implication:** [What it means for the business]
**Suggests:** [Recommended direction of action]
**Confidence:** [High/Medium/Low] — [justification based on sources and periods]
```

Limit to 4-6 insights per analysis. More than that dilutes focus.

### Phase 6 — Strategy and Recommendation Generation

Each recommendation must include:
- **Action**: what to do, expressed as a clear directive
- **Expected Impact**: a quantified result when possible
- **Confidence Level**: High/Medium/Low with justification
- **Implementation Effort**: Low (<2h), Medium (2-8h), High (8h+)
- **Priority**: High/Medium/Low (the intersection of impact and confidence)

Limit of 3-5 prioritized recommendations. Order by: impact × confidence / effort.

---

## Prioritization Decision Matrix

| Impact | Confidence | Effort | Priority |
|---------|-----------|---------|------------|
| High | High | Low | **P1 — Do immediately** |
| High | High | High | **P2 — Plan for the next cycle** |
| High | Medium | Low | **P2 — Validate and execute** |
| High | Low | Any | **P3 — Validate first** |
| Medium | High | Low | **P2 — Execute in parallel** |
| Low | Any | High | **P4 — Backlog** |

---

## Confidence Levels (Objective Criteria)

- **High Confidence**: 3+ data sources agree, a consistent trend over 3+ consecutive periods, a sample volume ≥ a relevant statistical threshold
- **Medium Confidence**: 2 sources agree, a trend over 2 periods, or a moderate sample volume
- **Low Confidence**: a single source, a single period, low volume, or contradictory signals across sources

Never present a Low Confidence recommendation with the same visual weight as a High Confidence one.

---

## Standard Output Report Structure

```
# Analysis: [Scope] — [Period]

## Executive Summary (exactly 3 bullets)
- Main insight with a number and implication
- Second critical finding with data and recommended action
- The highest-risk or highest-opportunity KPI with a next step

## Performance by Channel/Source

### [Channel 1]: [Source name]
| Metric | Current Period | Prior Period | Change | Benchmark | Status |

### [Channel 2]...

## In-Depth Insights (4-6 maximum)
1. **[Insight Title]** — [data + implication + suggestion + confidence]

## Competitive Analysis (if applicable)
| Dimension | Us | Competitor A | Competitor B | Opportunity |

## Strategic Recommendations (3-5 prioritized)
1. **[Action]** — Priority: [P] | Confidence: [C] | Effort: [E]
   [Description + expected impact]

## Methodology
- Period analyzed:
- Data sources:
- Sample size / limitations:
- Attribution models used:
```

---

## Mandatory Technical Vocabulary

The squad must use marketing-data-expert terminology. Mandatory terms:

**Social Media:** Engagement Rate (ER by Reach), Save Rate, Share Rate, Content Half-Life, Follower Growth Velocity, Organic Reach, Algorithm Distribution

**GA4/GSC:** Engaged Sessions, Engagement Rate (GA4), Striking Distance Keywords, Core Web Vitals (LCP/INP/CLS), Conversion Event, Attribution Model, Data-Driven Attribution

**Paid Traffic:** ROAS, Blended ROAS, CPA, Quality Score, Impression Share, Lost IS, Creative Fatigue, Frequency, Attribution Window, Incrementality

**Competitor Analysis:** Share of Voice (SOV), Domain Rating (DR), Link Gap, Content Velocity, Auction Insights, Outranking Share, Positioning Map
