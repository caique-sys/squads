---
step: "05"
name: "Error Prioritization"
type: checkpoint
outputFile: squads/technical-seo/output/priority-matrix.md
---

# 🛑 Checkpoint: Error Prioritization

## For the Pipeline Runner

Consolidate the findings from Step 03 (`crawl-issues.md`) and Step 04 (`gsc-analysis.md`) into a
**prioritization matrix** and get the user's decision on what to fix first. Felipe
Fix (Step 06) only acts on what is approved here.

## Inputs

- `output/crawl-issues.md`
- `output/gsc-analysis.md`

## Pipeline Runner Action

1. Cross-reference the errors from both sources, removing duplicates (e.g., noindex pages that
   also show up as a click drop in GSC).
2. Build the **Impact × Effort** matrix, classifying each error:
   - **P1** high impact / any effort → fix now
   - **P2** high impact / low-to-medium effort
   - **P3** medium impact
   - **P4** low impact → backlog
3. Present the matrix to the user and ask:

> Which blocks do you approve for fixing now? (e.g., "P1 and P2", or specific items)
> Does any change affecting indexing at scale (robots.txt, global canonical) need extra
> review before I implement it?

4. Save the decision to `output/priority-matrix.md`.

## Save Format

```markdown
# Prioritization Matrix — [Domain] — [Date]

| Error | Source | Pages | Impact | Effort | Priority | Approved for fixing |
|---|---|---|---|---|---|---|

**Approved by the user:** [blocks/items]
**Requires extra review (indexing at scale):** [items]
```

After approval, proceed to Step 06 (Fix Implementation).
