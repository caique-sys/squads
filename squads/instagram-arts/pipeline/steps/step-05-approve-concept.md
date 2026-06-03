---
step: "05"
name: "Concept Approval"
type: checkpoint
depends_on: step-04
---

# 🛑 Checkpoint: Visual Concept and Copy Approval

## For the Pipeline Runner

Present the concept created by Sofia Estratégia to the user for approval before creating the artwork.

## Presentation to the User

Read `output/art-concept.md` and present it in the following format:

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
💡 Sofia created the artwork concept
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎨 Format: [visual format]

📋 Image Hierarchy:
   HERO: [hero text]
   Secondary: [secondary text]
   Support: [support items, if any]
   Footer: [source + @goodyseo]

🎨 Palette: [background + accent + text]

📝 First lines of the caption:
   [first 125 chars of the hook]...

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Is the concept good, or would you like adjustments?
(Approve / Describe the adjustments)
```

## Pipeline Runner Action

- If **approved**: advance to Step 06 (Artur Arte — Artwork Creation)
- If **adjustments requested**: pass the feedback to Sofia Estratégia to revise art-concept.md and present again

Maximum of 2 revision cycles. After 2 cycles without approval, present to the user for a manual decision.
