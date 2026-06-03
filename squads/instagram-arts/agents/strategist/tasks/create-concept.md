---
task: "Create Visual Concept and Copy"
order: 1
input:
  - selected_insight: output/selected-insight.yaml (insight chosen by the user)
  - company_context: _opensquad/_memory/company.md
output:
  - art_concept: output/art-concept.md (complete concept + image copy + caption)
---

# Create Visual Concept and Copy

Receives the selected insight and creates the complete artwork concept: the visual format, the information hierarchy in the image, the copy for each layer, and the complete caption with hashtags.

## Process

1. **Read selected-insight.yaml.** Identify the chosen insight, the visual_anchor, and any adjustments from the user.

2. **Choose the visual format.** Select the format best suited to the insight:
   - **Stat Card** → the insight is a single, surprising numerical data point
   - **Tip Card** → the insight is a list of actionable practices or steps
   - **Infographic** → the insight involves a relationship between two or more data points
   - **Quote Card** → the insight is a powerful or counterintuitive statement
   - **Checklist Card** → the insight is a checklist or routine

3. **Define the image's visual hierarchy.** For each format, define:
   - **Hero (layer 1):** The main element — a data point, title, or statement. Maximum 10 words.
   - **Secondary (layer 2):** Context, explanation, or subtitle. Maximum 20 words.
   - **Support (layer 3, optional):** Bullet points, additional data, or steps. Maximum 6 items or 15 words per item.
   - **Footer (layer 4):** Data source + @goodyseo. Maximum 1 line.

4. **Write the complete image copy.** Each layer with the exact text that will appear in the artwork.

5. **Create the complete caption.** The caption amplifies what is in the image — it does not repeat it. Structure:
   - Hook (first 125 chars): creates urgency or curiosity based on the visual data point
   - Body: expands the context, explains the practical implication, tells the story behind the data
   - CTA: provocative question or specific action related to the topic
   - Hashtags: 8-12 tags, a mix of niche + mid-range + broad

6. **Save to output/art-concept.md.**

## Output Format

```markdown
# Artwork Concept — [Insight Title]

## Visual Format
[Stat Card / Tip Card / Infographic / Quote Card / Checklist Card]

**Rationale:** [Why this format is the best fit for this insight]

## Image Visual Hierarchy

**Hero (layer 1):**
[Exact text — maximum 10 words]

**Secondary (layer 2):**
[Exact text — maximum 20 words]

**Support (layer 3):** *(if applicable)*
- [Item 1]
- [Item 2]
- [Item 3]

**Footer (layer 4):**
Source: [Research/outlet name] • @goodyseo

## Suggested Color Palette

**Background:** [e.g., Deep navy #0F172A]
**Hero color (accent):** [e.g., Coral #FF6B6B]
**Secondary text:** [e.g., White #FFFFFF]
**Footer text:** [e.g., White 50% opacity]

## Complete Caption

[Hook — the first 125 chars that work as a standalone teaser]

[Body — context, practical implication, the story behind the data]

[CTA — specific question or action]

[AI disclosure if applicable]

## Hashtags

#hashtag1 #hashtag2 #hashtag3 [8-12 hashtags, a mix of niche + mid + broad]

## Data Source

**Research:** [Full name]
**Outlet:** [Outlet name]
**URL:** [Verified URL]
**Date:** [YYYY-MM-DD]
```

## Quality Criteria

- [ ] Visual format chosen with a clear rationale
- [ ] Hero has a maximum of 10 words and is the insight's visual_anchor
- [ ] The hierarchy has at least 3 layers (hero + secondary + footer)
- [ ] The image copy is lean — every word earns its space
- [ ] The caption opens with a strong hook in the first 125 chars
- [ ] The caption expands on the insight, it does not just repeat the image text
- [ ] The CTA is specific and connected to the topic
- [ ] Hashtags number between 8-12, a mix of niche and broad
- [ ] The data source is identified and verifiable

## Veto Conditions

Reject and redo if:
1. Hero has more than 10 words — it compromises the visual hierarchy
2. The caption only repeats the image text without adding context
3. The CTA is generic ("follow us", "link in bio") with no connection to the topic
4. The data point has no identifiable source in the image
