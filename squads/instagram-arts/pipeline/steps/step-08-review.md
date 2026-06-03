---
step: "08"
name: "Quality Review"
type: agent
agent: reviewer
optional: true
tasks:
  - score-content
depends_on: step-07
---

# Step 08: Vera Veredito — Quality Review

## For the Pipeline Runner

Run Vera Veredito's task in inline mode. She evaluates copy + visual + caption as a whole and delivers a weighted score with a publishing recommendation.

This step is optional — if the user wants to skip it, advance straight to Step 09.

## Inputs for this Step

- `output/art-concept.md` → image copy and full caption
- `output/art/art.png` → rendered image for visual evaluation

## Expected Outputs

- `output/review-report.md` → score per criterion + weighted score + status + feedback

## Execution Mode

- **Mode:** Inline

## Quality Gate

Check Vera Veredito's result:
- [ ] review-report.md exists with all 8 criteria evaluated
- [ ] Clear status: APPROVED or REJECTED
- [ ] If REJECTED: feedback with a path to approval present

If status is REJECTED:
- Present the feedback to the user and ask: proceed to revision or publish as is?
- If revising: redirect to the corresponding step (step-04 for copy, step-06 for visual)
- If publishing as is: advance to step-09

## Special Note

Vera evaluates the artwork with the 3-second test as the priority criterion (weight 1.5×). An artwork that does not communicate its main message in 3 seconds is rejected regardless of other criteria.
