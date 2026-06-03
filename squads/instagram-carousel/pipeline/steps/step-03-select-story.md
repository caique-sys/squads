---
step: "03"
name: "News Selection"
type: checkpoint
depends_on: step-02
---

# 🛑 Checkpoint: News Selection

## For the Pipeline Runner

Present the user with the news stories found by the Researcher and wait for a selection before advancing to the Copywriter.

## Presentation Format for the User

Read `output/ranked-stories.yaml` and present in the format:

```
🔍 Researcher found [N] news stories about [topic].

Here are the most interesting ones, ranked by engagement potential:

---
1️⃣ [Title of story 1]
📰 [Source] — [Date]
🔗 [URL]
📝 [Summary in 1-2 lines]
⚡ Why it's viral: [why_interesting]

---
2️⃣ [Title of story 2]
...

---
Which story do you want to turn into a carousel? (reply with the number)
Or: "search more" if none interested you
```

## Pipeline Runner Action After Selection

1. Record the chosen story
2. Save to `output/selected-story.yaml`:

```yaml
story_id: 1
title: "Exact title of the story"
source: "Source name"
url: "Story URL"
date: "Story date"
summary: "2-3 line summary"
selected_at: "YYYY-MM-DD HH:MM"
```

3. Advance to Step 04 (Copywriter — Angle Generation)

## Special Options

- **"search more"** → Ask the Researcher to run new searches from different perspectives. Return to Step 02.
- **"[number] + adjustment"** → Record the adjustment alongside the selection in `user_notes` in selected-story.yaml
