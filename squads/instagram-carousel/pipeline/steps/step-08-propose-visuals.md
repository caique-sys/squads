---
step: "08"
name: "Visual Proposal"
type: agent
agent: image-designer
tasks:
  - propose-visual-identities
depends_on: step-07
---

# Step 08: Davi Design — Visual Identity Proposals

## For the Pipeline Runner

Run Davi Design's propose-visual-identities task.

The Designer reads the final copy, understands the tone and content, and proposes **3 distinct visual identities** for the carousel. No HTML or images are created in this step — only the proposals are defined and documented.

## Inputs for this Step

- `output/carousel-draft.md` → final slide copy (tone, content, emotional moment)
- `_opensquad/_memory/company.md` → company context and approved visual direction
- `pipeline/data/anti-patterns.md` → visual patterns to avoid

## Expected Outputs

- `output/visual-identities.yaml` → 3 visual identity proposals with palette, typography, mood, and textual preview

## Execution Mode

- **Mode:** Inline
- **Allowed skills:** None (this task does not render images)

## Quality Gate

Before advancing to Step 09, verify:
- [ ] visual-identities.yaml exists with exactly 3 proposals
- [ ] Each proposal has: name, mood, bg_color, accent_color, font_family, preview_description
- [ ] The 3 proposals are visually distinct from one another (not variations of the same palette)
- [ ] No proposal uses a generic corporate palette (light blue + white + gray)

If any check fails, ask Davi Design to redo it with more distinction between the proposals.
