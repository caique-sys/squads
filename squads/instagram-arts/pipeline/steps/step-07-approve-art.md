---
step: "07"
name: "Artwork Approval"
type: checkpoint
depends_on: step-06
---

# 🛑 Checkpoint: Artwork Approval

## For the Pipeline Runner

Present the rendered artwork to the user for visual approval before publishing.

## Presentation to the User

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🎨 Artur created the artwork!
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🖼️ Rendered artwork: output/art/art.png

Check:
✓ Does the hero communicate the message in 3 seconds?
✓ Is the visual hierarchy clear?
✓ Is @goodyseo visible in the footer?
✓ Is the design on-brand and impactful?

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Is the artwork approved, or would you like adjustments?
(Approve / Describe the adjustments)
```

## Pipeline Runner Action

- If **approved**: advance to Step 08 (Vera Veredito — Quality Review)
- If **adjustments requested**: pass the feedback to Artur Arte to revise the HTML and re-render

Maximum of 2 correction cycles. After 2 cycles without approval, present to the user for a manual decision.
