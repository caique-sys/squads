---
task: "build-strategy"
order: 1
agent: strategist
input: "analysis-report.md (insights do Murilo) + analysis-focus.md (objetivo de negócio)"
output: "Seção de Recomendações Estratégicas em analysis-report.md"
---

# Task: Construir Estratégia Baseada em Dados

## Process

1. **Listar todos os insights** identificados pelo Murilo Métricas no `analysis-report.md`.
   Para cada insight, identificar 1-2 ações que ele viabiliza.

2. **Pontuar cada ação candidata**:
   - Impacto (1-5): quanto move os KPIs críticos?
   - Confiança (1-5): baseado no nível de confiança do insight de origem?
   - Esforço (5-1 invertido): 5=baixo esforço, 1=alto esforço
   - Score final = Impacto × Confiança / (6 - Esforço)

3. **Selecionar top 3-5** por score. Em empate: preferir menor esforço.

4. **Para cada recomendação, escrever no formato obrigatório**:
   ```
   **[N]. [Ação em verbo imperativo]**
   Prioridade: P[N] | Confiança: [Alta/Média/Baixa] | Esforço: [Baixo/Médio/Alto] (~Xh)
   Origem: [Insight N — dado específico que gerou essa recomendação]
   [Descrição do que fazer + justificativa baseada nos dados]
   Impacto esperado: [resultado quantificado ou estimativa com base]
   Próximo passo: [ação específica iniciável em 48h]
   ```

5. **Verificar diferenciação competitiva**: para recomendações que respondem a dados de competidores,
   reformular como exploração de gap, não imitação.

6. **Adicionar seção de Metodologia** ao final do relatório documentando período, fontes, modelos de atribuição, e limitações.

## Output Format

```yaml
type: strategy_recommendations
total_count: 4
recommendations:
  - id: 1
    title: "Ação clara em verbo imperativo"
    priority: "P1"
    confidence: "Alta"
    confidence_reason: "3 semanas de padrão consistente + benchmark corrobora"
    effort: "Médio"
    effort_hours: "4-6h"
    origin_insight: 2
    origin_data: "CTR caiu 14,2% com impressões estáveis — problema de copy, não ranking"
    description: "Descrição completa da ação"
    expected_impact: "+400-600 cliques/mês estimados"
    next_step: "Ação específica em 48h"
  - id: 2
    ...
```

## Output Example

```markdown
## Recomendações Estratégicas

**1. Otimizar titles e meta descriptions das 5 queries com >2K impressões e CTR <2,5%**
Prioridade: P1 | Confiança: Alta | Esforço: Baixo (~3h)
Origem: Insight 2 — impressões GSC estáveis (+0,5%) com cliques caindo 14,2%.
Ranking não mudou (posição média estável em 8,4). O problema é o copy nos SERPs.
Impacto esperado: recuperação de 400-600 cliques/mês se CTR médio subir de 2,7% para 3,2%.
Próximo passo: Exportar as 5 queries do GSC hoje. Comparar nossos titles com os dos
concorrentes nas mesmas SERPs. Escrever versões novas até quinta-feira.

**2. Renovar criativos Meta Ads — 4 novos criativos em 7 dias**
Prioridade: P1 | Confiança: Alta | Esforço: Médio (~6h de produção)
Origem: Insight 3 — Frequency 4,2 + CTR -25% + CPA cruzando threshold (R$46,50 vs. meta R$42).
Tríade de fadiga criativa. Continuar sem renovar criativo acelerará a queda de ROAS.
Impacto esperado: CPA retornando a R$35-38 em 2 semanas; ROAS Meta voltando a >3x.
Próximo passo: Pausar hoje os 2 criativos com Frequency >4,5.
Briefar 4 novos criativos baseados nos top posts de Instagram (carrosséis IA adaptados para ad).
```

## Quality Criteria

- [ ] 3-5 recomendações no total
- [ ] Cada recomendação inclui todos os 6 campos obrigatórios (ação, prioridade, confiança, esforço, origem, próximo passo)
- [ ] Impacto esperado quantificado em pelo menos 3 recomendações
- [ ] Toda recomendação rastreada a um insight específico
- [ ] Nenhuma recomendação propõe imitação de concorrente

## Veto Conditions

- Mais de 5 recomendações → filtrar e manter apenas as top 5 por score
- Recomendação sem rastreamento a insight → identificar o dado que a fundamenta ou remover
