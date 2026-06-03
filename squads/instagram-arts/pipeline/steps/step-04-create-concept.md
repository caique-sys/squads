---
step: "04"
name: "Visual Concept and Copy"
type: agent
agent: strategist
tasks:
  - create-concept
depends_on: step-03
---

# Step 04: Sofia Estratégia — Visual Concept and Copy

## For the Pipeline Runner

Run Sofia Estratégia's task in inline mode. She will create the complete artwork concept: visual format, information hierarchy, copy for each layer of the image, and the full caption with hashtags.

## Inputs for this Step

- `output/selected-insight.yaml` → chosen insight and any user adjustments
- `_opensquad/_memory/company.md` → GoodySEO context and tone of voice

## Expected Outputs

- `output/art-concept.md` → complete concept (format, hierarchy, image copy, caption, hashtags)

## Execution Mode

- **Mode:** Inline
- **Allowed skills:** web_search (to verify additional data if needed)

## Quality Gate

Before advancing to Step 05, verify:
- [ ] art-concept.md exists with a chosen and justified visual format
- [ ] The visual hierarchy has at least 3 layers (hero, secondary, footer)
- [ ] The hero has a maximum of 10 words
- [ ] The caption has a hook in the first 125 chars + body + CTA
- [ ] Hashtags between 8-12

If any check fails, ask Sofia Estratégia to revise the specific item.
