# Anti-Patterns — Instagram Carousel Squad
**Squad:** instagram-carousel
**Updated:** 2026-03-03

This file documents the most common mistakes in creating carousels for a tech/AI audience.
Every agent should consult this file before delivering its output.

---

## NEVER DO — Copy Anti-Patterns

### 1. Starting slide 1 with an introduction or meta-comment
❌ "Today we're going to talk about artificial intelligence..."
❌ "Content: How to use AI at work"
❌ "Sem Codar presents: 5 AI tips"

**Why it's harmful:** The reader is in fast-scroll mode. The first fraction of a second decides whether they stop or keep going. Introductions and statements of intent don't stop the scroll — concrete data and hooks do.

✅ "67% of CEOs already make decisions with AI support. Your boss too. And you?"

---

### 2. Factual claims without data or a source
❌ "AI is changing everything in the job market."
❌ "Everyone is using automation tools now."
❌ "Most companies have already adopted AI."

**Why it's harmful:** Vague claims convince no one. The Sem Codar audience is educated and skeptical — copy without evidence is dismissed as generic marketing. Every factual claim needs a specific number or an identifiable source.

✅ "85% of executives say AI is already a promotion criterion. (LinkedIn, 2024)"

---

### 3. Empty copy that says a lot and means little
❌ "Artificial intelligence is transforming the way we work in ways we've never seen before, creating new opportunities and challenges that we need to understand in order to thrive in this new digital world."

**Why it's harmful:** This kind of copy could be written by any brand about any topic — it says nothing specific. Every sentence must carry real information or insight. If a sentence can be applied to any context without modification, it doesn't belong here.

✅ "In 2024, professionals who use AI completed 40% more tasks per week. (MIT Study, 2024)"

---

### 4. A carousel without reflection — just information
❌ Slide 1 data → Slide 2 data → Slide 3 data → CTA

**Why it's harmful:** Data with no emotional impact is forgotten within minutes. Memory is emotional — the reflection that "touches the soul" is what makes the reader save, share, and remember. Every carousel needs a moment of reflective pause before the CTA.

✅ Always include a "What this means for you in practice" slide before the CTA.

---

### 5. A generic CTA disconnected from the content
❌ "Follow us for more content!"
❌ "Visit the link in bio to learn more."
❌ "Save this post." (no context)

**Why it's harmful:** Generic CTAs reveal that the creator didn't think about the reader's next step. A good CTA connects the carousel's content to a specific action that's relevant to that reader in that moment.

✅ "Save this carousel. The next time someone tells you AI will replace you, you'll know exactly what to say."

---

### 6. More than 3 visible lines of text per slide
❌ Full paragraphs in carousel slides
❌ More than 4 points per slide
❌ Dense footnotes and references inside the slide

**Why it's harmful:** Carousels are consumed on mobile, on the move. Dense slides frustrate the reader and reduce swipe time. One idea per slide, expressed in the fewest possible words.

✅ Maximum 4-5 visible lines. One idea. One impact.

---

## NEVER DO — Design Anti-Patterns

### 7. Text without enough contrast over images or complex backgrounds
❌ Light text over a photo with no overlay
❌ Text in a color similar to the background
❌ Text shadow as the only contrast protection

**Why it's harmful:** Legibility on mobile under variable brightness requires a minimum contrast of 4.5:1 (WCAG AA). Illegible text = ignored slide = carousel abandoned before the end.

---

### 8. An inconsistent design system across slides
❌ A different font on slide 3
❌ A different color on slide 5 with no narrative justification
❌ Different spacing that looks like a mistake rather than intentional

**Why it's harmful:** Visual inconsistency creates a perception of unprofessionalism. Every slide must be immediately recognizable as part of the same carousel.

---

### 9. Slide 1 without a visual anchoring element
❌ Just text on slide 1 with no visual highlight
❌ A font too small on slide 1 to fit more text
❌ A layout identical to slide 2 — no differentiation of the hook

**Why it's harmful:** Slide 1 must be visually different from the rest. It must have the largest typographic emphasis (56px+ for the main data point) and maximum visual impact. It's the only slide that competes against the entire Instagram feed.

---

### 10. External dependencies in the HTML beyond Google Fonts
❌ Bootstrap, Tailwind, or any CSS CDN
❌ External images without a verified absolute path
❌ JavaScript of any kind
❌ Local fonts referenced by a relative path

**Why it's harmful:** Rendering via Playwright has no access to external dependencies not loaded at the moment of capture. Any unresolved dependency breaks the slide silently with no visible error.

---

## ALWAYS DO

1. **Check slide 1 as if you were a stranger in the feed** — Would you stop scrolling WITHOUT knowing what Sem Codar is? If not, rewrite the hook.

2. **Include at least one data point with a source in every carousel** — Verifiable data is the difference between authority and opinion. A real source turns the carousel into a reference.

3. **Render and verify slide 1 before rendering all the others** — A spacing or font error on slide 1 propagates across the whole carousel if it isn't caught early.

4. **Keep the caption under 2,000 characters** — Even though the limit is 2,200, hashtags take up space and the caption needs to breathe. Aim for 1,500-1,800 characters.

5. **Document the design system before creating the first HTML slide** — Colors, fonts, spacing. That document is the visual contract among all the slides.

6. **Ensure the second-to-last content slide has a reflection** — Not just information. A question, a statement that unsettles, or a perspective the reader didn't have before.
