---
step: "04"
name: "Performance Analysis and Insights"
type: agent
agent: analyst
inputFile: squads/data-analyst/output/analysis-focus.md
---

# Performance Analysis — Murilo Métricas

## Context

Read:
1. `output/analysis-focus.md` — focus, time period, business question, data provided by the user
2. `output/collected-data.md` — benchmarks and competitive data collected by Cláudia
3. `pipeline/data/domain-framework.md` — operational analysis framework
4. `pipeline/data/quality-criteria.md` — quality criteria and per-channel benchmarks
5. `pipeline/data/anti-patterns.md` — mistakes to avoid
6. `pipeline/data/output-examples.md` — examples of the expected delivery standard

---

## Execution Instructions

### Task 1: analyze-performance

Run a complete performance analysis following the 6-phase framework:

**Phase 1 — Context:**
Define the exact scope of the analysis based on `analysis-focus.md`. Record the central business question that the analysis must answer.

**Phase 2 — Data validation:**
Check the consistency of the data provided. Flag any inconsistencies (e.g., a discrepancy between GA4 and GSC). Document limitations.

**Phase 3 — Pattern and anomaly analysis:**
For each available channel, calculate variations and classify movements:
- >±25% = Critical (🔴)
- ±10% to ±25% = Attention (⚠️)
- <±10% = Stable (✅)

Identify the top 3 and bottom 3 performers in each channel.

**Phase 4 — Benchmarking:**
Compare each key metric against: (a) the previous period, (b) the collected industry benchmark.
Use structured tables with columns: Metric | Current | Previous | Variation | Benchmark | Status.

**Phase 5 — Insight synthesis:**
Produce 4-6 insights following the required structure:
```
**[Insight]:** [specific data point with a number]
**Implication:** [what it means for the business]
**Suggests:** [direction for action]
**Confidence:** [High/Medium/Low] — [rationale]
```

### Task 2: benchmark-analysis

Deepen the competitive and benchmark analysis:
- Compare the client against the competitors collected by Cláudia
- Identify gaps and advantages along each dimension
- Calculate estimated Share of Voice where the data allows

---

## Output

Save the complete analysis in `output/analysis-report.md` following the standard report structure
in `domain-framework.md`. The report must include all sections:
Executive Summary, Performance by Channel, In-Depth Insights, Competitive Analysis (if applicable).
