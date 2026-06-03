---
task: "benchmark-analysis"
order: 2
agent: analyst
input: "analysis-report.md (partial) + collected-data.md (competitors)"
output: "Competitive Analysis section in analysis-report.md"
---

# Task: Benchmark Analysis and Competitive Positioning

## Process

1. **Check whether competitor data exists** in `collected-data.md`. If none is present, skip this task.

2. **Build a multi-dimensional comparative table** between the client and competitors for each available dimension:
   - Social: followers, estimated average ER, posting frequency
   - SEO/web: estimated DR, content volume, estimated traffic
   - Paid: ad presence (verifiable via search)
   - Estimated SOV on the most relevant queries

3. **Calculate estimated Share of Voice** for the most relevant keywords/queries when the data allows.

4. **Identify gaps (where the client is below a competitor)** and **advantages (where the client is above)**.

5. **Identify differentiation opportunities** — dimensions where no competitor is strong,
   or where the client has an unexploited advantage.

6. **Do not recommend imitating a competitor.** Every competitive analysis must result in identifying
   a gap to exploit, not a strategy to copy.

## Output Format

```markdown
## Competitive Analysis — [Date]

### Competitive Map

| Dimension | [Client] | [Competitor A] | [Competitor B] | Industry Benchmark |
|----------|-----------|-----------------|-----------------|-----------------|
| [Metric 1] | ... | ... | ... | ... |

### Gaps and Advantages

**Gaps (areas below competitors):**
1. [Gap 1]: [supporting data + implication]

**Advantages (areas above competitors):**
1. [Advantage 1]: [supporting data + how to exploit it]

**Differentiation Opportunities:**
1. [Opportunity]: [space not exploited by competitors + estimated potential]
```

## Output Example

```markdown
## Competitive Analysis — Mar 2026

### Competitive Map

| Dimension | GoodySEO | Agency X | Agency Y | Industry Benchmark |
|----------|----------|-----------|-----------|-----------------|
| IG Followers | 4,820 | 24,000 | 11,200 | — |
| Avg. IG ER (est.) | 4.8% | ~2.1% | ~2.9% | 3-5% |
| IG Posts/week | 4.5 | 7 | 5 | — |
| DR (Ahrefs est.) | 22 | 48 | 35 | 35 avg |

### Gaps

1. **Domain authority (DR)**: GoodySEO is 37% below the competitor average (22 vs. 35 avg). This means a lower ability to rank for competitive keywords without investing in link building.

### Advantages

1. **Qualitative engagement**: an ER of 4.8% is 2.3x higher than Agency X's ER (the follower leader). A smaller but more engaged audience — a quality-over-quantity differentiator.

### Differentiation Opportunities

1. **"SEO + AI" as its own category**: none of the competitors have quality content bridging SEO and AI automation. GoodySEO leads in SOV for this cluster (4.1% vs. a max of 2.8% among competitors).
```

## Quality Criteria

- [ ] The comparative table includes an industry benchmark column
- [ ] Gaps and advantages are evidenced by data, not opinion
- [ ] Opportunities articulate differentiation, not imitation
- [ ] No recommendation to "do the same as competitor X"

## Veto Conditions

- Presenting competitor data without citing a source → remove or mark as an estimate
- Recommending imitating a competitor's strategy → rewrite as a differentiation opportunity
