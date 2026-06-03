---
step: "06"
name: "Copy Creation"
type: agent
agent: copywriter
tasks:
  - create-slides
  - optimize-copy
depends_on: step-05
---

# Step 06: Carlos Carrossel — Copy Creation and Optimization

## For the Pipeline Runner

Run Carlos Carrossel's two tasks in sequence:

1. **create-slides**: Creates the complete copy for all slides (7-9 slides) + full caption with hashtags
2. **optimize-copy**: Reviews and optimizes the draft, applies the quality checklist, and documents the changes

## Inputs for this Step

- `output/selected-angle.yaml` → selected angle and user adjustments
- `output/insights-brief.yaml` → all verified data and sources
- `pipeline/data/tone-of-voice.md` → approved tone guide with a reference sample
- `pipeline/data/output-examples.md` → reference examples of high-quality carousels
- `pipeline/data/anti-patterns.md` → mistakes to avoid

## Expected Outputs

- `output/carousel-draft.md` → complete copy for all slides + caption + optimization log

## Execution Mode

- **Mode:** Inline
- **Allowed skills:** web_search (to verify additional data if needed)

## Quality Gate

Before advancing to Step 07, verify:
- [ ] carousel-draft.md exists and has all slides numbered
- [ ] Slide 1 has a specific data point with an identifiable source
- [ ] There is an identified Reflection slide
- [ ] The caption is present with hashtags
- [ ] The optimization log documents the revisions made

If any check fails, ask Carlos Carrossel to revise the specific item before proceeding.

## Special Note

Carlos Carrossel is instructed to self-check against the quality checklist before delivering. If he concludes that there are items to fix internally, he should iterate autonomously before declaring the task complete. The Pipeline Runner should wait for the final delivery, not the first draft.
