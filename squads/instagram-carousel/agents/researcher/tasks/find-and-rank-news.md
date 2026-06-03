---
task: "Find and Rank News"
order: 1
input:
  - research_focus: The user's research topic and time period (read from output/research-focus.md)
  - company_context: The company profile in _opensquad/_memory/company.md
output:
  - ranked_stories: A list of 5-7 news items ranked by viral potential, saved to output/ranked-stories.yaml
---

# Find and Rank News

Take the research topic and time period and find the most interesting news with the highest engagement potential for the company's audience. Deliver a ranked list for the user to choose from.

## Process

1. **Read research-focus.md.** Identify the exact topic and the research time period. This is the anchor for the entire search.

2. **Run at least 3 searches with different angles.** Example search angles for the topic "AI":
   - Recent news: "AI artificial intelligence news [period]"
   - Data and research: "AI report study data [period]"
   - Events and launches: "AI tool launch release [period]"
   - Adapt the angles to the specific topic.

3. **Collect 10-15 candidates.** For each relevant result, record: title, source, URL, date, and a 1-2 line summary. Focus on verifiable sources (media outlets, research studies, official announcements).

4. **Evaluate each candidate's viral potential.** For each news item, assign a `viral_potential_score` from 1-10 based on:
   - **Surprise/counterintuitive** (0-3 pts): will the data or fact surprise the reader?
   - **Audience relevance** (0-3 pts): will the No-Code/AI audience care?
   - **Actionability** (0-2 pts): can it be turned into practical advice?
   - **Timeliness** (0-2 pts): is it within the requested period and recent?

5. **Select the 5-7 best.** Sort by `viral_potential_score` descending. In a tie, prefer the more recent one and the one with verifiable numerical data.

6. **Save the result.** Write `output/ranked-stories.yaml` with the ranked news items.

## Output Format

```yaml
research_topic: "Researched topic"
time_range: "Researched period"
search_date: "YYYY-MM-DD"
total_found: 12

stories:
  - rank: 1
    title: "Exact news title"
    source: "Outlet or publication name"
    url: "https://news-url.com"
    date: "YYYY-MM-DD"
    summary: "A 2-3 line summary explaining what the news is and why it matters"
    viral_potential_score: 9
    why_interesting: "A sentence explaining why this news will engage the audience"
    key_data: "The strongest data point or number in the news (if any)"

  - rank: 2
    title: "..."
```

## Output Example

```yaml
research_topic: "AI for entrepreneurs"
time_range: "Last 24 hours"
search_date: "2026-03-03"
total_found: 11

stories:
  - rank: 1
    title: "OpenAI launches GPT-5 with 10x stronger reasoning capability"
    source: "TechCrunch"
    url: "https://techcrunch.com/2026/03/03/openai-gpt5"
    date: "2026-03-03"
    summary: "OpenAI released GPT-5 with a mathematical reasoning benchmark 10x above GPT-4. The model is already available via the API and in ChatGPT Plus."
    viral_potential_score: 9
    why_interesting: "A product launch with a concrete data point (10x) + relevant for anyone using AI day to day"
    key_data: "10x stronger at mathematical reasoning"

  - rank: 2
    title: "Survey: 67% of Brazilian freelancers use AI but charge as if they don't"
    source: "Exame"
    url: "https://exame.com/carreira/freelancers-ia-2026"
    date: "2026-03-02"
    summary: "A survey of 2,400 freelancers shows that 67% already use AI to produce work, but only 12% have raised their prices."
    viral_potential_score: 8
    why_interesting: "A surprising data point (67%) + a direct practical implication for freelancers + cognitive dissonance"
    key_data: "67% use AI, only 12% raised prices"
```

## Quality Criteria

- [ ] At least 3 searches run with different terms
- [ ] All URLs verified (accessible and with a date within the period)
- [ ] Each news item has a viral_potential_score with a coherent justification
- [ ] The 5-7 selected news items are clearly distinct from one another
- [ ] At least one news item has verifiable numerical data in key_data
- [ ] News items are sorted by viral_potential_score descending

## Veto Conditions

Reject and redo if:
1. Fewer than 5 news items found — redo with broader search terms
2. All news items are from the same outlet or source — diversify
3. Any URL is not accessible — replace it with a verified news item
4. News items outside the requested period — redo with a stricter date filter
