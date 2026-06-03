---
step: "02"
name: "Insight Research"
type: agent
agent: researcher
model_tier: powerful
tasks:
  - find-and-rank-insights
depends_on: step-01
---

# Step 02: Ângela Ângulo — Insight Research and Ranking

## For the Pipeline Runner

Run Ângela Ângulo's task as a subagent. She will research insights, data, and statistics relevant to the topic provided in research-focus.md and deliver a ranking of the best candidates to turn into artwork.

## Inputs for this Step

- `output/research-focus.md` → user's research topic and time range

## Expected Outputs

- `output/ranked-insights.yaml` → list of 5-7 insights ranked by visual_potential_score

## Execution Mode

- **Mode:** Subagent
- **Allowed skills:** web_search, web_fetch

## Quality Gate

Before advancing to Step 03, verify:
- [ ] ranked-insights.yaml exists and has between 5 and 7 insights
- [ ] At least 4 insights have a numeric data point in visual_anchor
- [ ] All insights have a visual_potential_score with justification
- [ ] Insights are ordered by descending visual_potential_score

If any check fails, ask Ângela Ângulo to revise before proceeding.
