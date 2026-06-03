---
step: "03"
name: "Insight Selection"
type: checkpoint
depends_on: step-02
outputFile: output/selected-insight.yaml
---

# 🛑 Checkpoint: Insight Selection

## For the Pipeline Runner

Present the insights ranked by Ângela Ângulo and ask the user to choose which one to turn into artwork. Record the choice and any adjustments in selected-insight.yaml.

## Presentation to the User

Read `output/ranked-insights.yaml` and present it in the following format:

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🔍 Ângela found [N] insights about "[topic]"
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

#1 (Score: X) — [Insight title]
📌 Visual anchor: [visual_anchor]
📰 Source: [source] · [date]
💡 Why it will engage: [why_shareable]

#2 (Score: X) — [Insight title]
📌 Visual anchor: [visual_anchor]
📰 Source: [source] · [date]
💡 Why it will engage: [why_shareable]

[... continue for all insights]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Which insight do you want to turn into artwork?
Enter the number (1-[N]) and add adjustments if you'd like.
```

## Pipeline Runner Action

1. Receive the chosen number and any adjustments from the user
2. Save to `output/selected-insight.yaml`:

```yaml
selected_rank: [chosen number]
title: "[insight title]"
visual_anchor: "[visual anchor]"
source: "[source]"
url: "[url]"
date: "[date]"
summary: "[summary]"
user_adjustments: "[user adjustments or notes, or 'none']"
```

3. Advance to Step 04 (Sofia Estratégia — Visual Concept and Copy)
