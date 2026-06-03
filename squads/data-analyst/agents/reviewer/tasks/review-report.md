---
task: "review-report"
order: 1
agent: reviewer
input: "analysis-report.md (completo com análise + recomendações)"
output: "review-feedback.md com resultado, score, e feedback"
---

# Task: Revisão de Qualidade do Relatório

## Process

1. **Verificar as 6 Veto Conditions** (de `pipeline/data/quality-criteria.md`):
   - [ ] Tabela sem coluna comparativa (período anterior ou benchmark)?
   - [ ] Recomendação sem dado de suporte?
   - [ ] Correlação apresentada como causalidade ("causou", "resultou em", "levou a")?
   - [ ] Qualificadores vagos ("significativo", "bom", "razoável", "bastante")?
   - [ ] Sugestão de imitar concorrente sem diferenciação?
   - [ ] ROAS de tráfego pago sem cruzamento com GA4?

   Se qualquer veto for encontrado → rejeitar imediatamente, listar vetos com localização.
   Não prosseguir para pontuação.

2. **Aplicar checklist de qualidade** (5 categorias) e pontuar cada categoria de 0-3:
   - 0 = ausente / erros críticos
   - 1 = parcial / imprecisões
   - 2 = presente / correto
   - 3 = excelente / rigoroso

3. **Calcular score ponderado**:
   - Estrutura e completude: score × 1 = max 3
   - Precisão métrica: score × 1.5 = max 4.5
   - Qualidade dos insights: score × 1.5 = max 4.5
   - Qualidade das recomendações: score × 2 = max 6
   - Integridade analítica: score × 1 = max 3
   Total: max 21 pontos × pesos = max 30

4. **Determinar resultado**:
   - Score ≥ 24/30 (≥80%): APROVADO
   - Score < 24/30 (<80%): REJEITADO

5. **Se rejeitado**: escrever feedback específico com localização para cada falha.
6. **Se aprovado**: registrar pontos fortes e quaisquer sugestões não-bloqueantes.

## Output Format

```yaml
type: quality_review
result: "APROVADO / REJEITADO"
score: 27
score_max: 30
score_pct: "90%"
veto_conditions_found: []
category_scores:
  structure: {raw: 3, weight: 1, weighted: 3}
  metric_precision: {raw: 3, weight: 1.5, weighted: 4.5}
  insight_quality: {raw: 3, weight: 1.5, weighted: 4.5}
  recommendation_quality: {raw: 3, weight: 2, weighted: 6}
  analytical_integrity: {raw: 3, weight: 1, weighted: 3}
feedback:
  critical: []
  improvements: []
  strengths: []
```

## Output Example

```markdown
# Revisão de Qualidade — 2026-03-01

## Resultado: APROVADO ✅

## Score: 26/30 (87%)

## Veto Conditions: Nenhuma

## Checklist

### Estrutura e Completude — 3/3
- ✅ Sumário executivo com 3 bullets independentes
- ✅ Todas as seções do padrão presentes
- ✅ Recomendações ordenadas por prioridade (P1 primeiro)

### Precisão Métrica — 4/4,5
- ✅ Todas as variações com uma casa decimal
- ✅ Anomalias marcadas com status (🔴/⚠️/✅)
- ⚠️ Janela de lookback de atribuição GA4 mencionada mas não especificada (sugestão: adicionar "30 dias")

### Qualidade dos Insights — 4/4,5
- ✅ Todos os 5 insights com dado + implicação + sugere
- ✅ Níveis de confiança atribuídos com justificativa
- ⚠️ Insight 4 tem confiança "Alta" mas baseado em 2 períodos — "Média" seria mais preciso

### Qualidade das Recomendações — 6/6
- ✅ 4 recomendações dentro do limite
- ✅ Todas com 6 campos obrigatórios preenchidos
- ✅ Impacto quantificado em 4 de 4
- ✅ Próximos passos específicos e acionáveis

### Integridade Analítica — 3/3
- ✅ Metodologia completa com período, fontes, modelos de atribuição, limitações
- ✅ ROAS cruzado com GA4 e gap documentado
- ✅ Sem correlação como causalidade

## Sugestões (não bloquearam aprovação)

1. Insight 4: mudar confiança de "Alta" para "Média" (2 períodos, não 3+)
2. Metodologia: especificar janela de lookback GA4 (ex: "30-day click, 1-day view")
```

## Quality Criteria

- [ ] Veto conditions verificadas antes de qualquer pontuação
- [ ] Score calculado com pesos corretos
- [ ] Feedback de rejeição inclui localização exata e instrução de correção para cada falha
- [ ] Resultado expresso inequivocamente (APROVADO ou REJEITADO)

## Veto Conditions

- Aprovar um relatório com qualquer veto condition presente → rejeitar e relançar revisão
- Calcular score sem aplicar pesos → refazer com pesos corretos
