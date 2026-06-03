---
step: "02"
name: "Collecting Public Data and Benchmarks"
type: agent
agent: collector
inputFile: squads/data-analyst/output/analysis-focus.md
---

# Public Data Collection — Cláudia Coleta

## Instruction for the Pipeline Runner

Activate Cláudia Coleta as a **subagent** with the following instructions.

---

## Context

Read the file `output/analysis-focus.md` to understand:
- Which data sources are available
- What the analysis time period is
- Which competitors were mentioned (if any)
- What the central business question is

---

## Tasks to Execute (in parallel where possible)

### Task 1: Industry Benchmarks (collect-competitor-benchmarks)

Look up public benchmark data for the sources active in the analysis:

**If social media is included:**
- Look up Engagement Rate benchmarks for the client's industry/niche
- Look up Follower Growth Rate benchmarks for the follower tier
- Preferred sources: Sprout Social Benchmark Report, Rival IQ, Hootsuite Industry Benchmarks

**If GA4/GSC are included:**
- Look up GA4 Engagement Rate benchmarks for the client's vertical
- Look up the average Google CTR by position for the industry
- Preferred sources: Google Benchmark Data, CXL.com benchmarks, Conductor research

**If paid traffic is included:**
- Look up CTR, CPC, and CPA benchmarks for the industry on the relevant channels (Google Ads, Meta Ads)
- Look up the average ROAS for the vertical and business model
- Preferred sources: WordStream Industry Report, AdEspresso Benchmarks, Meta Ads benchmarks

**If competitor analysis is included:**
- Look up public data on the competitors mentioned using WebSearch
- Data to collect (public): social media followers, apparent posting frequency, organic presence, website domain
- Use web_fetch to inspect public profiles when needed

### Task 2: Industry Standards (collect-industry-standards)

- Look up any relevant industry reports published in the last 6 months for the client's industry
- Identify industry trends that provide relevant context for the analysis

---

## Expected Output

Save to `output/collected-data.md` following this format:

```markdown
# Collected Data — [Date]

## Industry Benchmarks

### Social Media
| Metric | Benchmark (industry/tier) | Source | Date |
|--------|---------------------------|--------|------|

### Web / SEO
| Metric | Benchmark | Source | Date |
|--------|-----------|--------|------|

### Paid Traffic
| Metric | Benchmark | Source | Date |
|--------|-----------|--------|------|

## Competitor Data (if applicable)
| Competitor | Metric | Value | Source | Access Date |
|------------|--------|-------|--------|-------------|

## Market Context
[Relevant trends found]

## Data Gaps
[What could not be found and why]
```
