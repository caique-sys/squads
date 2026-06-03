---
task: "Render and Export"
order: 3
input:
  - slide_html_files: output/slides/slide-0*.html (all generated HTML files)
  - image_creator_skill: skills/image-creator/SKILL.md
output:
  - rendered_images: Rendered PNG images of each slide in output/slides/rendered/
  - export_manifest: output/slides/rendered/manifest.json with the list of ready images
---

# Render and Export

Render all the HTML slides as PNG images using the image-creator skill via Playwright. Verify each rendered image and produce the final manifest, ready for the Publisher.

## Process

1. **Read the image-creator skill.** Load `skills/image-creator/SKILL.md` to understand the exact call protocol. Follow the skill's instructions to the letter.

2. **Create the output directory.** Ensure `output/slides/rendered/` exists. If it does not, create it.

3. **Render slide 1 first.** Call the image-creator skill to render `output/slides/slide-01.html` → `output/slides/rendered/slide-01.png`.
   - Verify the result visually after the first render
   - Confirm: correct dimensions (1080×1440), legible text, no overflow
   - If there is a problem, identify the cause in the HTML and fix it before continuing

4. **Render all slides in sequence.** Once slide 1 is confirmed correct, render all the rest:
   - slide-02.html → slide-02.png
   - slide-03.html → slide-03.png
   - ... (all slides)

5. **Batch quality check.** For each rendered image:
   - Does the file exist and is it uncorrupted?
   - Dimensions: 1080×1440px?
   - File size: under 30MB (the Instagram API limit)?
   - Visually: legible text, no clipped elements?

6. **Generate manifest.json.** Create the manifest file that the Publisher will read to run the upload.

## Manifest Format

Save to `output/slides/rendered/manifest.json`:

```json
{
  "carousel_title": "[Carousel title]",
  "render_date": "YYYY-MM-DD",
  "slide_count": 7,
  "format": "PNG",
  "dimensions": "1080x1440px",
  "aspect_ratio": "3:4",
  "total_size_mb": 12.4,
  "slides": [
    {
      "order": 1,
      "filename": "slide-01.png",
      "path": "output/slides/rendered/slide-01.png",
      "size_kb": 1240,
      "status": "OK"
    },
    {
      "order": 2,
      "filename": "slide-02.png",
      "path": "output/slides/rendered/slide-02.png",
      "size_kb": 980,
      "status": "OK"
    }
  ],
  "caption_path": "output/carousel-draft.md",
  "ready_to_publish": true,
  "notes": ""
}
```

## Critical Notes

1. **The image-creator skill is the rendering mechanism.** Read and follow EXACTLY the protocol described in `skills/image-creator/SKILL.md`. Do not attempt to render any other way.

2. **Slide 1 is the validation before the batch.** A systemic error (such as a missing font or container overflow) will show up on slide 1. Fixing it before rendering the rest saves time.

3. **A file over 30MB is a critical error for the Publisher.** If any slide PNG is over 30MB, report it immediately — the Instagram API rejects the upload.

4. **⚠️ Watch the aspect ratio for the API:*** The 1080×1440px (3:4) format may need to be validated against the Instagram Graph API. If the Publisher reports an aspect ratio problem, note that the slide may need to be re-exported at 1080×1350px (4:5). Record this point in the manifest's "notes" field.

## Quality Criteria

- [ ] All slides rendered with the correct dimensions
- [ ] No slide file over 30MB
- [ ] manifest.json generated with the complete list and the status of each slide
- [ ] ready_to_publish: true only if ALL slides passed the check
- [ ] Slide 1 visually verified before the full batch

## Error Handling

| Error | Action |
|------|------|
| Font not loaded (system text) | Check the @import in the HTML, fix it, and re-render |
| Text outside the container | Fix the CSS of the problem slide and re-render |
| File over 30MB | Compress or convert to JPEG before continuing |
| Render fails completely | Check whether Playwright/image-creator is available |
