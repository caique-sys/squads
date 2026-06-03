---
task: "Find and Rank Insights"
order: 1
input:
  - research_focus: Tema e período de pesquisa do usuário (lido de output/research-focus.md)
  - company_context: Perfil da empresa em _opensquad/_memory/company.md
output:
  - ranked_insights: Lista de 5-7 insights ranqueados por potencial visual/viral, salva em output/ranked-insights.yaml
---

# Find and Rank Insights

Recebe o tema e período e encontra os insights mais interessantes com potencial de virar uma arte educativa de imagem única para o Instagram. Prioriza dados numéricos, estatísticas e fatos concretos que funcionam como âncora visual.

## Process

1. **Ler o research-focus.md.** Identificar o tema exato e o período. Esta é a âncora de toda a busca.

2. **Fazer pelo menos 3 buscas com ângulos diferentes:**
   - Dados e estatísticas: "[tema] dados estatísticas pesquisa [período]"
   - Tendências e novidades: "[tema] tendência novidade [período]"
   - Insights práticos: "[tema] dica estratégia resultado [período]"
   - Adaptar conforme o tema específico.

3. **Coletar 10-15 candidatos.** Para cada resultado relevante, registrar: título/claim, fonte, URL, data, e resumo de 1-2 linhas.

4. **Avaliar cada candidato pelo potencial visual.** Atribuir um `visual_potential_score` de 1-10 baseado em:
   - **Dado numérico** (0-3 pts): tem percentual, número ou ranking claro?
   - **Relevância para o público** (0-3 pts): empreendedores e profissionais de marketing vão se importar?
   - **Surpresa/contraintuitivo** (0-2 pts): vai parar o scroll?
   - **Acionabilidade** (0-2 pts): dá para transformar em dica prática ou insight acionável?

5. **Selecionar os 5-7 melhores.** Ordenar por `visual_potential_score` decrescente. Em empate, preferir o que tem dado numérico e é mais recente.

6. **Salvar o resultado** em `output/ranked-insights.yaml`.

## Output Format

```yaml
research_topic: "Tema pesquisado"
time_range: "Período pesquisado"
search_date: "YYYY-MM-DD"
total_found: 12

insights:
  - rank: 1
    title: "Título ou claim principal do insight"
    source: "Nome do veículo ou pesquisa"
    url: "https://url-verificada.com"
    date: "YYYY-MM-DD"
    summary: "Resumo em 2-3 linhas explicando o insight e por que importa"
    visual_potential_score: 9
    visual_anchor: "O dado, número ou frase central que vai para a imagem"
    stat_type: "percentual | valor | ranking | tempo | quantidade | afirmação"
    why_shareable: "Por que alguém enviaria essa arte para outra pessoa"

  - rank: 2
    title: "..."
```

## Output Example

```yaml
research_topic: "SEO para pequenas empresas"
time_range: "Última semana"
search_date: "2026-03-14"
total_found: 11

insights:
  - rank: 1
    title: "68% dos cliques no Google vão para os 3 primeiros resultados orgânicos"
    source: "Backlinko, Estudo de CTR 2025"
    url: "https://backlinko.com/google-ctr-stats"
    date: "2026-03-10"
    summary: "Análise de 4 milhões de resultados mostra que a posição 1 captura 27,6% dos cliques, e os 3 primeiros juntos recebem 68% de todo o tráfego."
    visual_potential_score: 9
    visual_anchor: "68% dos cliques"
    stat_type: "percentual"
    why_shareable: "Dado que justifica investir em SEO — qualquer empresário vai querer mostrar para o sócio"

  - rank: 2
    title: "Sites que publicam 16+ posts/mês geram 3.5x mais tráfego"
    source: "HubSpot Research 2025"
    url: "https://hubspot.com/marketing-statistics"
    date: "2026-03-08"
    summary: "Empresas com blogs ativos publicando 16 ou mais posts por mês geram em média 3,5 vezes mais tráfego que aquelas que publicam 4 posts ou menos."
    visual_potential_score: 8
    visual_anchor: "3,5x mais tráfego"
    stat_type: "multiplicador"
    why_shareable: "Dado prático com número claro — fácil de salvar e usar para argumentar estratégia de conteúdo"
```

## Quality Criteria

- [ ] Pelo menos 3 buscas realizadas com termos diferentes
- [ ] Todas as URLs foram verificadas (acessíveis e com data dentro do período)
- [ ] Cada insight tem visual_potential_score com justificativa coerente
- [ ] Pelo menos 4 dos 5-7 insights têm dado numérico em visual_anchor
- [ ] Os insights selecionados são claramente distintos entre si
- [ ] Insights estão ordenados por visual_potential_score decrescente

## Veto Conditions

Rejeitar e refazer se:
1. Menos de 5 insights encontrados — refazer com termos mais amplos
2. Todos os insights são do mesmo veículo — diversificar fontes
3. Alguma URL não está acessível — substituir por insight verificado
4. Nenhum insight tem dado numérico verificável — refazer priorizando pesquisas com dados
