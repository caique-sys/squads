---
step: "12"
name: "Quality Review"
type: agent
agent: reviewer
optional: true
tasks:
  - score-content
  - generate-feedback
depends_on: step-11
---

# Step 12: Vera Veredito — Quality Review (Optional)

## For the Pipeline Runner

This step is **optional**. Run it only if it was not skipped by the user or the system.

Run Vera Veredito's two tasks in sequence:

1. **score-content**: Evaluates the copy and visuals using the quality rubric, with the scroll-stop test weighted at 1.5×
2. **generate-feedback**: Consolidates the score into actionable feedback and issues the verdict (APPROVE or REJECT)

## Inputs for this Step

- `output/carousel-draft.md` → final copy for review
- `output/slides/rendered/*.png` → rendered images for visual review
- `pipeline/data/quality-criteria.md` → criteria rubric with weights
- `pipeline/data/tone-of-voice.md` → tone guide to evaluate brand voice
- `pipeline/data/anti-patterns.md` → anti-pattern checklist to verify

## Expected Outputs

- `output/review-score.md` → scores per criterion and weighted average
- `output/review-final.md` → final verdict + actionable feedback

## Execution Mode

- **Mode:** Inline
- **Skills:** None

## Quality Gate

Before advancing to Step 13:
- [ ] review-final.md exists
- [ ] The verdict is clearly stated as APPROVE or REJECT

### If APPROVE:
- Advance to Step 13 (Publishing)

### If REJECT:
- Analyze the Rejection Instructions in review-final.md
- If copy issues → return to Step 06 with specific instructions
- If visual issues → return to Step 10 with specific instructions
- After corrections, return to Step 12 for a new review
