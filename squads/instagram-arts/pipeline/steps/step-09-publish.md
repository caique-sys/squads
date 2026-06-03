---
step: "09"
name: "Instagram Publishing"
type: agent
agent: publisher
tasks:
  - validate-publish
depends_on: step-08
---

# Step 09: Paula Post — Instagram Publishing

## For the Pipeline Runner

Run Paula Post's task in inline mode. She validates the technical specs, presents a full preview, waits for the user's explicit confirmation, and publishes the artwork to Instagram via the Graph API.

## Inputs for this Step

- `output/art/art.png` → artwork PNG image (will be converted to JPEG)
- `output/art-concept.md` → full caption + hashtags

## Expected Outputs

- `output/art/art.jpg` → JPEG image (converted from PNG for publishing)
- `output/publish-report.md` → result with post URL

## Execution Mode

- **Mode:** Inline
- **Skills:** instagram-publisher

## Technical Notes

- Use `media_type: IMAGE` (not CAROUSEL — this squad publishes a single image)
- Convert PNG to JPEG with sips before any upload
- Upload via Cloudinary (cloud: <YOUR_CLOUD_NAME>, preset: <YOUR_UPLOAD_PRESET>)
- Wait for the container's FINISHED status before publishing

## Quality Gate

After publishing:
- [ ] publish-report.md exists with status PUBLISHED or FAILED
- [ ] If PUBLISHED: post URL present in the report
- [ ] If FAILED: detailed error and suggested fix present
