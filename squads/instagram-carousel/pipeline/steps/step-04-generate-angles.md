---
step: "04"
name: "Angle Generation"
type: agent
agent: copywriter
tasks:
  - generate-angles
depends_on: step-03
---

# Step 04: Carlos Carrossel — Viral Angle Generation

## For the Pipeline Runner

Run Carlos Carrossel's generate-angles task.

The Copywriter reads the selected story, extracts the strongest insights, and generates **exactly 5 distinct viral angles** for the carousel.

## Inputs for this Step

- `output/selected-story.yaml` → story chosen by the user (URL and context)
- `pipeline/data/domain-framework.md` → angle framework and carousel construction
- `_opensquad/_memory/company.md` → company context and target audience
- `pipeline/data/tone-of-voice.md` → approved tone of voice

## Expected Outputs

- `output/insights-brief.yaml` → facts and core tension extracted from the story
- `output/angles-brief.yaml` → 5 distinct viral angles with a draft hook and structure

## Execution Mode

- **Mode:** Subagent
- **Allowed skills:** web_search, web_fetch (to access and read the selected story)

## Quality Gate

Before advancing to Step 05, verify:
- [ ] insights-brief.yaml exists with `core_tension` filled in
- [ ] angles-brief.yaml exists with exactly 5 angles
- [ ] Each angle has: title, type, hook_draft, slide_structure, strength, weakness
- [ ] The 5 angles are clearly distinct from one another (not variations of the same idea)
- [ ] At least one angle uses a verifiable numeric data point in the hook_draft

If any check fails, ask Carlos Carrossel to redo the specific task.
