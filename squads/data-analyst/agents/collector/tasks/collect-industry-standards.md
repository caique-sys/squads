---
task: "collect-industry-standards"
order: 2
agent: collector
input: "analysis-focus.md — industry, period, business question"
output: "Market context section in collected-data.md"
---

# Task: Collect Industry Standards and Market Context

## Process

1. **Identify the relevant market context** for the analysis. Based on the industry and business question in `analysis-focus.md`, identify 1-2 industry trends or shifts that may be relevant.

2. **Search for recent reports (last 6 months)** that include digital performance data for the client's industry. Standard query: `"[industry] digital marketing report 2025"` + `"[industry] marketing trends 2026"`.

3. **Extract specific, measurable data** — not generic trends. E.g., "short-form video engagement grew 28% YoY in the professional services sector" (with a source).

4. **Check for recent platform or algorithm changes** relevant to the channels active in the analysis. E.g., Instagram algorithm changes, GA4 updates, Meta Ads news.

5. **Compile into a "Market Context" section** in bullet format with sources.

## Output Format

```markdown
## Market Context

### Relevant Trends — [Industry] — [Date]

- **[Trend 1]:** [specific data point with a number]
  Source: [Name] | URL: [link] | Date: [YYYY-MM]
  Confidence: [High/Medium/Low]

- **[Trend 2]:** [specific data point with a number]
  Source: ...

### Platform Changes (last 90 days)

- **[Platform]:** [specific change and its expected impact]
  Source: ...
```

## Output Example

```markdown
## Market Context

### Relevant Trends — B2B Digital Marketing — Mar 2026

- **Short-form video content (Reels/TikTok) grew 34% in organic reach in the professional services sector** vs. 2025. This suggests that video formats continue to gain algorithmic distribution.
  Source: Sprout Social Index 2026 | Date: 2026-01 | Confidence: Medium

- **Average Google Ads CPAs for B2B services rose 12% in 2025**, driven by increased auction competition.
  Source: WordStream Google Ads Benchmarks 2025 | Date: 2025-10 | Confidence: High

### Platform Changes

- **Instagram (Jan 2026):** the algorithm began weighting saves and shares via Direct Messages more heavily than likes in the organic distribution of feed posts. Impact: save rate and DM shares are more critical indicators of organic reach.
  Source: Meta for Creators Blog | Date: 2026-01 | Confidence: High
```

## Quality Criteria

- [ ] Only specific, measurable data (not generic trends)
- [ ] Each item has a source + URL + date
- [ ] Relevant platform changes are included when available
- [ ] Maximum of 5 trends — quality over quantity

## Veto Conditions

- Including "trends" without quantitative data → replace with concrete data or remove
- Citing a source without a URL → find the specific URL or remove
