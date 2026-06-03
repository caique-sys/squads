---
task: "collect-competitor-benchmarks"
order: 1
agent: collector
input: "analysis-focus.md — active data sources, client industry, competitors mentioned"
output: "Industry benchmarks and competitor data section in collected-data.md"
---

# Task: Collect Industry Benchmarks and Competitor Data

## Process

1. **Read `output/analysis-focus.md`** and extract: (a) active data sources, (b) the client's industry/vertical, (c) size tier (followers, estimated traffic), (d) URLs of competitors mentioned.

2. **For each active channel, search for industry benchmarks** using WebSearch:
   - Social Media: query `"[industry] instagram engagement rate benchmark 2025"` + `"[industry] social media benchmarks report 2025"`
   - GA4/GSC: query `"GA4 engagement rate benchmark [industry] 2025"` + `"google search console CTR benchmark 2025"`
   - Paid: query `"[industry] meta ads benchmarks 2025"` + `"google ads CPA benchmark [industry] 2025"`
   Use WebFetch on the most promising pages to extract specific data.

3. **For each mentioned competitor** (if any), collect public data:
   - Search for the public Instagram/LinkedIn profile: followers, recent posts, apparent frequency
   - Search for the site via WebSearch to identify basic organic presence

4. **Record all data in a table** with columns: Metric | Value | Industry/Tier | Source | Date | Confidence.

5. **Document gaps** — benchmarks searched for but not found in reliable sources.

## Output Format

```yaml
type: benchmark_collection
benchmarks:
  social_media:
    - metric: "Engagement Rate Instagram (by Reach)"
      value: "3.5-6%"
      tier: "Services, 1K-10K followers"
      source: "Rival IQ 2025 Report"
      source_url: "https://..."
      access_date: "YYYY-MM-DD"
      confidence: "High"
  web_ga4:
    - metric: "Engagement Rate GA4"
      value: "55-68%"
      source: "..."
  paid:
    - metric: "CTR Google Search Ads"
      value: "3-6% (services)"
      source: "..."
competitors:
  - name: "Competitor X"
    ig_followers: 24000
    ig_posts_per_week_est: 6
    source: "Public Instagram profile"
    access_date: "YYYY-MM-DD"
gaps:
  - metric: "Competitors' DR"
    reason: "Requires a paid tool (Ahrefs/Moz)"
  - metric: "Industry average ROAS [X]"
    reason: "Data not available in reliable public sources"
```

## Output Example

```markdown
## Industry Benchmarks — Social Media

| Metric | Benchmark | Industry/Tier | Source | Date | Confidence |
|---------|-----------|------------|-------|------|-----------|
| Instagram ER (by Reach) | 3.5-6% | Marketing/Services, 1K-10K | Rival IQ 2025 | 2025-02 | High |
| Save Rate | 1.0-2.5% | B2B Services | Hootsuite 2025 | 2025-01 | Medium |
| Monthly Follower Growth | 0.5-1.5% | Agencies <10K | Sprout Social 2025 | 2025-03 | High |

## Data Gaps

- **Competitors' DR**: requires a paid Ahrefs/Moz account — not available
- **Average agency ROAS**: not found in free public sources
```

## Quality Criteria

- [ ] Benchmarks found have a source with a URL and access date
- [ ] A confidence level is assigned to each benchmark
- [ ] Gaps are documented with a reason
- [ ] Competitor data is from publicly verifiable sources only
- [ ] No interpretation or opinion is included

## Veto Conditions

- Presenting benchmarks without a source URL → re-run with a source search
- Including competitor data that is not publicly verifiable → remove and document as a gap
