---
step: "03"
name: "Análise de Crawl"
type: agent
agent: crawler
outputFile: squads/technical-seo/output/crawl-issues.md
---

# Step 03: Análise de Crawl

## Para o Pipeline Runner

Ativar o **Carlos Crawler** (🕷️) para analisar os dados exportados no Step 02 (ou um CSV
de Screaming Frog fornecido pelo usuário como fallback), classificando todos os erros
técnicos por severidade (P1–P4) e impacto de negócio.

Executar a task: `agents/crawler/tasks/analyze-crawl.md`.

## Inputs

- `output/crawl-export/` — relatórios e exports do Step 02.
- `output/crawl-export/crawl-summary.md` — números do crawl.
- (fallback) export CSV do Screaming Frog colado pelo usuário.

## Procedimento (resumo — detalhe na task)

1. Percorrer o **Checklist de Erros Técnicos** do agente (P1 críticos → P4 backlog).
2. Para cada erro encontrado: contar páginas afetadas e **contextualizar com valor de negócio**
   (ex.: "47 das 342 imagens sem alt estão em páginas de produto que ranqueiam para keywords
   comerciais — priorizar essas 47").
3. Identificar problemas de **crawl budget** em sites grandes (parâmetros, faceted nav, duplicação).
4. Consolidar em `output/crawl-issues.md` com erros agrupados por prioridade.

## Output esperado

`output/crawl-issues.md` — tabela de erros por prioridade (P1–P4), cada um com páginas
afetadas, impacto e exemplos. Sem despejar tudo numa tabela única sem priorização.

Avançar para o Step 04 (Análise GSC) — que pode rodar em paralelo, pois depende apenas do Step 01.
