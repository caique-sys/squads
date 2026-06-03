---
step: "06"
name: "Artwork Creation"
type: agent
agent: art-director
tasks:
  - create-art
  - render-export
depends_on: step-05
---

# Step 06: Artur Arte — HTML Artwork Creation and Rendering

## For the Pipeline Runner

Run Artur Arte's two tasks in sequence:

1. **create-art**: Creates the HTML file for the single-image artwork (1080×1080 or 1080×1350px), implementing the approved concept exactly
2. **render-export**: Renders the HTML as PNG via the image-creator skill, verifies it visually, and confirms it is ready

## Inputs for this Step

- `output/art-concept.md` → complete concept (format, hierarchy, copy, palette)

## Expected Outputs

- `output/art/art.html` → artwork HTML file
- `output/art/art.png` → rendered and verified PNG image

## Execution Mode

- **Mode:** Inline
- **Allowed skills:** image-creator (to render), image-fetcher (if needed)

## Quality Gate

Before advancing to Step 07, verify:
- [ ] art.html exists with the correct size (1080×1080 or 1080×1350)
- [ ] art.png exists (successful rendering)
- [ ] @goodyseo is visible in the image footer
- [ ] The hero is the visually dominant element
- [ ] No JavaScript is present in the HTML

If any check fails, Artur Arte must fix it before advancing.

## Note on Logo

If you need to include the GoodySEO logo in the artwork:
- Use file: `<path-to-your-brand-logo>/logo.png`
- Copy it to `output/art/logo-branco.png` before referencing it in the HTML
- Reference it with a relative path in the HTML
