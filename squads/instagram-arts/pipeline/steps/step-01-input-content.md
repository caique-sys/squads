---
step: "01"
name: "Content Intake"
type: checkpoint
description: The user defines the topic and research time range to be transformed into a single-image artwork.
outputFile: output/research-focus.md
---

# 🛑 Checkpoint: Content Intake

## For the Pipeline Runner

This is the pipeline's entry checkpoint. Ask the user for the topic and research time range.

## Request to the User

🎯 Let's create an Instagram artwork.

What **topic** do you want to explore today?
It can be a broad topic (e.g., "SEO for small businesses"), a specific area (e.g., "AI automation", "Google Search Console"), or any subject relevant to the GoodySEO audience.

What is the **research time range**?
Examples: "last 24 hours", "last week", "March 2026".

Does this artwork have a **ClickUp task**? (optional)
If so, provide the task ID so the pipeline can close it automatically when finished.
Examples: `86ag7kzcf` — found in the URL `app.clickup.com/t/[ID]`
If there is no task, leave it blank or reply `skip`.

## Pipeline Runner Action

1. Receive the topic, time range, and task_id (if provided) from the user
2. Save to `output/intake-brief.md` in the format below
3. Advance to Step 02 (Researcher — Insight Search)

## Save Format

```markdown
# Intake Brief

**Topic:** [topic provided by the user]
**Time Range:** [time range provided by the user]
**ClickUp Task ID:** [task_id or "skip"]
**Date:** YYYY-MM-DD
```
