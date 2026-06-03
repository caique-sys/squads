---
task: "generate-technical-report"
order: 1
agent: reporter
input: "crawl-issues.md + gsc-analysis.md + priority-matrix.md + fix-log.md + crawl-summary.md"
output: "output/technical-report.md"
---

# Task: Geração do Relatório Técnico SEO

## Process

1. **Montar o relatório** na estrutura padrão (do `reporter.custom.md`):
   Resumo Executivo → Erros Críticos (P1) → Erros Altos (P2) → Performance (CWV) →
   Indexação → Correções Implementadas → Roadmap Técnico (30/60/90).

2. **Score de saúde técnica** no topo: **Crítica / Precisa de Atenção / Boa / Excelente**,
   com justificativa de uma linha — o cliente precisa de um termômetro rápido.

3. **Re-auditoria:** se houver `output/` de auditoria anterior, comparar — erros resolvidos,
   novos erros, tendência geral.

4. **Roadmap acionável:** terminar sempre com as **próximas 3 ações concretas** (para o cliente
   ou para o próprio squad executar).

5. Puxar números reais do `crawl-summary.md` e o que foi de fato corrigido do `fix-log.md`.

## Output Format

```yaml
type: technical_report
domain: "https://dominio.com"
date: "YYYY-MM-DD"
health_score: "Crítica | Precisa de Atenção | Boa | Excelente"
top_issues: ["[3]"]
fixes_applied: ["[3]"]
roadmap:
  d30: ["[ação]"]
  d60: ["[ação]"]
  d90: ["[ação]"]
next_3_actions: ["[ação]"]
```

## Output Example

```markdown
# Auditoria Técnica SEO — cliente.com — 2026-06-03

## Resumo Executivo
**Saúde técnica: Precisa de Atenção.** 12 categorias comerciais estavam fora do índice
(noindex acidental) e 47 cadeias de redirect diluíam equity. Crawl de 2.126 URLs.

**Top 3 problemas:** noindex em categorias · 4xx com backlinks · LCP mobile ruim.
**Top 3 correções:** noindex removido · redirects diretos · alt text nas 47 páginas comerciais.

## Erros Críticos (P1)
| Erro | Páginas | Impacto | Status |
|---|---|---|---|
| Noindex em categorias | 12 | Perda direta de tráfego | Corrigido |

## Performance (Core Web Vitals)
LCP mobile "Ruim" em 12 páginas → recomendação de otimização de imagens (P2).

## Indexação
Válidas 1.640 · Excluídas 980 (410 por canônico — em correção).

## Correções Implementadas
Ver fix-log: 2 aplicadas, 4 recomendadas ao time de dev do cliente.

## Roadmap Técnico
- **30d:** corrigir canônicos duplicados, otimizar LCP mobile.
- **60d:** revisar crawl budget (parâmetro ?sort=).
- **90d:** re-auditoria comparativa.

## Próximas 3 Ações
1. Aplicar as 4 correções recomendadas. 2. Submeter sitemap atualizado no GSC.
3. Agendar re-auditoria em 90 dias.
```

## Quality Criteria

- [ ] Score de saúde técnica com justificativa no topo
- [ ] Erros por prioridade com coluna de status
- [ ] Seção de correções reflete o fix-log real
- [ ] Roadmap 30/60/90 + próximas 3 ações concretas
- [ ] Comparação com auditoria anterior (se re-auditoria)

## Veto Conditions

- Relatório sem score de saúde → adicionar
- Relatório sem próximas 3 ações acionáveis → adicionar
