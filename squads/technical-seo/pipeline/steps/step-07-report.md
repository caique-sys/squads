---
step: "07"
name: "Relatório Técnico SEO"
type: agent
agent: reporter
outputFile: squads/technical-seo/output/technical-report.md
---

# Step 07: Relatório Técnico SEO

## Para o Pipeline Runner

Ativar a **Tereza Técnica** (📄) para consolidar crawl, GSC e correções em um relatório
técnico claro, com score de saúde, erros priorizados e roadmap.

Executar a task: `agents/reporter/tasks/generate-technical-report.md`.

## Inputs

- `output/crawl-issues.md`
- `output/gsc-analysis.md`
- `output/priority-matrix.md`
- `output/fix-log.md`
- `output/crawl-export/crawl-summary.md` (números do crawl)

## Procedimento (resumo — detalhe na task)

1. Montar o relatório na estrutura padrão (Resumo Executivo → P1 → P2 → CWV → Indexação →
   Correções Implementadas → Roadmap 30/60/90).
2. Atribuir um **score de saúde técnica** (Crítica / Precisa de Atenção / Boa / Excelente)
   com justificativa.
3. Se for re-auditoria, **comparar com a anterior** (erros resolvidos, novos, tendência).
4. Terminar com as **próximas 3 ações concretas**.

## Output esperado

`output/technical-report.md` — relatório executável pelo cliente, com termômetro rápido e
roadmap acionável.

Avançar para o Step 08 (Fechar Task no ClickUp).
