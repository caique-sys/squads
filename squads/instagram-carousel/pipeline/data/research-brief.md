# Research Brief — Instagram Carousel Squad
**Squad:** instagram-carousel
**Prepared:** 2026-03-03
**Domains researched:** 4

---

## Domain 1: Copywriting for Instagram Carousels

### Key Findings

1. **The first slide decides everything.** Carousels that stop the scroll use provocative headlines, challenging questions, or surprising statistics in the first 125 characters. The value promise must be clear and immediate.
   - Confidence: HIGH | Sources: Hootsuite, Planoly, Sked Social, 2024-2025

2. **Educational carousels generate the most saves.** Posts that teach something concrete (step-by-step, myths vs. facts, revealing data) accumulate saves — the most important signal for the Instagram algorithm in 2025.
   - Confidence: HIGH | Sources: Growth Curve, Full Stop Social Media, 2025

3. **The PAS (Problem-Agitate-Solution) structure is the most effective for tech/AI content.** Slide 1 presents the problem, slides 2-3 deepen the pain or reveal the surprising data, slides 4-6 deliver the solution, and the final slide has a clear CTA.
   - Confidence: HIGH | Sources: Octospark, Thistle Media, 2025

4. **Each slide should carry ONE idea.** Excessive density per slide reduces dwell time. A maximum of 3-4 visible lines of text per slide.
   - Confidence: HIGH | Sources: Avramify, Hootsuite, 2025

5. **The final CTA should be specific and action-oriented.** "Save it so you don't lose it", "Comment X", and "Share with someone who needs to see this" outperform generic CTAs like "Follow us".
   - Confidence: HIGH | Sources: Buffer, Resont, 2025

### Frameworks Found
- **PAS** (Problem-Agitate-Solution): Most effective for awareness content in tech/AI
- **AIDA** (Attention-Interest-Desire-Action): Ideal for first exposure to the brand
- **Myth vs. Fact**: Performs exceptionally well in technology and AI niches
- **Data-first storytelling**: Data → Context → Implication → Action

### Trending Angles for Tech/AI Carousels
- "You're doing X wrong and don't even know it" — Lifecycle: Growth
- "The data the media doesn't show you" — Lifecycle: Growth
- "What happens when you compare A vs. B" — Lifecycle: Emerging
- "Step-by-step on how to do X without knowing how to code" — Lifecycle: Mature but effective

---

## Domain 2: Bold, Colorful Visual Design for Tech/AI on Instagram

### Key Findings

1. **Hyper-brights and digital gradients dominate the tech feed in 2025.** Neon palettes, extreme contrasts, and AI-UI-inspired gradients are the dominant trend for technology and digital education brands.
   - Confidence: HIGH | Sources: AZ Media Maven, Versa Creative, 2025

2. **Chunky, bold typography as the visual protagonist.** Heavy sans-serif fonts (700+ weight) at a large size with plenty of surrounding space create immediate visual impact. Inter, Montserrat, and Poppins lead the choices for tech.
   - Confidence: HIGH | Sources: Accio, Font Fabric, Aesthetic Speaking, 2025

3. **One visual idea per slide, no clutter.** Bold design works with few colors (3-5 max) and high contrast. Solid backgrounds or simple gradients outperform complex backgrounds for educational slides.
   - Confidence: HIGH | Sources: Avramify, Hootsuite, 2025

4. **WCAG AA ratio (4.5:1) is the mandatory minimum.** White text on a dark background or dark text on a light background. Never text over an image without a protective overlay.
   - Confidence: HIGH | Source: Image Designer agent spec

5. **Vertical carousels (1080×1440px or 1080×1350px) take up more screen and drive more engagement.** Instagram updated to favor the 4:5 ratio in feeds. The 3:4 ratio (1080×1440) also works well.
   - Confidence: HIGH | Sources: Hootsuite, Social Media Today, 2025

