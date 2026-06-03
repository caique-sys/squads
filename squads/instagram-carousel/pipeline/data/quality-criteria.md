# Quality Criteria — Instagram Carousel Squad
**Squad:** instagram-carousel
**Updated:** 2026-03-03

---

## Scoring System

Each criterion is rated on a 1-10 scale.
- **APPROVE**: Average ≥ 7/10 and no criterion below 4/10
- **REJECT**: Average < 7/10 OR any criterion below 4/10
- **Criterion with 1.5× weight**: Scroll-Stop Test (the priority criterion defined in the calibration)

---

## Copy Quality Criteria

### C1: Scroll-Stop Test ⭐ (WEIGHT 1.5×)
**Question:** Would slide 1 make a person stop scrolling in the feed?
- 9-10: Surprising data + an impactful visual. Stops any scroll effortlessly.
- 7-8: Strong hook, but could be improved. Stops most scrolls.
- 5-6: Average hook. Only people already interested in the topic would stop.
- 3-4: Generic hook. Doesn't stop the scroll. Starts with an introduction or "today we're going to talk about".
- 1-2: No hook. Slide 1 is decorative or just a name/logo.

**Veto condition**: Score ≤ 3 → automatic REJECT regardless of the other scores.

### C2: Data Integrity
**Question:** Do all factual claims have concrete data or an identifiable source?
- 9-10: All data has a clear source. Specific numbers (not "most" or "many").
- 7-8: Most data has a source. One or two points are clearly marked as opinion.
- 5-6: A mix of data and unverified claims, but the essence is correct.
- 3-4: Factual claims without evidence. "Everyone knows that..." or "It's a fact that..."
- 1-2: Invented or entirely unverifiable data.

### C3: Story Coherence
**Question:** Do the slides tell a coherent story from start to finish?
- 9-10: Each slide is a consequence of the previous one. A clear narrative with a beginning, middle, and end.
- 7-8: Good progression with one or two transitions that could be smoother.
- 5-6: Most slides are connected, but some feel isolated.
- 3-4: Disconnected slides. They could be shuffled with no loss of meaning.
- 1-2: Random slides. No identifiable narrative.

### C4: Final Reflection
**Question:** Does the second-to-last or last content slide deliver a memorable reflection?
- 9-10: A reflection that "touches the soul" — provokes the reader constructively and memorably.
- 7-8: Reflection present and relevant, but could be more impactful.
- 5-6: An attempt at reflection, but vague or predictable.
- 3-4: No moment of reflection. The carousel ends its content without emotional impact.
- 1-2: The carousel goes straight to the CTA with no emotional payoff.

### C5: CTA Specificity
**Question:** Is the CTA specific, actionable, and connected to the content?
- 9-10: A specific, smart CTA. "Save it to apply tomorrow" / "Comment the number of the step you'll start with"
- 7-8: CTA present and specific, but could be more creative or connected to the content.
- 5-6: A generic but present CTA. "Save this post" with no context.
- 3-4: A disconnected self-promotion CTA. "Follow us for more".
- 1-2: No CTA.

### C6: Brand Voice Alignment
**Question:** Is the copy in the approved tone (educational, real data, deep reflection)?
- 9-10: Tone perfectly aligned. Reads exactly like Sem Codar sounds.
- 7-8: Mostly aligned. One or two moments could be more "Sem Codar".
- 5-6: Correct tone but generic writing. Could be from any brand.
- 3-4: Wrong tone. Too formal, too casual, or empty copy with no substance.
- 1-2: Tone completely off the brand standard.

---

## Visual Quality Criteria

### V1: Design System Consistency
**Question:** Do all slides use the same design system (colors, fonts, spacing)?
- 9-10: A perfectly consistent system. Any slide is recognizable as part of the carousel.
- 7-8: High consistency with one or two acceptable minor variations.
- 5-6: Mostly consistent but some slides "stray" from the system.
- 3-4: Visible inconsistencies. Different fonts or colors with no justification.
- 1-2: No design system. Each slide looks like it's from a different carousel.

### V2: Readability
**Question:** Is the text legible on a phone screen (minimum font size respected)?
- 9-10: All text ≥ 28px body, ≥ 56px hero. WCAG AA contrast on every slide.
- 7-8: Mostly within the limits. One or two borderline but legible elements.
- 5-6: Some text below the minimum but still legible on larger screens.
- 3-4: Text clearly too small for a phone screen.
- 1-2: Illegible on mobile.

### V3: Visual Impact (Bold & Colorful)
**Question:** Is the visual bold, colorful, and impactful — suited to a tech/AI audience?
- 9-10: A visual that stops the scroll. High contrast, visual energy, memorable slides.
- 7-8: A strong visual, coherent with the defined identity.
- 5-6: An average visual. Neither weak nor impactful.
- 3-4: A weak visual or one with no identity. Generic and without personality.
- 1-2: A visual that actively undermines the content.

---

## Technical Quality Criteria (Publishing)

### T1: Image Specs
- [ ] Format: JPEG (or PNG accepted)
- [ ] Consistent dimensions across all slides
- [ ] Max size: 30MB per file
- [ ] Number of slides: 2-10

### T2: Caption
- [ ] Length: maximum 2,200 characters
- [ ] Hashtags: 5-8 at the end (never in the main caption)
- [ ] Opening: the first 125 chars must include the main hook

---

## Veto Conditions (Auto-REJECT)

1. **Slide 1 starts with the brand name or "Today we're going to talk about"** — guaranteed destruction of the scroll-stop test
2. **A central factual claim with no data or source** — editorial integrity failure
3. **Fewer than 6 slides or more than 10 slides** — outside the optimal performance range
4. **Caption over 2,200 characters** — API technical failure
5. **Non-renderable HTML or clipped text in the slides** — technical design failure
6. **All slides with the same layout and no variation** — a visually monotonous carousel
