---
step: "09"
name: "Visual Identity Selection"
type: checkpoint
depends_on: step-08
---

# 🛑 Checkpoint: Visual Identity Selection

## For the Pipeline Runner

Present the user with the 3 visual identities proposed by Davi Design and wait for a selection.

## Presentation Format for the User

Read `output/visual-identities.yaml` and present in the format:

```
🎨 Davi Design proposed 3 visual identities for the carousel.

---
1️⃣ [Name of identity 1] — [mood]
🎨 Background: [bg_color] | Accent: [accent_color] | Font: [font_family]
👁️ Visual: [preview_description — describes how it will look]

---
2️⃣ [Name of identity 2] — [mood]
...

---
3️⃣ [Name of identity 3] — [mood]
...

---
Which visual identity do you prefer for this carousel? (reply with the number)
Or: describe what you would change in one of the options
```

## Pipeline Runner Action After Selection

1. Record the selected identity and any adjustment
2. Save to `output/selected-visual.yaml`:

```yaml
visual_id: 1
name: "Identity name"
mood: "identity mood"
bg_color: "#000000"
accent_color: "#FF4757"
font_family: "Inter"
preview_description: "visual description"
user_adjustments: "[requested adjustments, or empty]"
selected_at: "YYYY-MM-DD HH:MM"
```

3. Advance to Step 10 (Davi Design — Slide Creation)

## Special Options

- **"another"** → Ask Davi Design to propose 3 new identities. Return to Step 08.
- **"[number] + adjustment"** → Record the adjustment in `user_adjustments` before advancing
