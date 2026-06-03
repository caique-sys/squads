---
step: "01"
name: "Content Input"
type: checkpoint
description: The user defines the topic and the research period that will be turned into a carousel.
---

# 🛑 Checkpoint: Content Input

## For the Pipeline Runner

This is the pipeline's entry checkpoint. Ask the user for the topic and the research period.

## Request to the User

🎯 Let's create an Instagram carousel.

What is the **topic** you want to explore today?
It can be a broad theme (e.g., "AI for entrepreneurs"), a specific area (e.g., "no-code", "automations"), or any subject relevant to your audience.

What is the **research period**?
Examples: "last 24 hours", "last week", "March 2026".

Does this carousel have a **ClickUp task**? (optional)
If so, provide the task ID so the pipeline can close it automatically once finished.
Examples: `86ag7kzcf` — found in the URL `app.clickup.com/t/[ID]`
If there is no task, leave it blank or reply `skip`.

## Pipeline Runner Action

1. Receive the topic, period, and task_id (if provided) from the user
2. Save to `output/intake-brief.md` in the format below
3. Advance to Step 02 (Researcher — News Research)

## Save Format

```markdown
# Intake Brief

**Topic:** [topic provided by the user]
**Time Range:** [period provided by the user]
**ClickUp Task ID:** [task_id or "skip"]
**Date:** YYYY-MM-DD
```
