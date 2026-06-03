---
step: "02"
name: "News Research"
type: agent
agent: researcher
tasks:
  - find-and-rank-news
depends_on: step-01
---

# Step 02: Researcher — News Research and Ranking

## For the Pipeline Runner

Run the Researcher's find-and-rank-news task.

The Researcher must run **at least 3 searches** from different angles on the topic and return the 5-7 most relevant and interesting news stories, ranked by engagement potential.

## Inputs for this Step

- `output/research-focus.md` → topic and period defined by the user in Step 01
- `_opensquad/_memory/company.md` → company context (target audience, niche, tone)

## Expected Outputs

- `output/ranked-stories.yaml` → list of 5-7 ranked news stories with title, summary, source, URL, and viral potential score

## Execution Mode

- **Mode:** Subagent
- **Allowed skills:** web_search, web_fetch

## Quality Gate

Before advancing to Step 03, verify:
- [ ] ranked-stories.yaml exists
- [ ] Contains between 5 and 7 news stories
- [ ] Each story has: title, summary, source, url, date, viral_potential_score, why_interesting
- [ ] The stories are from the period requested by the user
- [ ] Stories are ordered by viral_potential_score (descending)

If any check fails, ask the Researcher to redo the search.
