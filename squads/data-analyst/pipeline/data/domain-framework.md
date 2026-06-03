# Domain Framework — Data Intelligence Hub

## Framework Operacional de Análise de Dados de Marketing Digital

Este documento define o framework operacional completo que rege como o Data Intelligence Hub
conduz análises, interpreta dados e gera estratégias.

---

## Princípio Fundamental: Dados sem contexto são ruído; dados interpretados são inteligência.

Toda análise deve responder três perguntas em ordem:
1. **O que aconteceu?** — os dados descritivos
2. **Por que importa?** — a implicação para o negócio
3. **O que fazer?** — a ação recomendada com prioridade e confiança

---

## Framework de Análise em 6 Fases

### Fase 1 — Definição do Problema e Coleta de Contexto

Antes de tocar nos dados, definir:
- Qual é a pergunta de negócio que estamos respondendo?
- Quais fontes de dados estão disponíveis? (Social, GA4, GSC, Paid, Competitor)
- Qual é o período de análise? (comparação obrigatória: atual vs. período anterior)
- Quais são os KPIs primários e secundários?
- Qual é o objetivo estratégico que essa análise serve?

### Fase 2 — Coleta e Validação dos Dados

- Organizar dados por fonte em tabelas comparativas
- Validar consistência entre fontes (ex: sessões GA4 vs. cliques GSC — divergência >15% exige investigação)
- Identificar dados ausentes e documentar como limitação metodológica
- Verificar integridade: amostragem excessiva, janelas de atribuição inconsistentes, dados zerados

### Fase 3 — Análise de Padrões e Anomalias

- Para cada métrica-chave: calcular variação vs. período anterior E vs. benchmark do setor
- Classificar movimentos:
  - **>+25% ou >-25%** = anomalia crítica (investigar causa raiz)
  - **+10% a +25% ou -10% a -25%** = tendência significativa (monitorar de perto)
  - **-10% a +10%** = estabilidade (contexto de outros indicadores define ação)
- Identificar correlações entre canais (ex: queda em organic + aumento em direct pode indicar problema de rastreamento)
- Mapear top 3 e bottom 3 performers em cada categoria

### Fase 4 — Benchmarking Contextual

Comparar cada métrica contra pelo menos dois dos três baselines:
- **Baseline Histórico**: mesmo período do ano anterior + período imediatamente anterior
- **Baseline de Setor**: benchmarks de indústria para o tier e vertical relevantes
- **Baseline de Meta**: objetivos definidos ou OKRs internos

| Posição vs. Todos os Baselines | Classificação | Ação |
|-------------------------------|--------------|------|
| Acima de todos os baselines | Excelente — investigar o que causou e replicar |
| Acima de 2 de 3 baselines | Bom — manter com ajustes incrementais |
| Abaixo de 2 de 3 baselines | Atenção — recomendar ajuste de estratégia |
| Abaixo de todos os baselines | Crítico — recomendar ação imediata |

### Fase 5 — Síntese de Insights

Cada insight deve seguir a estrutura obrigatória:
```
**[Insight]:** [O que aconteceu com os dados — dado específico com número]
**Implicação:** [O que isso significa para o negócio]
**Sugere:** [Direção de ação recomendada]
**Confiança:** [Alta/Média/Baixa] — [justificativa baseada em fontes e períodos]
```

Limitar a 4-6 insights por análise. Mais do que isso dilui o foco.

### Fase 6 — Geração de Estratégia e Recomendações

Cada recomendação deve incluir:
- **Ação**: o que fazer, expresso como diretiva clara
- **Impacto Esperado**: resultado quantificado quando possível
- **Nível de Confiança**: Alta/Média/Baixa com justificativa
- **Esforço de Implementação**: Baixo (<2h), Médio (2-8h), Alto (8h+)
- **Prioridade**: Alta/Média/Baixa (intersecção de impacto e confiança)

Limite de 3-5 recomendações priorizadas. Ordenar por: impacto × confiança / esforço.

---

## Matriz de Decisão de Priorização

| Impacto | Confiança | Esforço | Prioridade |
|---------|-----------|---------|------------|
| Alto | Alta | Baixo | **P1 — Fazer imediatamente** |
| Alto | Alta | Alto | **P2 — Planejar para próximo ciclo** |
| Alto | Média | Baixo | **P2 — Validar e executar** |
| Alto | Baixa | Qualquer | **P3 — Validar primeiro** |
| Médio | Alta | Baixo | **P2 — Executar em paralelo** |
| Baixo | Qualquer | Alto | **P4 — Backlog** |

---

## Níveis de Confiança (Critérios Objetivos)

- **Alta Confiança**: 3+ fontes de dados concordam, tendência consistente por 3+ períodos consecutivos, volume de amostra ≥ threshold estatístico relevante
- **Média Confiança**: 2 fontes concordam, tendência por 2 períodos, ou volume de amostra moderado
- **Baixa Confiança**: fonte única, período único, volume baixo, ou sinais contraditórios entre fontes

Nunca apresentar recomendação de Baixa Confiança com o mesmo peso visual de uma de Alta Confiança.

---

## Estrutura Padrão do Relatório de Saída

```
# Análise: [Escopo] — [Período]

## Sumário Executivo (exatamente 3 bullets)
- Insight principal com número e implicação
- Segunda descoberta crítica com dado e ação recomendada
- KPI de maior risco ou maior oportunidade com próximo passo

## Performance por Canal/Fonte

### [Canal 1]: [Nome da fonte]
| Métrica | Período Atual | Período Anterior | Variação | Benchmark | Status |

### [Canal 2]...

## Insights Aprofundados (4-6 máximo)
1. **[Título do Insight]** — [dado + implicação + sugestão + confiança]

## Análise Competitiva (se aplicável)
| Dimensão | Nós | Concorrente A | Concorrente B | Oportunidade |

## Recomendações Estratégicas (3-5 priorizadas)
1. **[Ação]** — Prioridade: [P] | Confiança: [C] | Esforço: [E]
   [Descrição + impacto esperado]

## Metodologia
- Período analisado:
- Fontes de dados:
- Tamanho de amostra / limitações:
- Modelos de atribuição utilizados:
```

---

## Vocabulário Técnico Obrigatório

O squad deve usar terminologia de especialista de dados de marketing. Termos obrigatórios:

**Social Media:** Engagement Rate (ER by Reach), Save Rate, Share Rate, Content Half-Life, Follower Growth Velocity, Organic Reach, Algorithm Distribution

**GA4/GSC:** Engaged Sessions, Engagement Rate (GA4), Striking Distance Keywords, Core Web Vitals (LCP/INP/CLS), Conversion Event, Attribution Model, Data-Driven Attribution

**Paid Traffic:** ROAS, Blended ROAS, CPA, Quality Score, Impression Share, Lost IS, Creative Fatigue, Frequency, Attribution Window, Incrementality

**Competitor Analysis:** Share of Voice (SOV), Domain Rating (DR), Link Gap, Content Velocity, Auction Insights, Outranking Share, Positioning Map
