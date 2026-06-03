---
step: "01"
name: "Defining the Analysis Focus"
type: checkpoint
outputFile: squads/data-analyst/output/analysis-focus.md
---

# 🛑 Checkpoint: Defining the Analysis Focus

## For the Pipeline Runner

This checkpoint gathers the information needed before starting the analysis.
Cláudia Coleta (Step 02) and Murilo Métricas (Step 04) depend on these answers.

---

## Squad Context

**Data Intelligence Hub** is the digital marketing data analysis specialist for **{company_name}**.
It analyzes social media, website performance (GA4/GSC), paid traffic, and competitors to generate accurate strategies.

---

## Questions for the User

**1. What data do you have available for this analysis?**
Select all that apply (reply with the numbers separated by spaces):
1. Social media (Instagram, LinkedIn, etc.) — post data, reach, engagement
2. Google Analytics 4 (GA4) — sessions, conversions, on-site behavior
3. Google Search Console (GSC) — queries, impressions, organic CTR
4. Paid Traffic (Google Ads and/or Meta Ads) — campaigns, ROAS, CPA, creatives
5. Competitor analysis — competitor URLs for comparison

**2. What is the analysis time period?**
Examples: "February 2026", "the last 30 days", "Q1 2026 vs. Q1 2025"

**3. What is the main business question you want to answer?**
Examples:
- "Why did organic traffic drop this month?"
- "Which channels are bringing in the best leads?"
- "Are we losing ground to competitors on Instagram?"
- "Are the paid campaigns running above their ROAS target?"

**4. Do you have data to paste directly here?** (optional)
Paste any data export you have here — a GA4 table, a Meta Ads CSV,
an Instagram Insights screenshot, etc. If you don't, that's fine — Cláudia Coleta will look up
public benchmarks and I'll analyze based on what you describe.

**5. Does this analysis have a ClickUp task?** (optional)
If so, provide the ID so the pipeline closes it automatically upon completion.
Examples: `86ag7kzcf` — found in the URL `app.clickup.com/t/[ID]`
If there is no task, leave it blank or reply `skip`.

---

## Pipeline Runner Action

1. Record the user's answers
2. Identify which data sources are available (from answer 1)
3. Save to `output/intake-brief.md` in the format below
4. Advance to Step 02 (Cláudia Coleta — Public Data Collection)

## Save Format

```markdown
# Intake Brief

**Period:** [period provided]
**Main Question:** [business question]
**Data Sources Available:** [list of selected sources]
**Data Provided:** [data pasted by the user, if any — or "none"]
**ClickUp Task ID:** [task_id or "skip"]
**Company:** [company name from company.md]
**Date:** YYYY-MM-DD
```
