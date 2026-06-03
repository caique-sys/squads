---
task: "Generate Feedback"
order: 2
input:
  - score_report: output/review-score.md (score and verdict from the previous task)
  - carousel_draft: output/carousel-draft.md
  - rendered_slides: output/slides/rendered/*.png
output:
  - final_review: A complete feedback report consolidated in output/review-final.md
  - verdict: APPROVE (deliver to the checkpoint) | REJECT (return to the right agent with instructions)
---

# Generate Feedback

Consolidate the score into an actionable feedback report and deliver the final verdict to the Pipeline Runner. If APPROVE, prepare the handoff to the checkpoint. If REJECT, produce precise instructions for the correct agent to fix the problem.

## Process

1. **Read the score report.** Load output/review-score.md. Confirm the verdict and understand each identified issue.

2. **Condense the feedback into an actionable format.** Feedback is never just "it's bad because X" — it is always "it's bad because X, and to fix it do Y specifically in Z". Each issue has a clear path to resolution.

3. **Identify which agent should receive the rejection feedback.** Copy problems → Carlos Carrossel. Visual problems (HTML, design) → Davi Design. Data/angle problems → Ângela Ângulo. Never redirect to the wrong agent.

4. **Format the final report.** Combine score + feedback in output/review-final.md.

5. **Deliver the verdict to the Pipeline Runner.** The verdict determines the next step of the pipeline:
   - APPROVE → the Pipeline Runner presents it to the user at the final approval checkpoint
   - REJECT → the Pipeline Runner returns it to the specific agent with the correction instructions

## Output Format

Save to `output/review-final.md`:

```markdown
# Review Final — [Carousel Title]
**Reviewer:** Vera Veredito
**Date:** YYYY-MM-DD

## Final Verdict: APPROVE ✅ | REJECT ❌

## Score Summary
- **Scroll-Stop Test:** X/10 (weight 1.5×)
- **Data Integrity:** X/10
- **Story Coherence:** X/10
- **Final Reflection:** X/10
- **CTA Specificity:** X/10
- **Brand Voice:** X/10
- **Design Consistency:** X/10
- **Readability:** X/10
- **Visual Impact:** X/10
- **Weighted average:** X.X/10

## ✅ What is working well
- [Specific strength #1]
- [Specific strength #2]
- [Specific strength #3]

## 🔧 Items to fix (if REJECT)
### Carlos Carrossel — Copy Corrections
- **[Specific issue]**: [Where it is, what is wrong, how to fix it]

### Davi Design — Visual Corrections
- **[Specific issue]**: [Where it is, what is wrong, how to fix it]

## 📋 Conditional Approval (if score ≥ 7.0 with minor issues)
If approved with reservations, list the recommended (non-mandatory) improvements:
- [Optional improvement suggestion]

## Next Step
- If APPROVE → Final approval checkpoint with the user
- If REJECT → [Agent X] must fix [items Y] before a new review
```

## Feedback Quality Rules

1. **Strengths are mandatory in every piece of feedback.** Even in rejections. This is quality culture, not politeness — reinforcing what works keeps consistency across runs.

2. **Issues are precise and locatable.** "Slide 2 has a claim without a source on line 3 — replace 'many professionals' with the exact data point from the brief: '71% of workers (Microsoft, 2024)'" is actionable feedback. "The text could be better" is not.

3. **Rejections are not failures — they are improvement cycles.** The tone of the feedback is constructive, never punitive or passive-aggressive.

4. **Approvals with reservations are valid.** If the score is ≥ 7.0 but there are minor improvement points, approve with the suggestions documented as "recommended, not mandatory".

## Quality Criteria for This Task

- [ ] The final report consolidates score + feedback into a single, readable document
- [ ] If REJECT, the instructions are specific enough for the agent to fix without asking for clarification
- [ ] If REJECT, the correct agent is identified for each type of correction
- [ ] Strengths are present even in rejections
- [ ] The verdict is clearly communicated to the Pipeline Runner as APPROVE or REJECT
