---
step: "05"
name: "Strategy Generation"
type: agent
agent: strategist
inputFile: squads/data-analyst/output/analysis-report.md
---

# Strategy Generation — Beatriz Bússola

## Context

Read:
1. `output/analysis-report.md` — the complete analysis from Murilo Métricas
2. `output/analysis-focus.md` — the original business question and objective
3. `pipeline/data/domain-framework.md` — recommendations framework (Phase 6 section)
4. `_opensquad/_memory/company.md` — company context

---

## Execution Instructions

### Task: build-strategy

Based on Murilo's insights, generate the strategic recommendations following these criteria:

**1. Derive recommendations from insights — NEVER assumptions**
Each recommendation must cite the specific insight (with its data point) that gave rise to it.
Never include a recommendation that cannot be traced back to analyzed data.

**2. Use the Prioritization Matrix**

For each recommendation, assess:
- **Expected Impact** (quantified when possible)
- **Confidence Level** (High/Medium/Low with rationale)
- **Implementation Effort** (Low <2h / Medium 2-8h / High >8h)
- **Final Priority** (P1/P2/P3/P4 following the matrix in domain-framework.md)

**3. Limit: 3-5 recommendations**
Quality over quantity. If there are more than 5 candidates, eliminate the ones with the lowest impact×confidence/effort.

**4. Order by priority (P1 first)**

**5. Include an "Immediate Next Step" for each recommendation**
The next step must be a specific action that can be started within 48 hours.

**6. Consider the competitive context**
If a competitive analysis was performed, ensure the recommendations articulate differentiation,
not imitation of competitors.

---

## Output

Add a "Strategic Recommendations" section to `output/analysis-report.md`.
Each recommendation follows this format:

```
**[N]. [Clear action in the imperative]**
Priority: P[N] | Confidence: [High/Medium/Low] | Effort: [Low/Medium/High]
[Source: Insight X — specific data point]
[Description of what to do + quantified expected impact]
Next step: [specific action within 48h]
```
