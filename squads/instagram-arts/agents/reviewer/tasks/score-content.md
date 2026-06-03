---
task: "Score Content"
order: 1
input:
  - art_concept: output/art-concept.md (concept + copy + caption)
  - art_png: output/art/art.png (rendered image)
output:
  - review_report: output/review-report.md (score, detailed feedback, and recommendation)
---

# Score Content

Evaluates the quality of the artwork and caption based on the weighted criteria of the instagram-arts squad. Delivers a final score, feedback per criterion, and an approval or rejection recommendation.

## Process

1. **Apply the 3-Second Test (C1 — weight 1.5×).** Simulate looking at the image for 3 seconds without focusing. What message stuck? Is the central message the one planned in the concept? If not: DIRECT REJECTION.

2. **Check Data Integrity (C2).** Does every factual statement in the image have a specific data point and an identifiable source? If not: DIRECT REJECTION.

3. **Check Brand Voice (C3).** Do the image copy and caption sound like GoodySEO? Direct, confident, with technical authority and no empty buzzwords?

4. **Evaluate Caption Quality (C4).** Does the caption expand on what is in the image, or just repeat it? Do the first 125 chars work as a standalone hook? Does the body add real context?

5. **Evaluate CTA Specificity (C5).** Is the CTA specific and connected to the topic? Does it avoid generic formulas?

6. **Check Visual Hierarchy (V1 — weight 1.5×).** Are the 3 layers (hero → secondary → footer) visually distinct and clear? Does the eye know where to start?

7. **Check Contrast and Legibility (V2).** Is all the text legible with adequate contrast? Is no element cut off?

8. **Check Visual Identity / Branding (V3).** Is the @goodyseo handle present and legible? Is the palette cohesive and on-brand?

9. **Calculate the weighted score.** Score 0-10 per criterion, apply the weights, calculate the average.

10. **Save to output/review-report.md.**

## Output Format

```markdown
# Review Report — [Insight Title]

## Result
**Status:** APPROVED | REJECTED
**Weighted Score:** X.X / 10.0
**Minimum score for approval:** 7.0

## Evaluation by Criterion

### Copy
| Criterion | Score | Weight | Notes |
|----------|------|------|-------|
| C1: 3-Second Test | X | 1.5× | [note] |
| C2: Data Integrity | X | 1.0× | [note] |
| C3: Brand Voice | X | 1.0× | [note] |
| C4: Caption Quality | X | 1.0× | [note] |
| C5: CTA Specificity | X | 1.0× | [note] |

### Visual
| Criterion | Score | Weight | Notes |
|----------|------|------|-------|
| V1: Visual Hierarchy | X | 1.5× | [note] |
| V2: Contrast and Legibility | X | 1.0× | [note] |
| V3: Visual Identity | X | 1.0× | [note] |

## Strength
[What is working especially well — reinforce for future runs]

## Improvement Feedback
[If REJECTED: a specific list of what to fix, where, and how]
[If APPROVED: optional refinement suggestions]
```

## Quality Criteria

- [ ] All 8 criteria evaluated with a score and note
- [ ] 3-Second Test applied before any other criterion
- [ ] Weighted score calculated correctly
- [ ] Clear status: APPROVED or REJECTED
- [ ] Improvement feedback with a clear path to approval (if rejected)
- [ ] Strength identified

## Veto Conditions for Automatic Rejection

Reject (score 0 on the criterion and status REJECTED) if any of the following:
1. 3-Second Test failed — the main message did not come through clearly
2. A data point with no identifiable source in the image
3. @goodyseo missing or illegible
4. Any criterion scoring below 4.0
