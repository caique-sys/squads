---
step: "13"
name: "Publish to Instagram"
type: agent
agent: publisher
tasks:
  - validate-publish
depends_on: step-12
---

# Step 13: Paula Post — Publish to Instagram

## For the Pipeline Runner

Run Paula Post's validate-publish task to publish the carousel to Instagram.

**ATTENTION: This step only runs after explicit user approval in Step 11.**

## Inputs for this Step

- `output/slides/rendered/manifest.json` → list of images ready for upload
- `output/carousel-draft.md` → final caption and hashtags
- `output/review-final.md` → confirmation of quality approval (if Step 12 was run)
- `skills/instagram-publisher/SKILL.md` → publishing protocol

## Expected Outputs

- `output/publish-report.md` → complete publishing report with the post URL

## Execution Mode

- **Mode:** Inline
- **Skills:** instagram-publisher (primary), no other skills

## Quality Gate

Before starting the publishing process:
- [ ] manifest.json has ready_to_publish: true
- [ ] User approval in Step 11 was recorded
- [ ] If Step 12 was run: review-final.md has an APPROVE verdict

If any gate fails, STOP and report to the user. Never publish without all gates passing.

## After Publishing

### Success:
```
🎉 Carousel published to Instagram!

📱 Post URL: https://www.instagram.com/p/[id]/
⏰ Published at: YYYY-MM-DD HH:MM (Brasília time)
📊 Slides published: N

The complete report is saved in output/publish-report.md.

Want to create a new carousel?
```

### Failure:
```
❌ Publishing failed.

Error: [exact API message]
Likely cause: [analysis]
What to do now: [specific next step]

The files are saved in output/ and can be published
manually or after fixing the problem.
```

## Post-Execution: Memory Update

After successful publishing, record in `_memory/memories.md`:
- Date and title of the published carousel
- Source story + angle used
- Review score (if Step 12 was run)
- Post URL
- Notes on what worked well
