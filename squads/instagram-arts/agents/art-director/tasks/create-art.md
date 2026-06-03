---
task: "Create Art HTML"
order: 1
input:
  - art_concept: output/art-concept.md (complete concept + copy + palette)
output:
  - art_html: output/art/art.html (the artwork HTML file, 1080×1080px or 1080×1350px)
---

# Create Art HTML

Creates the self-contained HTML file for the single-image artwork, implementing exactly the concept defined in art-concept.md. The artwork is a 1080×1080px (or 1080×1350px) HTML file that will be rendered via Playwright.

## Process

1. **Read art-concept.md.** Identify:
   - The chosen visual format (Stat Card, Tip Card, Infographic, Quote Card, Checklist Card)
   - The complete hierarchy (hero, secondary, support, footer)
   - The color palette (background, hero color, secondary text, footer)
   - The exact copy for each layer

2. **Define the artwork size:**
   - Use **1080×1080px** as the default (1:1 square, best for the grid)
   - Use **1080×1350px** (4:5) if the concept needs more vertical space (e.g., a Checklist with 6 items, a complex Infographic)

3. **Create the HTML based on the format:**

   **Required structure for ALL formats:**
   - Import Google Fonts (Inter or Poppins)
   - A fixed-size container at the defined size
   - The hierarchy hero → secondary → support → footer
   - The @goodyseo handle in the footer

   **For Stat Card:**
   - Centered hero number, font 100-160px, accent color
   - Context below at 32-40px
   - Source in the footer at 50% opacity

   **For Tip Card:**
   - Prominent title (hero), font 56-72px
   - A list of bullets/steps with icons at 28-36px
   - Generous spacing between items (line-height 1.8+)

   **For Infographic:**
   - Main data point highlighted (hero)
   - Inline SVG visual elements for relationships between data points (bars, arrows, simple icons)
   - A clear top-down reading hierarchy

   **For Quote Card:**
   - Large decorative quotation marks (SVG or Unicode character, 80px+)
   - The quote in a large, well-spaced font (48-64px)
   - Source/author in the footer

   **For Checklist Card:**
   - Title at the top (hero)
   - Visual checkboxes (□ or ○) at 28-32px with text alongside
   - Consistent spacing between items

4. **Check the hierarchy before rendering.** Is the hero element the largest and most contrasting? Does the eye know where to start?

5. **Save to `output/art/art.html`.**

## HTML Template Structure

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=1080">
  <title>Artwork — GoodySEO</title>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;700;900&display=swap');

    * { box-sizing: border-box; margin: 0; padding: 0; }

    :root {
      --bg: #0F172A;          /* Background */
      --accent: #FF6B6B;      /* Hero color */
      --text-primary: #FFFFFF;
      --text-muted: rgba(255,255,255,0.5);
      --font: 'Inter', sans-serif;
    }

    body {
      width: 1080px;
      height: 1080px; /* or 1350px depending on the format */
      overflow: hidden;
      font-family: var(--font);
      background: var(--bg);
      color: var(--text-primary);
    }

    .art {
      width: 1080px;
      height: 1080px; /* or 1350px */
      padding: 72px 80px;
      display: flex;
      flex-direction: column;
      justify-content: center;
      align-items: center;
      position: relative;
      text-align: center;
      overflow: hidden;
    }

    /* Format-specific styles here */
  </style>
</head>
<body>
  <div class="art">
    <!-- Artwork content here -->
  </div>
</body>
</html>
```

## Critical Rules

1. **NEVER** use JavaScript of any kind
2. **NEVER** reference external images (only Google Fonts via @import is allowed)
3. **NEVER** use external CSS frameworks (Bootstrap, Tailwind)
4. **ALWAYS** use a fixed-size container (not responsive)
5. **ALWAYS** have overflow: hidden on the body
6. **ALWAYS** include @goodyseo in the artwork footer
7. **ALWAYS** confirm that the hero is the visually dominant element
8. **Minimum font:** 28px for body text, 64px for the hero

## Quality Criteria

- [ ] HTML created at the correct size (1080×1080 or 1080×1350)
- [ ] The visual format implements exactly the concept from art-concept.md
- [ ] The hero is the visually dominant element (largest + most contrasting)
- [ ] The 3-layer hierarchy is visible: hero → secondary → footer
- [ ] @goodyseo present in the footer
- [ ] No JavaScript present
- [ ] Hero contrast ≥ 4.5:1 against the background
- [ ] No text exceeds the container's boundaries

## Veto Conditions

Reject and fix if:
1. JavaScript found in the HTML
2. @goodyseo missing from the footer
3. The hero is not the visually dominant element
4. Text exceeding the container's boundaries
5. Contrast below 4.5:1 between text and background
