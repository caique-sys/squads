---
step: "02"
name: "Pesquisa de Insights"
type: agent
agent: researcher
model_tier: powerful
tasks:
  - find-and-rank-insights
depends_on: step-01
---

# Step 02: Ângela Ângulo — Pesquisa e Ranqueamento de Insights

## Para o Pipeline Runner

Executar a task da Ângela Ângulo como subagent. Ela vai pesquisar insights, dados e estatísticas relevantes ao tema fornecido no research-focus.md e entregar um ranking com os melhores candidatos para virar arte.

## Inputs para este Step

- `output/research-focus.md` → tema e período de pesquisa do usuário

## Expected Outputs

- `output/ranked-insights.yaml` → lista de 5-7 insights ranqueados por visual_potential_score

## Execution Mode

- **Modo:** Subagent
- **Skills permitidas:** web_search, web_fetch

## Quality Gate

Antes de avançar para o Step 03, verificar:
- [ ] ranked-insights.yaml existe e tem entre 5 e 7 insights
- [ ] Pelo menos 4 insights têm dado numérico em visual_anchor
- [ ] Todos os insights têm visual_potential_score com justificativa
- [ ] Insights estão ordenados por visual_potential_score decrescente

Se qualquer verificação falhar, solicitar que Ângela Ângulo revise antes de prosseguir.
