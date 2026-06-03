---
step: "05"
name: "Geração de Estratégia"
type: agent
agent: strategist
inputFile: squads/data-analyst/output/analysis-report.md
---

# Geração de Estratégia — Beatriz Bússola

## Contexto

Ler:
1. `output/analysis-report.md` — análise completa do Murilo Métricas
2. `output/analysis-focus.md` — pergunta de negócio e objetivo original
3. `pipeline/data/domain-framework.md` — framework de recomendações (seção Fase 6)
4. `_opensquad/_memory/company.md` — contexto da empresa

---

## Instruções de Execução

### Tarefa: build-strategy

Com base nos insights do Murilo, gerar as recomendações estratégicas seguindo estes critérios:

**1. Derivar recomendações dos insights — NUNCA suposições**
Cada recomendação deve citar o insight específico (com o dado) que a originou.
Nunca incluir uma recomendação que não possa ser rastreada até um dado analisado.

**2. Usar a Matriz de Priorização**

Para cada recomendação, avaliar:
- **Impacto Esperado** (quantificado quando possível)
- **Nível de Confiança** (Alta/Média/Baixa com justificativa)
- **Esforço de Implementação** (Baixo <2h / Médio 2-8h / Alto >8h)
- **Prioridade Final** (P1/P2/P3/P4 seguindo a matriz do domain-framework.md)

**3. Limite: 3-5 recomendações**
Qualidade sobre quantidade. Se houver mais de 5 candidatas, eliminar as de menor impacto×confiança/esforço.

**4. Ordenar por prioridade (P1 primeiro)**

**5. Incluir "Próximo Passo Imediato" para cada recomendação**
O próximo passo deve ser uma ação específica que pode ser iniciada em 48 horas.

**6. Considerar contexto competitivo**
Se análise competitiva foi feita, garantir que recomendações articulam diferenciação,
não imitação dos concorrentes.

---

## Output

Adicionar seção "Recomendações Estratégicas" ao `output/analysis-report.md`.
Cada recomendação segue o formato:

```
**[N]. [Ação clara em verbo imperativo]**
Prioridade: P[N] | Confiança: [Alta/Média/Baixa] | Esforço: [Baixo/Médio/Alto]
[Origem: Insight X — dado específico]
[Descrição do que fazer + impacto esperado quantificado]
Próximo passo: [ação específica em 48h]
```
