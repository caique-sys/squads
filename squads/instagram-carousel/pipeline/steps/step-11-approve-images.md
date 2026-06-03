---
step: "11"
name: "Image Approval"
type: checkpoint
depends_on: step-10
---

# 🛑 Checkpoint: Image Approval

## For the Pipeline Runner

Present the user with the rendered images and wait for explicit approval before publishing.

## Presentation Format for the User

```
🎨 Davi Design finished the slides!

🖼️ RENDERED SLIDES
[Show/list the images in output/slides/rendered/]:
- slide-01.png
- slide-02.png
- ... (total: N slides)

📝 APPROVED COPY
Slide 1: [headline of slide 1]
...

📱 CAPTION
[Show the first 200 chars of the caption]...

---
Are the images approved for publishing?

1. ✅ Approve and publish
2. 🔄 Request image adjustments → Davi redoes what was requested
3. 📝 Request copy adjustments → Carlos redoes, then Davi recreates the slides
4. ↩️ Change the visual identity → Go back to visual selection
```

## Pipeline Runner Action After Decision

### If option 1 (Approve):
- Advance to Step 12 (Reviewer — optional) or Step 13 (Publisher) if the Reviewer is skipped

### If option 2 (Visual adjustments):
- Collect the user's specific instructions
- Return to Step 10 with context of the corrections
- Davi Design redoes only the indicated slides/elements and re-renders
- After corrections, return to Step 11

### If option 3 (Copy adjustments):
- Collect the specific instructions
- Return to Step 06 with context of the corrections
- After copy corrections, return to Step 10 to re-render
- After re-rendering, return to Step 11

### If option 4 (New visual identity):
- Return to Step 09 (visual identity selection)
- Preserve the existing carousel-draft.md
