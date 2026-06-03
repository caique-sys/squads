---
step: "06"
name: "Implementação de Correções"
type: agent
agent: fixer
outputFile: squads/technical-seo/output/fix-log.md
---

# Step 06: Implementação de Correções

## Para o Pipeline Runner

Ativar o **Felipe Fix** (🔧) para implementar as correções **aprovadas** na matriz do Step 05,
gerando código/configuração/instruções precisas por plataforma, sempre com aprovação prévia
para mudanças em produção.

Executar a task: `agents/fixer/tasks/implement-fixes.md`.

## Inputs

- `output/priority-matrix.md` — apenas os itens aprovados pelo usuário.
- `output/crawl-issues.md` e `output/gsc-analysis.md` — contexto técnico de cada erro.

## Procedimento (resumo — detalhe na task)

1. Para cada correção aprovada, entregar: **onde** (arquivo/linha/painel), **o que** mudar
   (antes → depois), e **como verificar** que funcionou.
2. Adaptar por plataforma (WordPress/Yoast, Next.js generateMetadata, Shopify theme.liquid,
   Webflow, HTML estático).
3. Para mudanças que afetam indexação em massa, **apresentar e aguardar aprovação explícita**.
4. Redirects sempre **diretos** (301 A→C, nunca cascata A→B→C).
5. Documentar **rollback** para cada mudança significativa.

## Output esperado

`output/fix-log.md` — log de cada correção: erro, ação, código/config, método de validação e
plano de rollback. Marcar o que foi aplicado vs. o que é recomendação para o usuário aplicar.

Avançar para o Step 07 (Relatório Técnico).
