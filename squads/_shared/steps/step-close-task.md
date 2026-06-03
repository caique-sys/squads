---
step: "close-task"
name: "Close Task in ClickUp"
type: agent
agent: pm
squad_integration: project-management
description: >
  Mandatory final step for all squads. Marks the ClickUp task as
  complete and records the delivery summary as a comment.
---

# Final Step: Close Task in ClickUp

## For the Pipeline Runner

This is the last step of any pipeline. Once the delivery is completed and approved,
this step notifies the project-management squad by closing the task in ClickUp.

**This step is mandatory.** No pipeline is complete without it.

## Required Inputs

Retrieve the ClickUp `task_id` from the `output/intake-brief.md` file.

If the file does not contain the task_id, or if it does not exist, ask the user:

> 📋 To close this task in ClickUp, I need the **task ID**.
> You can find the ID in the task URL: `app.clickup.com/t/[ID]`
> What is the ID? (e.g., `86ag7kzcf` — if there is no task, type `skip`)

If the user types `skip`, record the delivery locally only and finish.

## Pipeline Runner Actions

### 1. Fetch the task (if task_id is available)

Use `mcp__claude_ai_ClickUp__clickup_get_task` with the task_id to confirm
that the task exists and is in the correct workspace.

### 2. Add a delivery comment

Use `mcp__claude_ai_ClickUp__clickup_create_task_comment` with the task_id and the
following comment template:

```
✅ Delivery completed by the [SQUAD NAME] squad

**Delivery summary:**
[Describe in 2-4 lines what was produced/delivered]

**Generated artifacts:**
[List the main outputs: files, links, URLs, etc.]

**Completion date:** [YYYY-MM-DD]
**Squad:** [squad name]
```

### 3. Mark as complete

Use `mcp__claude_ai_ClickUp__clickup_update_task` with:
- `task_id`: the task ID
- `status`: `"complete"`

### 4. Confirm to the user

Display a confirmation message:

```
✅ Task [TASK NAME] closed in ClickUp!
🔗 https://app.clickup.com/t/[task_id]

Pipeline completed successfully.
```

## Error Handling

- If the task is not found: inform the user and finish without error
- If the status is already `complete`: just record the comment and inform the user
- If the ClickUp MCP is not available: save the record to `output/clickup-pending.md`
  for later manual closing

## Fallback Format (output/clickup-pending.md)

```markdown
# ClickUp — Pending Closure

**Task ID:** [task_id or "unknown"]
**Pipeline:** [squad name]
**Date:** YYYY-MM-DD
**Status:** Pending manual closure

## Delivery
[delivery summary]
```
