---
task: "implement-fixes"
order: 1
agent: fixer
input: "output/priority-matrix.md (approved items) + crawl-issues.md + gsc-analysis.md"
output: "output/fix-log.md"
---

# Task: Technical Fix Implementation

## Process

1. **Filter by the approved items** in `priority-matrix.md`. Do not implement anything beyond what
   the user approved at the Step 05 checkpoint.

2. **For each fix**, deliver it unambiguously:
   - **Where:** file + line, or the specific admin panel.
   - **What:** code/configuration **before → after**.
   - **How to verify:** a test URL in GSC, a schema validator, PageSpeed Insights, etc.

3. **Adapt per platform:**
   - **WordPress:** Yoast/RankMath (meta), `.htaccess` (redirects), `functions.php` (canonicals).
   - **Next.js:** `generateMetadata`/`next/head` (meta), `next.config.js` (redirects).
   - **Shopify:** `theme.liquid` (meta), URL redirects in the admin.
   - **Webflow:** per-page SEO settings, custom code in the head.
   - **Static HTML:** direct editing + server rules.

4. **Indexing changes at scale** (robots.txt, sitemaps, global canonical) → **present and
   wait for explicit approval** before applying.

5. **Always use direct redirects** — 301 from A→C, never a chain A→B→C.

6. **Rollback plan** documented for each significant change.

7. Mark each item as **Applied** (when the user granted access) or **Recommended**
   (an instruction for the user to apply).

## Output Format

```yaml
type: fix_log
fixes:
  - error: "[error fixed]"
    platform: "wordpress | nextjs | shopify | webflow | html"
    location: "[file/line or panel]"
    before: "[current code/config]"
    after: "[new code/config]"
    verify: "[how to validate]"
    rollback: "[how to revert]"
    status: "applied | recommended"
    mass_index_change: false
```

## Output Example

```markdown
## Fix 1 — Remove accidental noindex (P1)
**Platform:** WordPress (Yoast) · **Status:** Recommended (requires access)
**Where:** Yoast → Search Appearance → Taxonomies → Categories
**Before:** `Show Categories in search results? = No` (generates `noindex`)
**After:** `= Yes`
**Verify:** URL Inspection in GSC on the 12 categories → "Indexing allowed? Yes"
**Rollback:** revert the toggle.
**Indexing at scale:** yes → confirmed with the user before applying.

## Fix 2 — Flatten redirects to direct (P2)
**Platform:** Next.js · **Where:** next.config.js → redirects()
**Before:** /a→/b, /b→/c, /c→/d (chain) **After:** /a→/d, /b→/d, /c→/d (direct, 301)
**Verify:** `curl -I` returns a direct 301 to /d.
**Rollback:** restore the old rules (in a comment in the PR).
```

## Quality Criteria

- [ ] Only items approved in the matrix were implemented
- [ ] Each fix has where + before/after + how to verify + rollback
- [ ] Indexing changes at scale had explicit approval
- [ ] Direct redirects, no chains
- [ ] Status (applied/recommended) clear per item

## Veto Conditions

- Implementing an item not approved in the matrix → remove
- A global robots/canonical change without explicit approval → stop and ask
- A redirect chain → redo it as direct
