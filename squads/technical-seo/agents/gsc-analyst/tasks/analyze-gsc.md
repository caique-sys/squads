---
task: "analyze-gsc"
order: 1
agent: gsc-analyst
input: "Exportações CSV do GSC (Performance, Cobertura, Melhorias, Core Web Vitals)"
output: "output/gsc-analysis.md"
---

# Task: Análise do Google Search Console

## Process

1. **Cobertura de Indexação.** Páginas válidas vs. excluídas vs. com erro. Sinalizar padrões
   de exclusão não intencional. "Descoberto — aguardando indexação" em massa → crawl budget
   ou qualidade. "Duplicada sem canonical selecionado pelo usuário" → problema de canônico.

2. **Performance (Cliques, Impressões, CTR, Posição).**
   - Queries com **>500 impressões e CTR <3%** → oportunidade de título/meta description.
   - Queries em **posição 8–15** → oportunidade de push para top 5 com melhoria de conteúdo.
   - Quedas súbitas de cliques em páginas específicas → algoritmo ou canibalização.

3. **Core Web Vitals.** Páginas "Ruim" em LCP/INP/CLS → escalar para o Felipe Fix com urgência.
   Identificar se é mobile-específico ou também desktop.

4. **Correlação obrigatória:**
   - Queda de cliques + **alta** de impressões = problema de **CTR** (títulos).
   - Queda de cliques + **queda** de impressões = problema de **ranking** (conteúdo/link).

5. **Melhorias / Rich Results.** Não ignorar structured data, breadcrumbs, FAQ — rich results
   aumentam CTR.

6. **Tendência > snapshot.** Comparar períodos equivalentes (semana/semana, mês/mês YoY) para
   eliminar sazonalidade. Não alarmar com 1–2 dias (delay e volatilidade naturais do GSC).

## Output Format

```yaml
type: gsc_analysis
period: "[período comparado]"
indexing:
  valid: 0
  excluded: 0
  errors: 0
  unintended_exclusions: ["[padrão]"]
ctr_opportunities:
  - query: "[query]"
    impressions: 0
    ctr: "0%"
    position: 0
push_opportunities:
  - query: "[query]"
    position: 0
core_web_vitals:
  poor: ["[url]"]
  device: "mobile | desktop | ambos"
correlations: ["[insight de cliques×impressões]"]
```

## Output Example

```markdown
## Indexação
Válidas: 1.640 · Excluídas: 980 · Com erro: 23
⚠️ 410 páginas "Duplicada sem canonical" — problema de canônico (escalar P2).

## Oportunidades de CTR (>500 impr., CTR <3%)
| Query | Impressões | CTR | Posição |
|---|---|---|---|
| "japan rail pass price" | 8.200 | 2,1% | 4,3 |
→ Reescrever title/meta para subir CTR sem mexer no ranking.

## Push para Top 5 (posição 8–15)
| Query | Posição |
|---|---|
| "is jr pass worth it" | 11,2 |

## Core Web Vitals
12 páginas LCP "Ruim" (mobile) — escalar para Felipe Fix.

## Correlação
Página /blog/x: cliques −38% com impressões +12% → problema de CTR, não de ranking.
```

## Quality Criteria

- [ ] Indexação quebrada em válidas/excluídas/erro com padrões não intencionais
- [ ] Oportunidades de CTR e de push separadas com números
- [ ] CWV com device e escalonamento para o fixer
- [ ] Correlação cliques×impressões aplicada
- [ ] Períodos equivalentes comparados

## Veto Conditions

- Alarmar com dados de 1–2 dias → usar janelas estáveis
- Tratar página em posição 50+ como "indexada e ok" → marcar como oportunidade
