---
step: "07"
name: "Copy Approval"
type: checkpoint
depends_on: step-06
---

# 🛑 Checkpoint: Copy Approval

## For the Pipeline Runner

Present the user with the complete copy (all slides + caption) and wait for approval before passing to the Designer.

## Presentation Format for the User

Read `output/carousel-draft.md` and present in the format:

```
✍️ Carlos Carrossel finished the carousel copy!

📝 **SLIDE 1 (Hook):**
[Show the complete copy of slide 1]

📝 **SLIDES 2-N (Summary):**
[List one bullet per slide with the headline or main point]

📝 **CAPTION:**
[Show the first 150 chars]...
[Hashtags]

---
Is the copy good for the Designer to create the images?

1. ✅ Approve and advance to the Designer
2. 🔄 Request copy adjustments → Carlos redoes only what was requested
3. ↩️ Go back to the angle → Choose a different angle
```

## Pipeline Runner Action After Decision

### If option 1 (Approve):
- Advance to Step 08 (Davi Design — Visual Proposal)

### If option 2 (Copy adjustments):
- Collect the user's specific instructions
- Return to Step 06 with context of the requested corrections
- Carlos Carrossel redoes ONLY the indicated parts
- After corrections, return to Step 07

### If option 3 (New angle):
- Return to Step 05 (angle selection)
- Preserve the existing insights-brief.yaml
