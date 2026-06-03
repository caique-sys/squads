---
task: "Create Slides HTML"
order: 2
input:
  - carousel_draft: output/carousel-draft.md (final copy for each slide)
  - design_system: output/design-system.md (the defined design system)
  - anti_patterns: pipeline/data/anti-patterns.md
output:
  - slide_html_files: Individual HTML files for each slide in output/slides/
  - slide_preview: Slide 1 preview, visually verified before the batch
---

# Create Slides HTML

Create the self-contained HTML files for each carousel slide, strictly following the defined design system. Each slide is an independent 1080×1440px HTML file.

## Process

1. **Load the design system.** Read output/design-system.md. Copy the CSS token block that will be included in the `<style>` of EVERY HTML file.

2. **Create the base HTML template.** The base template includes:
   - Doctype + meta viewport
   - Google Fonts import via @import in the CSS
   - A minimal CSS reset (box-sizing, margin:0, padding:0)
   - The design system's CSS tokens
   - A fixed 1080×1440px container with overflow:hidden

3. **Create slide 1 (hook) as a prototype.** Implement slide 1 first, with maximum attention:
   - The main data point (hero data) in the largest font, in the accent color
   - A visual structure that communicates immediate impact
   - A visual scroll cue (e.g., an arrow SVG icon or "↓" text)
   - VERIFY IT VISUALLY before proceeding

4. **Verify the rendered slide 1.** Use the image-creator skill to render slide 1 as an image. Check:
   - Is the text legible and clear of the edges?
   - Is the contrast adequate?
   - Is the anchor data point at maximum visual prominence?
   - Is the layout balanced with no overflow?
   If anything is wrong, fix it before creating the remaining slides.

5. **Create slides 2 through N-1 (content).** For each content slide:
   - Reuse the base template and the CSS tokens
   - Vary the layout (not the design system) to keep the visual rhythm
   - Ensure "one idea per slide" is the guiding principle
   - Body font always ≥ 28px

6. **Create the reflection slide with special treatment.** Apply the visual treatment defined in the design system for the reflection slide (an alternate background or a distinct, spacious layout).

7. **Create the final CTA slide.** A CTA with a prominent visual element and two clear actions (save + engagement).

8. **Organize and name the files.** Save all of them in `output/slides/`:
   - `output/slides/slide-01.html`
   - `output/slides/slide-02.html`
   - ...
   - `output/slides/slide-0N.html`

## HTML Template Structure

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=1080">
  <title>Slide [N] — [Carousel Title]</title>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;700;900&display=swap');
    
    * { box-sizing: border-box; margin: 0; padding: 0; }
    
    :root {
      /* [CSS tokens from the design system — copy from design-system.md] */
    }
    
    body {
      width: 1080px;
      height: 1440px;
      overflow: hidden;
      font-family: var(--font-family);
      background: var(--bg-primary);
      color: var(--text-white);
    }
    
    .slide {
      width: 1080px;
      height: 1440px;
      padding: var(--padding-v) var(--padding-h);
      display: flex;
      flex-direction: column;
      justify-content: center;
      position: relative;
      overflow: hidden;
    }
    
    /* Rest of the slide-specific styles */
  </style>
</head>
<body>
  <div class="slide">
    <!-- Slide content here -->
  </div>
</body>
</html>
```

## Critical Rules for This Task

1. **NEVER** use JavaScript of any kind
2. **NEVER** reference external images other than the Google Fonts CDN
3. **NEVER** use external CSS frameworks (Bootstrap, Tailwind)
4. **NEVER** use local fonts — only Google Fonts via @import
5. **ALWAYS** include the Google Fonts @import in the `<style>` of EACH HTML file separately
6. **ALWAYS** use the fixed 1080×1440px body container — never responsive
7. **ALWAYS** ensure overflow: hidden is on the body to avoid clipped elements

## Quality Criteria

- [ ] Slide 1 rendered and visually verified before the others
- [ ] All slides use the same CSS tokens (same palette, same font)
- [ ] No text on any slide exceeds the container bounds
- [ ] Body font ≥ 28px on every slide
- [ ] The reflection slide has a distinct visual treatment per the design system
- [ ] No JavaScript present in any file
- [ ] All files are self-contained (no relative dependencies between them)

## Veto Conditions

Reject and fix if:
1. JavaScript found in any HTML file
2. Any external CDN other than Google Fonts
3. Text exceeding the container bounds (visible overflow)
4. Text-to-background contrast < 4.5:1 on any slide
