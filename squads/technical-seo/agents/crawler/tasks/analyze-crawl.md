---
task: "analyze-crawl"
order: 2
agent: crawler
input: "output/crawl-export/ (relatórios do Step 02) ou CSV de Screaming Frog do usuário"
output: "output/crawl-issues.md"
---

# Task: Análise de Crawl e Classificação de Erros

## Process

1. **Carregar os exports** de `output/crawl-export/` (ou o CSV fornecido pelo usuário).

2. **Percorrer o Checklist de Erros Técnicos** (do `crawler.custom.md`), marcando o que existe:
   - **P1 (crítico):** páginas importantes bloqueadas (robots/noindex), 5xx em massa, site não
     indexável, HTTPS quebrado/cert expirado.
   - **P2 (alto):** 4xx em URLs com backlinks, redirect chains (3+), canonical apontando errado,
     duplicadas sem canonical, sitemap XML desatualizado/com erro.
   - **P3 (médio):** títulos/meta duplicados ou ausentes, imagens sem alt, links internos
     quebrados, H1 ausente/múltiplo.
   - **P4 (backlog):** URLs não amigáveis, parâmetros não gerenciados, paginação.

3. **Contextualizar cada erro com valor de negócio** — volume com contexto, não número solto:
   > "342 imagens sem alt text — 47 delas em páginas de produto que ranqueiam para keywords
   > comerciais. Priorizar essas 47."

4. **Crawl budget (sites +10k páginas):** identificar parâmetros gerando duplicação, faceted
   navigation sem controle, páginas tiradas do crawl acidentalmente.

5. **Cruzar 4xx com inlinks** (bulk export) para saber quais 4xx têm links internos/externos
   apontando — esses sobem de prioridade.

6. **Consolidar** em `output/crawl-issues.md`, agrupado por prioridade, cada erro com páginas
   afetadas, impacto e 2–3 exemplos de URL.

## Output Format

```yaml
type: crawl_analysis
domain: "https://dominio.com"
issues:
  P1:
    - error: "[erro]"
      pages_affected: 0
      impact: "[por que importa para o negócio]"
      examples: ["url1", "url2"]
  P2: [...]
  P3: [...]
  P4: [...]
crawl_budget_notes: "[parâmetros, faceted nav, duplicação]"
```

## Output Example

```markdown
## Erros Críticos (P1)

| Erro | Páginas | Impacto | Exemplos |
|---|---|---|---|
| Páginas de categoria com `noindex` acidental | 12 | Categorias comerciais fora do índice — perda direta de tráfego orgânico | /cat/tenis, /cat/corrida |

## Erros Altos (P2)

| Erro | Páginas | Impacto | Exemplos |
|---|---|---|---|
| 4xx com backlinks | 9 | Link equity desperdiçada; 9 URLs 404 recebem backlinks externos | /produto-antigo-x (5 ref. domains) |
| Cadeias de redirect 3+ | 47 | Diluição de equity e crawl budget | /a → /b → /c → /d |

## Crawl Budget
Parâmetro `?sort=` gera 1.400 URLs duplicadas indexáveis — recomendar canonical + regra no GSC.
```

## Quality Criteria

- [ ] Todo erro tem contagem de páginas + impacto de negócio (não só o número)
- [ ] Erros agrupados por prioridade P1–P4 (nunca tabela única sem priorização)
- [ ] 4xx cruzados com inlinks/backlinks
- [ ] Crawl budget avaliado em sites grandes
- [ ] Exemplos de URL reais por erro

## Veto Conditions

- Listar todos os erros numa tabela gigante sem priorização → reorganizar por P1–P4
- Recomendar bloquear páginas no robots.txt sem avaliar valor de negócio → revisar
