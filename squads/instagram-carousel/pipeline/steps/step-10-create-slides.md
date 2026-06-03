---
step: "10"
name: "Slide Creation"
type: agent
agent: image-designer
tasks:
  - create-slides
  - render-export
depends_on: step-09
---

# Step 10: Davi Design — HTML Slide Creation and Rendering

## For the Pipeline Runner

Run Davi Design's two tasks in sequence:

1. **create-slides**: Creates individual HTML files for each slide in `output/slides/`, using the visual identity selected in `output/selected-visual.yaml`. Always verify the rendered slide 1 before the full batch.
2. **render-export**: Renders all slides as PNG via the image-creator skill, checks quality, and generates the manifest in `output/slides/rendered/manifest.json`

## Inputs for this Step

- `output/carousel-draft.md` → final copy for each slide
- `output/selected-visual.yaml` → selected visual identity (palette, font, mood)
- `pipeline/data/anti-patterns.md` → design mistakes to avoid

## Expected Outputs

- `output/design-system.md` → documented CSS design system (generated during create-slides)
- `output/slides/slide-01.html` through `output/slides/slide-0N.html` → HTML files for each slide
- `output/slides/rendered/slide-01.png` through `output/slides/rendered/slide-0N.png` → final images
- `output/slides/rendered/manifest.json` → manifest with the status of each image

## Execution Mode

- **Mode:** Inline
- **Allowed skills:** image-creator (to render the slides), image-fetcher (if needed)

## Quality Gate

Before advancing to Step 11, verify:
- [ ] design-system.md exists and reflects the selected visual identity
- [ ] All slide-0N.html files exist (the count should match carousel-draft.md)
- [ ] manifest.json exists and ready_to_publish is true
- [ ] All slides in the manifest have status "OK"

If manifest.json has ready_to_publish: false or any status other than "OK", Davi Design must fix the issues before advancing.

## Note on Visual Identity

Davi Design must implement **exactly** the identity selected in selected-visual.yaml. If the user specified adjustments in `user_adjustments`, apply those adjustments in the implementation.

## Note on Aspect Ratio

The squad uses 1080×1440px (3:4) by default. If the instagram-publisher skill reports an aspect ratio problem during publishing, Davi Design can be called back to re-export at 1080×1350px (4:5).
