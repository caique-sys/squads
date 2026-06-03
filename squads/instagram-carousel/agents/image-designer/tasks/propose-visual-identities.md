---
task: "Propose Visual Identities"
order: 1
input:
  - carousel_draft: output/carousel-draft.md (final slide copy — tone and content)
  - company_context: _opensquad/_memory/company.md
  - anti_patterns: pipeline/data/anti-patterns.md
output:
  - visual_identities: 3 distinct visual identity proposals (output/visual-identities.yaml)
---

# Propose Visual Identities

Before creating any HTML or image, propose 3 distinct visual identities for the user to choose from. Each identity is a cohesive system: color palette, typography, and visual style that amplifies the tone of the content.

## Process

1. **Read carousel-draft.md.** Identify the emotional tone of the content: is it urgent? reflective? provocative? educational? The design should amplify that emotion, not contradict it.

2. **Create 3 distinct visual identities.** Each must have a clear visual personality that differs from the others. Rules:
   - Bold and colorful is the squad's DNA — never a generic corporate palette (blue + white + gray)
   - Each identity has exactly 1 accent color (not 2+)
   - The 3 identities must be visibly distinct (not variations of the same palette)

3. **For each identity, define:**
   - **Name**: identifies the proposal (e.g., "Neon Night", "Solar Bold", "Deep Focus")
   - **Mood**: 2-3 words describing the visual feel (e.g., "urgent and vibrant", "intellectual and dark")
   - **bg_color**: main background color (hex)
   - **accent_color**: the single accent color (hex)
   - **font_family**: Inter or Poppins
   - **font_weight_hero**: hero font weight (900 recommended)
   - **preview_description**: how it will look in practice (2-3 descriptive lines)

4. **Indicate the recommended identity** with a justification based on the tone of the content.

5. **Save to `output/visual-identities.yaml`.**

## Reference Palettes (a starting point, not a limit)

- **Deep Navy + Coral**: bg #0A0E1A, accent #FF4757 — urgent, tech, modern
- **Black + Electric Blue**: bg #0D0D0D, accent #1E90FF — cool, analytical, authoritative
- **Deep Purple + Neon Green**: bg #1A0A2E, accent #00FF88 — creative, innovative, future-facing
- **Dark Forest + Gold Yellow**: bg #0A1A0A, accent #FFD700 — premium, confident, established
- **Charcoal + Vibrant Orange**: bg #1A1A1A, accent #FF6B35 — energetic, actionable, motivational

## Output Format

```yaml
content_tone: "Emotional tone identified in the content"

identities:
  - id: 1
    name: "Identity name"
    mood: "Adjectives describing the visual feel"
    bg_color: "#0A0E1A"
    accent_color: "#FF4757"
    secondary_text_color: "#AAAAAA"
    font_family: "Inter"
    font_weight_hero: 900
    preview_description: |
      Deep navy dark background. Data and numbers in electric coral with maximum contrast.
      Pure white body text. A sense of tech urgency — it looks like a metrics dashboard.
      The reflection slide uses the accent at 10% opacity as an alternate background.

  - id: 2
    name: "..."

  - id: 3
    name: "..."

recommended_identity: 1
recommendation_reason: "Why this identity best amplifies the tone of the content"
```

## Quality Criteria

- [ ] Exactly 3 identities proposed
- [ ] All 3 are visibly distinct (different palettes, not variations)
- [ ] None uses a generic corporate palette (light blue + white + gray)
- [ ] Each identity has exactly 1 accent_color
- [ ] preview_description is descriptive enough for the user to visualize it without seeing the image
- [ ] The recommended identity has a justification based on the tone of the content

## Veto Conditions

Reject and redo if:
1. Two identities are variations of the same palette (e.g., two shades of dark blue)
2. Any identity uses more than 1 accent_color
3. preview_description is vague ("a nice visual" is not acceptable)
