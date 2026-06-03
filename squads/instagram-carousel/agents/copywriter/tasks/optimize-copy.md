---
task: "Optimize Copy"
order: 2
input:
  - carousel_draft: output/carousel-draft.md (copy created in the create-slides.md task)
  - tone_guide: pipeline/data/tone-of-voice.md
  - anti_patterns: pipeline/data/anti-patterns.md
  - examples: pipeline/data/output-examples.md
output:
  - optimized_copy: Optimized copy with the identified improvements applied
  - optimization_log: A record of every change made and why
  - final_carousel_path: output/carousel-draft.md (updated)
---

# Optimize Copy

Review and optimize the draft copy by applying the quality checklist and eliminating any identified anti-pattern. Ensure every slide is at peak quality before it goes to design.

## Process

1. **Full critical read.** Read carousel-draft.md from start to finish as if you were an Instagram reader — without knowing what comes next. Note the points where attention drops, the sentences that "stall", and the weak transitions.

2. **Apply the 6 Tone Rules as a filter.** For each slide, check:
   - Does every data point have an identifiable source?
   - Is the revealing context present (not just the raw data)?
   - Is the slide-by-slide logic coherent?
   - Does the reflection genuinely "touch the soul"?
   - Is there any empty copy that can be cut without losing meaning?
   - Is the language human, not corporate?

3. **Test the hook with the scroll-stop test.** Reread slide 1 as if you were scrolling the feed with no context about Sem Codar. If the honest answer is "I'd keep scrolling", rewrite the hook. This is the most critical improvement in this task.

4. **Check anti-patterns.** Compare each slide against the list in `pipeline/data/anti-patterns.md`. Flag and fix any identified pattern.

5. **Optimize transitions between slides.** Each slide should end with a micro-hook that makes the reader want to see the next one. It need not be explicit ("see the next slide") — it can be an open question, a deliberately incomplete data point, or an implication not yet answered.

6. **Review the caption.** The opening (first 125 chars) must be strong enough for the reader to click "see more". The body should complement the carousel, not repeat it. Verify hashtags: 5-8, all relevant to the niche.

7. **Save the optimized version and the log.** Update carousel-draft.md with the applied improvements. Include an `optimization_log` at the end of the document with the changes made.

## Optimization Priority Order

1. Slide 1 hook (greatest impact on engagement)
2. Reflection (impact on saves and shares)
3. CTA (impact on comments and the next action)
4. Transitions between slides (impact on retention time)
5. Quality of data and sources (impact on credibility)
6. Caption opening (impact on "see more" clicks)

## Optimization Log Format

Add to the end of carousel-draft.md:

```
---
## Optimization Log

### Changes Applied
- [Slide X]: [What changed] → [Why it changed]
- [Caption]: [What changed] → [Why it changed]

### Anti-Patterns Fixed
- [Pattern identified, and in which slide] → [How it was fixed]

### Self-Assessment
- Scroll-stop test: PASS / FAIL (with justification)
- Reflection present: YES / NO
- Specific CTA: YES / NO
- All data with a source: YES / NO (list exceptions)
```

## Quality Criteria

- [ ] Self-assessment shows PASS on the scroll-stop test
- [ ] No anti-pattern from the list remains in the final output
- [ ] The optimization log documents every change made
- [ ] The final copy is visibly better than the initial draft — not just a superficial review

## Note

If the initial draft is already at a high level with no identifiable issues, the log must document this explicitly: "No significant changes needed — draft already at the expected quality level." Do not fabricate changes where none exist.