### Design System Recommendations for Sem Codar
- **Primary color:** Dark navy or deep black (a background that makes vibrant colors pop)
- **Accent:** A single vibrant color per series (coral, electric blue, neon green) for visual consistency
- **Text:** Pure white (#FFFFFF) on dark backgrounds — maximum contrast
- **Highlight:** Gold yellow or neon green for important numbers and data
- **Font:** Inter or Poppins — professional, legible, tech-friendly

---

## Domain 3: Instagram Engagement Psychology (Carousels)

### Key Findings

1. **"Saves" and "shares" carry 5x more weight than likes in the 2025 algorithm.** Content that drives saves (checklists, data, tutorials) is prioritized by the algorithmic feed.
   - Confidence: HIGH | Sources: Growth Curve, Buffer, Social Media Today, 2025

2. **Instagram re-shows carousels to users who scrolled without engaging.** If a user passed slide 1 without interacting, Instagram may re-present the carousel starting from a different slide. This means each slide must be strong enough to be an "entry point".
   - Confidence: HIGH | Sources: Buffer, Growthcurve, 2025

3. **The average retention time on carousels (6-8 slides) is 3x higher than on single posts.** Swiping creates progressive commitment — each slide generates a micro-investment from the reader that engages them more.
   - Confidence: HIGH | Source: Sked Social, Hootsuite, 2025

4. **Carousels with music get amplified reach (eligible for the Reels tab).** Adding an audio track increases distribution without needing to produce a video.
   - Confidence: MEDIUM | Source: YouTube creators, Instagram updates, 2025

5. **A question in the caption increases comments by 40%.** A direct question at the end of the caption ("Have you been through this?", "What was your reaction?") is the most effective trigger for comments.
   - Confidence: MEDIUM | Sources: Nextleveldata, Fullstop Social, 2025

### Psychological Triggers that Drive Carousel Engagement
- **Curiosity gap**: Show that an answer exists without revealing it on slide 1 (open loop)
- **Social proof + FOMO**: Data revealing that others are already doing something
- **Cognitive dissonance**: A statement that contradicts what the reader believes
- **Completeness drive**: "Swipe to see the 5 steps" activates the desire to complete the sequence
- **Identity-based content**: "If you use AI, you need to know this" — becomes part of the reader's identity

---

## Domain 4: Instagram Graph API — Publishing Carousels

### Key Findings

1. **Carousels support 2 to 10 images or videos.** Each carousel post counts as 1 item against the 100 posts/24h API limit.
   - Confidence: HIGH | Source: Meta for Developers, 2025

2. **Mandatory format: JPG or PNG.** JPEG is the most compatible. PNG is accepted but converting to JPEG is recommended for better compatibility.
   - Confidence: HIGH | Source: Meta for Developers, Sprout Social, 2025

3. **All carousel images must have the same aspect ratio.** The API defaults to 1:1 if not specified. For a vertical feed (4:5): 1080×1350px. For the 3:4 format used in the squad: 1080×1440px needs to be validated.
   - Confidence: HIGH | Source: Meta for Developers, AdManage, 2025

4. **The images must be on a publicly accessible server.** Instagram curls the URLs when creating the media containers. Tools like imgbb are used for temporary hosting before publishing.
   - Confidence: HIGH | Source: Meta for Developers, Stack Overflow, 2025

5. **A 3-step process: individual containers → carousel container → publish.** The instagram-publisher skill already abstracts this entire process.
   - Confidence: HIGH | Source: Meta for Developers, instagram-publisher skill, 2025

6. **IMPORTANT — 2025 Deprecation:** As of May 2025, the Graph API requires using the new objects (IG User, IG Media) instead of the legacy ones (Instagram User, Instagram Media). The instagram-publisher skill must be updated to use the new endpoints.
   - Confidence: HIGH | Source: Meta for Developers, 2025

### API Specs Summary
| Field | Value |
|-------|-------|
| Format | JPG / PNG |
| Images per carousel | 2-10 |
| Aspect ratio | Consistent across slides |
| Max file size | 30MB |
| Max caption | 2,200 characters |
| Recommended hashtags | 5-8 |
| Post limit | 100 / 24h |

---

## Gaps Identified
- We did not find specific data on the average CTR of carousels for the No-Code/AI niche in Brazil
- The exact 1080×1440 (3:4) format needs to be validated against the API — the officially supported format is 4:5 (1080×1350). It may be necessary to adjust to 1080×1350px
- There is no data on the best posting time specifically for the tech audience in Brazil (general recommendation: Tuesday to Friday, 7-9 am or 6-8 pm Brasília time)
