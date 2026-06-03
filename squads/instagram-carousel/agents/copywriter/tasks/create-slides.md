---
task: "Create Slides"
order: 1
input:
  - selected_angle: Angle chosen by the user at the checkpoint (id + title)
  - insights_brief: Full output of extract-insights.md with all verified facts
  - angle_structure: Slide structure suggested by the angle selected in identify-angles.md
  - tone_guide: pipeline/data/tone-of-voice.md
  - examples: pipeline/data/output-examples.md
  - anti_patterns: pipeline/data/anti-patterns.md
output:
  - slides_copy: Full copy for every slide (7-9 slides)
  - caption: Complete caption with hashtags
  - carousel_draft_path: Saved to output/carousel-draft.md
---

# Create Slides

Create the full copy for each carousel slide based on the selected angle, using verified data from the brief and following Sem Codar's approved brand tone.

## Process

1. **Load all inputs.** Read: the selected angle + slide structure + insights brief + tone guide. Have all the information available before writing a single line.

2. **Validate that the selected angle has enough data.** Confirm the brief contains adequate verified data for the hook and at least 5 content slides. If there is not enough data, report it and suggest a complementary search.

3. **Write slide 1 first — in isolation.** Slide 1 is the most critical. Write it, review it from the perspective of the scroll-stop test, and only move on once the hook passes the test.
   - Approval criterion: "If I saw this in the feed without knowing what Sem Codar is, would I stop?"
   - Ideal format: featured data point/number + 1-line context + implicit or explicit swipe cue

4. **Follow the angle's slide structure, slide by slide.** For each content slide:
   - One main idea
   - 4-5 visible lines maximum
   - Connect to the previous slide (cause × effect, data → implication, problem → escalation)
   - Never repeat information already stated in a previous slide

5. **Second-to-last content slide = Reflection.** Mandatory. The reflection is not a new data point — it is the emotional synthesis of what was presented. A question, a statement, or a perspective the reader did not have before reading the carousel.

6. **Last slide = specific CTA.** The CTA refers specifically to the carousel's content. It includes 2 actions: a save ("save this carousel because...") and an engagement one ("comment...").

7. **Write the caption.** The caption is an expanded, connected version of slide 1's hook. It includes: an opening (the first 125 chars = most visible before "see more"), a body, and hashtags at the end. Maximum: 2,000 chars (keep a safety margin).

8. **Save to output/carousel-draft.md.** Format it in the output standard below and save it.

## Output Format

Save to `output/carousel-draft.md`:

```markdown
# Carousel — [Angle Title]
**Angle:** [type]
**Date:** YYYY-MM-DD
**Status:** Draft

## Slides

### Slide 1 — Hook
[Exact slide 1 text — visual copy code here]

### Slide 2 — [Theme]
[Slide 2 text]

### Slide N — Reflection
[Reflection text]

### Final Slide — CTA
[CTA text]

## Caption
[Full caption with line breaks and hashtags at the end]

## Production Notes
- Main anchor data point: [data]
- Primary source: [source]
- Predominant tone: [e.g., Revelatory / Educational]
- Slide count: [N]
```

## Quality Checklist (Auto-Verify Before Delivering)

- [ ] Slide 1 has a specific data point with a source — not a vague claim
- [ ] No slide has more than 5 visible lines
- [ ] Each slide connects to the previous one with clear logic
- [ ] A reflection slide exists (the second-to-last content slide)
- [ ] The CTA refers specifically to the carousel's content
- [ ] Slide count: between 7 and 9
- [ ] Caption under 2,000 characters
- [ ] Hashtags at the end of the caption, not mixed into the text

## Veto Conditions

Reject and rewrite if:
1. Slide 1 starts with the brand name, an introduction, or "today we're going to talk about"
2. Any factual claim without a specific data point or source (for content with data available in the brief)
3. No reflection slide in the carousel
4. The CTA is "follow us for more content" or equivalent
