---
step: "03"
name: "Reviewing the Collected Data"
type: checkpoint
---

# 🛑 Checkpoint: Reviewing the Collected Data

## For the Pipeline Runner

Show the user the result of Cláudia Coleta's collection and confirm whether there is
any additional data the user wants to include before continuing the analysis.

---

## For the User

✅ **Cláudia Coleta has finished researching benchmarks and competitive data.**

What was collected is in `output/collected-data.md`. Read the result and confirm:

1. **Do the collected benchmarks make sense for your context?**
   If any benchmark seems inappropriate for your industry or size, say so now.

2. **Do you want to include additional data before the analysis begins?**
   If you have GA4 exports, Meta Ads spreadsheets, or any data you want
   Murilo to analyze, paste it here now. Otherwise, continue.

3. **Are there specific competitors that were not included that you want to compare against?**

---

## Pipeline Runner Action

1. Display the contents of `output/collected-data.md` to the user
2. Receive any additional data provided by the user
3. Update `output/analysis-focus.md` with any additional data
4. Advance to Step 04 (Murilo Métricas — Analysis)
