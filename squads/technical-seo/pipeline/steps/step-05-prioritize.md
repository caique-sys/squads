---
step: "05"
name: "Priorização de Erros"
type: checkpoint
outputFile: squads/technical-seo/output/priority-matrix.md
---

# 🛑 Checkpoint: Priorização de Erros

## Para o Pipeline Runner

Consolidar os achados do Step 03 (`crawl-issues.md`) e do Step 04 (`gsc-analysis.md`) em uma
**matriz de priorização** e obter a decisão do usuário sobre o que corrigir primeiro. O Felipe
Fix (Step 06) só atua sobre o que for aprovado aqui.

## Inputs

- `output/crawl-issues.md`
- `output/gsc-analysis.md`

## Ação do Pipeline Runner

1. Cruzar os erros das duas fontes, removendo duplicidade (ex.: páginas noindex que também
   aparecem como queda de cliques no GSC).
2. Montar a matriz **Impacto × Esforço**, classificando cada erro:
   - **P1** alto impacto / qualquer esforço → corrigir já
   - **P2** alto impacto / baixo-médio esforço
   - **P3** médio impacto
   - **P4** baixo impacto → backlog
3. Apresentar a matriz ao usuário e perguntar:

> Quais blocos você aprova para correção agora? (ex.: "P1 e P2", ou itens específicos)
> Alguma mudança que afete indexação em massa (robots.txt, canonical global) precisa de
> revisão extra antes de eu implementar?

4. Salvar a decisão em `output/priority-matrix.md`.

## Formato de Salvamento

```markdown
# Matriz de Priorização — [Domínio] — [Data]

| Erro | Fonte | Páginas | Impacto | Esforço | Prioridade | Aprovado p/ correção |
|---|---|---|---|---|---|---|

**Aprovado pelo usuário:** [blocos/itens]
**Requer revisão extra (indexação em massa):** [itens]
```

Após aprovação, avançar para o Step 06 (Implementação de Correções).
