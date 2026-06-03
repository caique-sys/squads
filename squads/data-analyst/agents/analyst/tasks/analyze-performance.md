---
task: "analyze-performance"
order: 1
agent: analyst
input: "analysis-focus.md (user data + question) + collected-data.md (benchmarks)"
output: "Performance by Channel and Insights sections in analysis-report.md"
---

# Task: Performance Analysis by Channel

## Process

1. **Check the active sources** in `analysis-focus.md`. For each active source, run the corresponding analysis:
   - Social media → calculate ER, save rate, follower growth, CTR
   - GA4 → calculate engagement rate, avg. engagement time, conversions, channel breakdown
   - GSC → calculate clicks, impressions, CTR, position — identify opportunity queries
   - Paid → calculate ROAS (platform + GA4), CPA, CTR, Frequency (if Meta Ads)

2. **Build a performance table** for each active channel with columns:
   Metric | Current | Previous | Change | Benchmark | Status (✅/⚠️/🔴)

3. **Calculate changes** to one decimal place. Classify:
   - 🔴 Critical: >±25%
   - ⚠️ Watch: ±10-25%
   - ✅ Stable/Good: <±10%

4. **Identify the top 3 and bottom 3** in each channel where applicable:
   - Social: by ER of individual posts
   - SEO: by CTR change across queries
   - Paid: by CPA per campaign/creative

5. **Synthesize 4-6 insights** in the mandatory format:
   ```
   **[Insight]:** [data point with number and change]
   **Implication:** [what it means for the business]
   **Suggests:** [direction of action]
   **Confidence:** [High/Medium/Low] — [justification]
   ```

## Output Format

```yaml
type: performance_analysis
period: "[period analyzed]"
channels_analyzed:
  - social_media
  - ga4_gsc
  - paid_traffic
tables:
  social_media: "[markdown table]"
  ga4: "[markdown table]"
  gsc: "[markdown table]"
  paid: "[markdown table]"
top_performers:
  - channel: social
    metric: ER
    items: ["post A: 9.4%", "post B: 8.1%", "post C: 7.2%"]
bottom_performers:
  - channel: social
    metric: ER
    items: ["post X: 1.2%", "post Y: 1.8%", "post Z: 2.1%"]
insights:
  - id: 1
    finding: "[specific data point]"
    implication: "[business impact]"
    suggests: "[direction of action]"
    confidence: "High/Medium/Low"
    confidence_reason: "[justification]"
```

## Output Example

```markdown
## Social Performance — Instagram (Feb vs. Jan 2026)

| Metric | Feb 2026 | Jan 2026 | Change | Industry Benchmark | Status |
|---------|----------|----------|----------|-----------------|--------|
| ER (by Reach) | 4.8% | 3.8% | **+26.3%** | 3-6% (1K-10K) | ✅ Good |
| Save Rate | 2.1% | 1.6% | +31.2% | 1-3% | ✅ Good |
| CTR (bio link) | 1.2% | 1.4% | -14.3% | 0.8-2% | ⚠️ Watch |
| Total Reach | 58,400 | 52,100 | +12.1% | — | ✅ Good |

**Top Post:** "7 AI prompts" — ER 9.4%, Saves 180

## Insight 1

**Educational carousels about AI have an ER 2.2x above the account average.**
The average ER of the 3 AI carousel posts was 8.2% vs. 3.8% overall.
Average save rate on those posts: 4.3% vs. 1.6% overall — a pattern over 8 consecutive weeks.
**Implication:** The audience considers this content to have lasting value.
**Suggests:** Increase the frequency of educational AI carousels.
**Confidence:** High — 8 consecutive weeks, corroborated by save rate.
```

## Quality Criteria

- [ ] All tables have an industry benchmark column
- [ ] All changes have a status classification (✅/⚠️/🔴)
- [ ] Top 3 and bottom 3 identified where applicable
- [ ] 4-6 insights with a complete structure (data + implication + suggests + confidence)
- [ ] No vague qualifier present

## Veto Conditions

- A table without a comparison column (prior period or benchmark) → add one before proceeding
- An insight without an explicit business implication → rewrite with the mandatory "Implication:"
