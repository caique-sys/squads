---
step: "06"
name: "Fix Implementation"
type: agent
agent: fixer
outputFile: squads/technical-seo/output/fix-log.md
---

# Step 06: Fix Implementation

## For the Pipeline Runner

Activate **Felipe Fix** (🔧) to implement the fixes **approved** in the Step 05 matrix,
producing precise code/configuration/instructions per platform, always with prior approval
for changes in production.

Run the task: `agents/fixer/tasks/implement-fixes.md`.

## Inputs

- `output/priority-matrix.md` — only the items approved by the user.
- `output/crawl-issues.md` and `output/gsc-analysis.md` — technical context for each error.

## Procedure (summary — details in the task)

1. For each approved fix, deliver: **where** (file/line/panel), **what** to change
   (before → after), and **how to verify** that it worked.
2. Adapt per platform (WordPress/Yoast, Next.js generateMetadata, Shopify theme.liquid,
   Webflow, static HTML).
3. For changes that affect indexing at scale, **present and wait for explicit approval**.
4. Always use **direct** redirects (301 A→C, never a chain A→B→C).
5. Document a **rollback** for each significant change.

## Expected Output

`output/fix-log.md` — a log of each fix: error, action, code/config, validation method, and
rollback plan. Mark what was applied vs. what is a recommendation for the user to apply.

Proceed to Step 07 (Technical Report).
