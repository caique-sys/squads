---
task: "Find and Rank Insights"
order: 1
input:
  - research_focus: The user's research topic and time range (read from output/research-focus.md)
  - company_context: The company profile in _opensquad/_memory/company.md
output:
  - ranked_insights: A list of 5-7 insights ranked by visual/viral potential, saved to output/ranked-insights.yaml
---

# Find and Rank Insights

Receives the topic and time range and finds the most interesting insights with the potential to become an educational single-image artwork for Instagram. Prioritizes numerical data, statistics, and concrete facts that work as a visual anchor.

## Process

1. **Read research-focus.md.** Identify the exact topic and time range. This is the anchor for the entire search.

2. **Run at least 3 searches from different angles:**
   - Data and statistics: "[topic] data statistics research [time range]"
   - Trends and news: "[topic] trend news [time range]"
   - Practical insights: "[topic] tip strategy results [time range]"
   - Adapt to the specific topic.

3. **Collect 10-15 candidates.** For each relevant result, record: title/claim, source, URL, date, and a 1-2 line summary.

4. **Evaluate each candidate for visual potential.** Assign a `visual_potential_score` from 1-10 based on:
   - **Numerical data** (0-3 pts): does it have a clear percentage, number, or ranking?
   - **Audience relevance** (0-3 pts): will entrepreneurs and marketing professionals care?
   - **Surprise/counterintuitive** (0-2 pts): will it stop the scroll?
   - **Actionability** (0-2 pts): can it be turned into a practical tip or actionable insight?

5. **Select the top 5-7.** Sort by `visual_potential_score` in descending order. To break ties, prefer the one with numerical data that is more recent.

6. **Save the result** to `output/ranked-insights.yaml`.

## Output Format

```yaml
research_topic: "Topic researched"
time_range: "Time range researched"
search_date: "YYYY-MM-DD"
total_found: 12

insights:
  - rank: 1
    title: "Title or main claim of the insight"
    source: "Outlet or research name"
    url: "https://verified-url.com"
    date: "YYYY-MM-DD"
    summary: "A 2-3 line summary explaining the insight and why it matters"
    visual_potential_score: 9
    visual_anchor: "The central data point, number, or phrase that goes into the image"
    stat_type: "percentage | value | ranking | time | quantity | statement"
    why_shareable: "Why someone would send this artwork to another person"

  - rank: 2
    title: "..."
```

## Output Example

```yaml
research_topic: "SEO for small businesses"
time_range: "Last week"
search_date: "2026-03-14"
total_found: 11

insights:
  - rank: 1
    title: "68% of Google clicks go to the top 3 organic results"
    source: "Backlinko, 2025 CTR Study"
    url: "https://backlinko.com/google-ctr-stats"
    date: "2026-03-10"
    summary: "An analysis of 4 million results shows that position 1 captures 27.6% of clicks, and the top 3 together receive 68% of all traffic."
    visual_potential_score: 9
    visual_anchor: "68% of clicks"
    stat_type: "percentage"
    why_shareable: "A data point that justifies investing in SEO — any business owner will want to show it to their partner"

  - rank: 2
    title: "Sites that publish 16+ posts/month generate 3.5x more traffic"
    source: "HubSpot Research 2025"
    url: "https://hubspot.com/marketing-statistics"
    date: "2026-03-08"
    summary: "Companies with active blogs publishing 16 or more posts per month generate on average 3.5 times more traffic than those publishing 4 posts or fewer."
    visual_potential_score: 8
    visual_anchor: "3.5x more traffic"
    stat_type: "multiplier"
    why_shareable: "A practical data point with a clear number — easy to save and use to argue for a content strategy"
```

## Quality Criteria

- [ ] At least 3 searches run with different terms
- [ ] All URLs have been verified (accessible and dated within the time range)
- [ ] Each insight has a visual_potential_score with a coherent rationale
- [ ] At least 4 of the 5-7 insights have a numerical data point in visual_anchor
- [ ] The selected insights are clearly distinct from one another
- [ ] Insights are sorted by visual_potential_score in descending order

## Veto Conditions

Reject and redo if:
1. Fewer than 5 insights found — redo with broader terms
2. All insights are from the same outlet — diversify sources
3. Any URL is not accessible — replace it with a verified insight
4. No insight has a verifiable numerical data point — redo, prioritizing research with data
