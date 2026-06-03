---
task: "Validate and Publish"
order: 1
input:
  - manifest: output/slides/rendered/manifest.json
  - carousel_draft: output/carousel-draft.md (to read the final caption)
  - review_final: output/review-final.md (confirm it passed review)
  - instagram_publisher_skill: skills/instagram-publisher/SKILL.md
output:
  - publish_report: A publishing report with the post URL in output/publish-report.md
  - post_url: The URL of the published Instagram post
---

# Validate and Publish

Validate every technical requirement before publishing and run the publish to Instagram via the instagram-publisher skill. Never publish without explicit user confirmation.

## Process

1. **Read the instagram-publisher skill.** Load `skills/instagram-publisher/SKILL.md` and understand the EXACT call protocol. Follow the skill's instructions to the letter.

2. **Confirm the content was approved.** Read output/review-final.md and verify the verdict is "APPROVE". If there is no review file or the verdict is "REJECT", STOP and report — never publish unapproved content.

3. **Read manifest.json.** Load output/slides/rendered/manifest.json. Verify:
   - ready_to_publish: true?
   - slide_count: between 2 and 10?
   - No file larger than 30MB?
   - All slides with status "OK"?

4. **Read the caption from carousel-draft.md.** Extract the full optimized caption. Verify:
   - Under 2,200 characters?
   - Hashtags at the end (not in the middle of the text)?
   - A strong opening in the first 125 characters?

5. **Present a full preview to the user.** BEFORE any publish:
   - List all images with their dimensions and size
   - Show the first 200 chars of the caption
   - Show the hashtags
   - Show the slide count
   - Wait for explicit confirmation: "confirm publication" or equivalent

6. **Run the publish via the instagram-publisher skill.** After the user confirms:
   - Follow the skill's protocol to upload the individual containers
   - Assemble the carousel container
   - Publish the container
   - Capture the post URL and ID

7. **Report the result.** Success or failure, always with full details.

## confirmation_gate

**NEVER run step 6 without having received explicit user confirmation in step 5.**

Examples of valid confirmation:
- "confirm"
- "go ahead and publish"
- "yes"
- "publish"
- "go for it"

Examples of NON-confirmation:
- Silence/no response
- "ok" (ambiguous — ask for clarification)
- "almost" / "I think so" (ask for firm confirmation)

## Instagram Graph API Requirements (2025)

| Requirement | Value | Status Check |
|-----------|-------|-------------|
| Format | JPEG or PNG | Verify in the manifest |
| Slides per carousel | 2-10 | Verify in the manifest |
| Max caption | 2,200 chars | Count chars in the caption |
| Recommended hashtags | 5-8 | Count hashtags |
| Max file size | 30MB | Verify in the manifest |
| Aspect ratio | Consistent across all | Verify in the manifest |
| ⚠️ API Objects (2025) | Use IG User, IG Media (not the legacy ones) | Ensure in the skill |

## Output Format

Save to `output/publish-report.md`:

```markdown
# Publish Report — [Carousel Title]
**Publisher:** Paula Post
**Date:** YYYY-MM-DD HH:MM (Brasília time)
**Status:** SUCCESS ✅ | FAILED ❌

## Post Details
- **Post URL:** https://www.instagram.com/p/[post_id]/
- **Post ID:** [id]
- **Account:** @[handle]
- **Published at:** YYYY-MM-DD HH:MM BRT

## Content Published
- Slides: X images
- Caption length: X characters
- Hashtags: [list]

## Validation Summary
- [ ] Approved by Vera Veredito: YES
- [ ] Manifest ready_to_publish: YES
- [ ] Instagram specs validated: YES
- [ ] User confirmation received: YES

## Error Log (if FAILED)
- Error: [exact message]
- Likely cause: [analysis]
- Suggested next step: [action]
```

## Quality Criteria for This Task

- [ ] Final review read and APPROVE verdict confirmed BEFORE any publish
- [ ] Preview presented to the user with confirmation received BEFORE the publish
- [ ] The publish report includes the real post URL (not a placeholder)
- [ ] On failure, the error is reported with enough detail for diagnosis

## Error Handling

| Error | Action |
|------|------|
| ready_to_publish: false in the manifest | Stop and alert — do not publish |
| Caption over 2,200 chars | Truncate only with user approval |
| API error 400 (invalid format) | Check the manifest specs, suggest re-conversion |
| Error 401 (authentication) | Alert about an expired token — do not retry without a new token |
| Aspect ratio error | Check whether 1080×1440 was accepted; suggest re-conversion to 1080×1350px |
