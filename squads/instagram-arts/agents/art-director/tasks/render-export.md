---
task: "Render and Export"
order: 2
input:
  - art_html: output/art/art.html (the artwork HTML file)
output:
  - art_png: output/art/art.png (the rendered PNG image)
  - render_status: Visual confirmation that the artwork is ready to publish
---

# Render and Export

Renders the artwork HTML as a PNG image via the image-creator skill, visually checks the quality, and confirms it is ready to publish.

## Process

1. **Render the HTML as PNG.** Use the image-creator skill to render `output/art/art.html` as `output/art/art.png`.

2. **Check the render visually.** After rendering, check:
   - Is the hero the visually dominant element? (largest, most contrasting)
   - Is the visual hierarchy clear? (hero → secondary → footer)
   - Is any text cut off or spilling out of the container?
   - Is the contrast adequate for reading?
   - Is the @goodyseo handle visible in the footer?
   - Is the overall composition impactful within 3 seconds of looking?

3. **Fix if needed.** If any check fails:
   - Return to the HTML and fix the specific problem
   - Re-render and re-check
   - Maximum 2 correction iterations

4. **Confirm the artwork is ready.** Present the rendered image to the Pipeline Runner with the verification status.

## Quality Criteria

- [ ] art.png rendered successfully (no error from the skill)
- [ ] Image checked visually — the hero is dominant
- [ ] Legible hierarchy: hero → secondary → footer
- [ ] No text cut off or in overflow
- [ ] @goodyseo visible in the footer
- [ ] The artwork communicates the main message in under 3 seconds

## Veto Conditions

Reject and fix the HTML if:
1. Text cut off or in overflow in the rendered PNG
2. The hero is not visually dominant in the image
3. @goodyseo missing or illegible
4. Visually insufficient contrast (text hard to read)
