---
task: "Validate and Publish"
order: 1
input:
  - art_png: output/art/art.png (the artwork PNG image)
  - art_concept: output/art-concept.md (caption + hashtags)
output:
  - publish_report: output/publish-report.md (publishing result with the post URL)
---

# Validate and Publish

Validates the artwork against the Instagram Graph API specs, presents a full preview to the user, waits for explicit confirmation, publishes, and reports the URL of the published post.

## Process

1. **Convert PNG to JPEG.** The Instagram API requires JPEG:
   ```bash
   sips -s format jpeg output/art/art.png --out output/art/art.jpg
   ```

2. **Validate technical specs:**
   - Format: JPEG ✓ (after conversion)
   - Dimensions: 1080×1080 or 1080×1350 pixels
   - File size: < 30MB
   - Caption: check that it does not exceed 2,200 chars
   - Hashtags: check that they are between 8-12

3. **Present a full preview to the user:**
   ```
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
   📋 Publishing Preview
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

   🖼️ Image: art.jpg ([dimensions] · [size])
   📝 Caption: [first 125 chars]...
   🏷️ Hashtags: [hashtag list]
   ✅ Validations: [status of each spec]

   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
   Confirm publishing? (yes/no)
   ```

4. **Wait for explicit confirmation from the user.** NEVER publish without an explicit "yes".

5. **Upload to Cloudinary.** Use Cloudinary (cloud: <YOUR_CLOUD_NAME>, preset: <YOUR_UPLOAD_PRESET>) to host the image and obtain the public URL of the JPEG.

6. **Publish via the Instagram Graph API:**
   - Endpoint: `POST /{ig-user-id}/media`
   - Parameters: `image_url`, `caption`, `media_type: IMAGE`
   - Wait for the container to be created (status FINISHED)
   - Publish with: `POST /{ig-user-id}/media_publish`

7. **Report the result.** After a successful publish:
   - Post URL (`https://www.instagram.com/p/{shortcode}/`)
   - Post ID
   - Publish time

8. **Save to output/publish-report.md.**

## Output Format

```markdown
# Publish Report

**Status:** PUBLISHED | FAILED
**Date/Time:** YYYY-MM-DD HH:mm
**Post ID:** [id]
**URL:** https://www.instagram.com/p/[shortcode]/

## Validated Specs
- Format: JPEG ✓
- Dimensions: [WxH] ✓
- Size: [X]MB ✓
- Caption: [X] chars ✓
- Hashtags: [X] tags ✓

## Failure Details *(if applicable)*
[API error + suggested fix]
```

## Quality Criteria

- [ ] PNG converted to JPEG before any upload
- [ ] All specs validated before the preview
- [ ] Preview presented with dimensions, size, and the first 125 chars of the caption
- [ ] Explicit confirmation from the user received before publishing
- [ ] Cloudinary used for upload (not imgbb)
- [ ] publish-report.md saved with the post URL

## Veto Conditions

Reject and do not publish if:
1. The caption exceeds 2,200 chars — present an error to the user
2. The user did not confirm explicitly
3. The JPEG file is larger than 30MB
