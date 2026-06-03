# Domain Framework — Instagram Carousel Creation
**Squad:** instagram-carousel
**Domain:** Instagram Carousel Educational Content for Tech/AI Audience
**Last Updated:** 2026-03-03

---

## Core Framework: Data-Driven Educational Carousel

This framework defines the operational process for turning a text/news item into an educational Instagram carousel that drives saves, shares, and comments.

### The 5-Phase Carousel Construction Method

#### Phase 1: Extraction (Ângela Ângulo)
1. **Read the source text completely** — identify all factual claims, statistics, names, dates, and entities
2. **Verify or flag unverified data** — mark claims that need source citation vs. claims that are stated as fact
3. **Extract the core tension** — every good carousel has a central conflict or revelation. Find it.
4. **Identify 3-5 angles** — an "angle" is the emotional perspective/lens used to tell ONE piece of content
   - Each angle must produce a completely different emotional experience from the same source text
   - Angle types: Revelatory, Comparative, Uncomfortable Questions, Trend, Step-by-Step

#### Phase 2: Copy Construction (Carlos Carrossel)
1. **Slide 1 — The Hook (To Stop the Scroll):** Real data + what it reveals. Maximum 2 lines. Must pass the scroll-stop test.
2. **Slide 2 — Context:** Why does this data matter? What does it reveal about the reader's reality?
3. **Slides 3-6 — Development:** One idea per slide. Each slide is a step up in understanding.
4. **Second-to-last Slide — Reflection:** The question or statement that "touches the soul"
5. **Last Slide — CTA:** A specific action that connects to the next step in the reader's journey

**Slide Count:** 7-9 slides (hook + 5-7 content + CTA). Never fewer than 6, never more than 10.

#### Phase 3: Visual Design (Davi Design)
1. **Define the design system first** — colors, fonts, spacing, grid for ALL slides before touching HTML
2. **Hook slide = maximum visual impact** — hero font size (56px+), highlighted data, accent color
3. **Content slides = easy reading** — clear hierarchy, one idea, generous white space
4. **Reflection slide = different visual** — can use a different background color to create a pause
5. **CTA slide = clear action** — a visual button or element that points to the next step

#### Phase 4: Quality Review (Vera Veredito)
1. **Scroll-stop test** (weight 1.5×): Would slide 1 stop the scroll? Real data? Impactful visual?
2. **Data integrity check**: Do all factual claims have a source, or are they clearly opinions?
3. **Story coherence**: Do the slides tell a coherent story or are they disconnected points?
4. **CTA specificity**: Is the CTA specific and actionable or generic?
5. **Brand voice**: Is the tone aligned with "educational + real data + deep reflection"?

#### Phase 5: Publishing (Paula Post)
1. **Image format conversion**: HTML/CSS → PNG → JPEG if needed for the API
2. **Caption assembly**: Caption copy with hashtags (5-8) at the end
3. **Validation check**: Format, dimensions, image count, file size
4. **Confirmation**: Present a full preview + wait for explicit confirmation
5. **Publish**: Run via the instagram-publisher skill + report the URL and status

---

## Angle Identification Framework

### Definition
An angle is the emotional perspective used to tell ONE piece of content. The SAME news item produces completely different carousels depending on the angle.

### The 5 Standard Angles for Tech/AI Content

| Angle | Primary Emotion | Hook Pattern | Ideal For |
|--------|----------------|--------------|------------|
| Revelatory | Surprise + Curiosity | "[Data]% of people don't know that..." | Counterintuitive data |
| Comparative | FOMO + Status | "The difference between those who use X and those who don't" | Market shifts |
| Uncomfortable Question | Cognitive Dissonance | "Why do you still believe that...?" | Outdated beliefs |
| Trend + Opportunity | Urgency + Hope | "This changed in 18 months. Most people didn't notice." | News and changes |
| Step-by-Step | Security + Competence | "It's [N] steps. You can do it today." | Tutorials and methods |

### Angle Selection Criteria
- **Match to audience awareness level**: Beginners → Revelatory/Step-by-Step. Advanced → Comparative/Question
- **Match to content type**: Factual news → Revelatory/Trend. Methodology → Step-by-Step. Debate → Uncomfortable Question
- **Avoid overuse**: Don't use the same angle in consecutive carousels

---

## Quality Benchmarks

### Scroll-Stop Test (Primary Criterion)
- **Pass**: Slide 1 would make YOU stop scrolling if it appeared in the feed
- **Fail**: Slide 1 starts with "Today we're going to talk about...", introduces the brand/name, or has no concrete data/hook

### Save-Worthiness Test
- **Pass**: The carousel teaches something the reader will want to revisit. It's a resource, not just entertainment.
- **Fail**: The carousel is pure generic text with no data, examples, or applicable frameworks

### Coherence Test
- **Pass**: Each slide is a consequence of the previous one. Removing any slide would break the narrative.
- **Fail**: The slides could be shuffled and the meaning would be the same.

### CTA Quality Test
- **Pass**: "Save this carousel for when you need to apply it" / "Comment which step you already do"
- **Fail**: "Follow us for more content" / "Visit the link in bio"
