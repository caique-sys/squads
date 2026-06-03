---
task: "Score Content"
order: 1
input:
  - carousel_draft: output/carousel-draft.md (final optimized copy)
  - rendered_slides: output/slides/rendered/*.png (rendered images)
  - quality_criteria: pipeline/data/quality-criteria.md
  - tone_guide: pipeline/data/tone-of-voice.md
  - anti_patterns: pipeline/data/anti-patterns.md
output:
  - score_report: A report with per-criterion scores and a weighted average
  - verdict: APPROVE | REJECT with justification
---

# Score Content

Evaluate the quality of the full carousel (copy + visual) using the rubric defined in quality-criteria.md. Deliver a structured score and a clear verdict with actionable feedback.

## Process

1. **Scroll-stop test FIRST.** Before any other criterion, open slide-01.png and ask: "If I were scrolling my Instagram without knowing what Sem Codar is, would I stop on this slide?" If the answer is NO, the carousel is REJECTED immediately — write the specific feedback on why the hook does not work and what needs to change.

2. **Read the full copy.** Read carousel-draft.md from start to finish as an Instagram reader (not as a reviewer). Flag: points where attention drops, claims without a source, weak transitions, slides with excessive text.

3. **Check the rendered images.** Open each PNG in output/slides/rendered/ and check:
   - Legibility at phone size (mentally "zoom out" to 375px width)
   - Visual consistency across slides
   - The reflection slide's special treatment
   - The impact of slide 1 vs. the content slides

4. **Apply the rubric.** For each criterion in quality-criteria.md (C1-C6 for copy, V1-V3 for visual), assign a score from 1 to 10 with a justification.
   - C1 (Scroll-Stop) has a 1.5× weight in the final calculation
   - All others have a 1.0× weight

5. **Calculate the weighted average.** Formula:
   - Weighted score = (C1×1.5 + C2×1.0 + C3×1.0 + C4×1.0 + C5×1.0 + C6×1.0 + V1×1.0 + V2×1.0 + V3×1.0) / 9.5
   - APPROVE: average ≥ 7.0 AND no criterion < 4.0
   - REJECT: average < 7.0 OR at least 1 criterion < 4.0

6. **Check veto conditions.** Regardless of the score, check the veto conditions listed in quality-criteria.md. If any veto condition is detected → automatic REJECT.

7. **Write the score report.** Save it to output/review-score.md.

## Output Format

Save to `output/review-score.md`:

```markdown
# Review Score — [Carousel Title]
**Reviewer:** Vera Veredito
**Date:** YYYY-MM-DD
**Verdict:** APPROVE ✅ | REJECT ❌

## Scroll-Stop Test (Gate)
**Status:** PASS | FAIL
**Slide 1 analysis:** [detailed analysis of the hook + the visual of slide 1]

## Score by Criterion

| Criterion | Description | Score | Weight | Weighted Score | Notes |
|----------|-----------|-------|------|-----------------|-------|
| C1: Scroll-Stop | First impact | /10 | 1.5× | | |
| C2: Data Integrity | Data and sources | /10 | 1.0× | | |
| C3: Story Coherence | Narrative coherence | /10 | 1.0× | | |
| C4: Final Reflection | Emotional impact | /10 | 1.0× | | |
| C5: CTA Specificity | CTA quality | /10 | 1.0× | | |
| C6: Brand Voice | Brand tone | /10 | 1.0× | | |
| V1: Design Consistency | Visual consistency | /10 | 1.0× | | |
| V2: Readability | Legibility | /10 | 1.0× | | |
| V3: Visual Impact | Bold/colorful impact | /10 | 1.0× | | |

**Weighted average:** X.X/10

## Strengths
- [What is working well — specific, not generic]

## Issues Found
- [Specific problem] — [Affected slide or element] — [Impact on the score]

## Veto Conditions Checked
- [ ] Slide 1 with the brand name or a meta-introduction: YES/NO
- [ ] Factual claim without evidence: YES/NO
- [ ] Carousel outside 6-10 slides: YES/NO
- [ ] Caption over 2,200 chars: YES/NO
- [ ] HTML not renderable: YES/NO

## Final Verdict
**APPROVE ✅ / REJECT ❌**
[Justification in 1-3 lines]

## Rejection Instructions (if REJECT)
To be approved, fix:
1. [Specific, actionable correction]
2. [Specific, actionable correction]
```

## Quality Criteria for This Task

- [ ] The scroll-stop test was applied BEFORE any other criterion
- [ ] Scores are honest — no 9-10 without evidence of real excellence
- [ ] Issues Found are specific and actionable (not "the text could be better")
- [ ] If APPROVE, the score objectively justifies the approval
- [ ] If REJECT, the Rejection Instructions are clear and sufficient for the agent to fix without doubt
