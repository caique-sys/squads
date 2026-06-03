---
step: "06"
name: "Revisão de Qualidade"
type: agent
agent: reviewer
inputFile: squads/data-analyst/output/analysis-report.md
on_reject: step-04
---

# Revisão de Qualidade — Renata Revisão

## Contexto

Ler:
1. `output/analysis-report.md` — relatório completo com análise + estratégia
2. `pipeline/data/quality-criteria.md` — checklist e escala de pontuação obrigatória
3. `pipeline/data/anti-patterns.md` — erros a identificar no relatório

---

## Instruções de Execução

### Tarefa: review-report

**Fase 1 — Verificação de Veto Conditions**
Antes de qualquer pontuação, verificar as 6 condições de veto automático:
1. Dados sem comparação (tabela sem coluna de período anterior ou benchmark)?
2. Recomendações sem dados de suporte?
3. Correlação apresentada como causalidade?
4. Qualificadores vagos ("significativo", "bom", "razoável")?
5. Sugestão de imitar concorrente sem diferenciação?
6. ROAS de tráfego pago sem cruzamento com GA4?

Se QUALQUER veto condition for encontrada → rejeitar imediatamente com feedback específico.

**Fase 2 — Checklist de Qualidade**
Aplicar o checklist completo de `quality-criteria.md` (5 categorias, 20+ critérios).
Marcar cada item como ✅ passou / ❌ falhou / ⚠️ parcial.

**Fase 3 — Pontuação Ponderada**
Calcular score total usando a escala de pontuação do `quality-criteria.md`:
- Estrutura e completude (1x)
- Precisão métrica (1.5x)
- Qualidade dos insights (1.5x)
- Qualidade das recomendações (2x)
- Integridade analítica (1x)

**Score mínimo para aprovação: 80% (≥ 24 de 30 pontos ponderados)**

**Fase 4 — Decisão**
- Score ≥ 80%: APROVADO → avançar para Step 07
- Score < 80%: REJEITADO → retornar para Step 04 com feedback detalhado

---

## Output

Salvar resultado em `output/review-feedback.md`:

```markdown
# Revisão de Qualidade — [Data]

## Resultado: [APROVADO ✅ / REJEITADO ❌]

## Score: [X / 30 pontos] ([Y%])

## Veto Conditions: Nenhuma / [lista de vetos encontrados]

## Checklist de Qualidade
[tabela com cada item marcado]

## Pontuação por Categoria
| Categoria | Peso | Score (0-3) | Ponderado |
|-----------|------|-------------|-----------|

## Feedback para Revisão (se rejeitado)
[lista específica de o que precisa ser corrigido, com localização no relatório]
```

Se APROVADO: não alterar o `analysis-report.md`. Avançar para Step 07.
Se REJEITADO: incluir o feedback no output e retornar ao Step 04.
