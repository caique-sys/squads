---
step: "07"
name: "Final Approval"
type: checkpoint
---

# 🛑 Checkpoint: Final Approval

## For the Pipeline Runner

Display the final report to the user for approval before completing the pipeline.

---

## For the User

✅ **The Data Intelligence Hub has completed the analysis.**

**Renata Revisão approved the report** with a quality score above 80%.

The final report is in `output/analysis-report.md`. Please review and confirm:

1. **Does the report answer your original business question?**
2. **Are the recommendations aligned with your reality (resources, priorities, timing)?**
3. **Is there any important data or context that should be added or corrected?**

Reply:
- **"Approved"** — the report is ready to use
- **"Adjust: [describe what to change]"** — indicate exactly what needs to be adjusted

---

## Pipeline Runner Action

If approved:
1. Save the final version in `output/final-report.md` (a copy of `analysis-report.md`)
2. Update `_memory/memories.md` with learnings from this analysis:
   - Which data sources were available
   - The main patterns identified
   - Which recommendations were prioritized and why
3. Inform the user that the report is complete

If an adjustment is needed:
1. Implement the requested adjustments
2. Return to Step 06 for a final quality review
