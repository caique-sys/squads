---
task: "run-screaming-frog-crawl"
order: 1
agent: crawler
skill: screaming-frog
input: "intake-brief.md (domínio, modo de crawl, limites de escopo)"
output: "output/crawl-export/ (relatórios + exports brutos) e crawl-summary.md"
---

# Task: Executar Crawl com Screaming Frog (MCP)

Esta task usa a skill **screaming-frog** (`skills/screaming-frog/SKILL.md`) — o servidor MCP
nativo do SEO Spider v24+, SSE em `http://127.0.0.1:11435/mcp`. As tools têm prefixo `sf_`.

## Process

1. **Validar a conexão.** Chamar `sf_list_crawls`.
   - Retornou (mesmo lista vazia) → bridge ativa, seguir.
   - Erro/timeout → **parar** e instruir o usuário, sem inventar dados:
     > O Screaming Frog não respondeu. Confira: app **aberto**, **v24+**, **licença paga**
     > ativa, e **Configuration → MCP Server** habilitado (com base directory apontando para
     > a pasta do projeto). Reabra e me avise para eu tentar de novo.
   - Se o usuário não tiver SF, usar o **fallback CSV** (ver fim desta task).

2. **Escolher o modo de crawl** a partir do `intake-brief.md`:
   - **Headless** (site server-side, sem JS): `sf_crawl(url="https://dominio.com")`,
     aplicando exclusões/limite de URLs do brief. Lembrar: headless = config **padrão**,
     sem JS rendering nem extração custom.
   - **GUI + load** (SPA/JS, faceted nav, ou área logada): o usuário roda o crawl na GUI com
     JS Rendering ligado e salva o `.seospider`; aqui usar `sf_load_crawl(path=...)`.

3. **Monitorar.** Se iniciou via `sf_crawl`, fazer poll com `sf_crawl_progress` até 100%.
   Avisar o usuário em sites grandes ("crawl em andamento, ~N% — sites com +10k URLs levam minutos").

4. **Descobrir relatórios.** Chamar `sf_list_available_reports` — nunca assumir que um nome de
   relatório existe; eles variam por versão/config.

5. **Exportar os relatórios-chave** com `sf_generate_report` (os que existirem na lista), cobrindo
   os erros que a análise (Step 03) vai priorizar:
   - `Response Codes:Client Error (4xx)` e `Response Codes:Server Error (5xx)`
   - `Response Codes:Redirection (3xx)` + `Redirect & Canonical Chains`
   - `Page Titles:Missing` / `Page Titles:Duplicate`
   - `Meta Description:Missing` / `Meta Description:Duplicate`
   - `H1:Missing` / `H1:Duplicate`
   - `Canonicals:Canonicalised` / `Canonicals:Missing`
   - `Directives:Noindex`
   - `Images:Missing Alt Text`
   - `Security:HTTP URLs` / certificado (quando disponível)
   Salvar todos em `output/crawl-export/`.

6. **Exportar dados brutos** úteis para correlação: `sf_export_seo_element_urls` (URLs por
   condição) e, se necessário, `sf_generate_bulk_export` (ex.: all inlinks para mapear quais
   páginas linkam para os 4xx).

7. **Registrar o sumário** em `output/crawl-export/crawl-summary.md`.

## Output Format

```yaml
type: crawl_execution
domain: "https://dominio.com"
mode: "headless | gui-load"
js_rendering: false
crawl:
  urls_found: 0
  internal_html: 0
  response_codes:
    "2xx": 0
    "3xx": 0
    "4xx": 0
    "5xx": 0
  duration: "[mm:ss]"
exports:
  - "output/crawl-export/response-codes-4xx.csv"
  - "output/crawl-export/page-titles-missing.csv"
  # ...
notes: "[limites aplicados, JS rendering, anomalias]"
```

## Output Example

```markdown
# Crawl Summary — cliente.com — 2026-06-03

**Modo:** headless (sf_crawl) · **JS rendering:** não · **Duração:** 04:12

| Response Code | URLs |
|---|---|
| 2xx | 1.842 |
| 3xx | 213 (47 cadeias de redirect) |
| 4xx | 68 |
| 5xx | 3 |

**Exports gerados (output/crawl-export/):**
- response-codes-4xx.csv, response-codes-5xx.csv
- redirect-chains.csv, page-titles-missing.csv, page-titles-duplicate.csv
- meta-description-missing.csv, h1-missing.csv, canonicals-canonicalised.csv
- directives-noindex.csv, images-missing-alt.csv

**Anomalias:** 3 erros 5xx concentrados em /api/* — confirmar se devem estar no crawl.
```

## Fallback (sem Screaming Frog conectado)

Se o usuário não tem o MCP do SF, pedir o **export CSV manual** do SEO Spider (ou de outro
crawler) e seguir direto para a análise no Step 03. Registrar no `crawl-summary.md` que o
crawl foi externo. Nunca substituir o crawl real por estimativas web_fetch sem avisar.

## Quality Criteria

- [ ] Conexão validada com `sf_list_crawls` antes de crawlear
- [ ] Modo de crawl correto para o tipo de site (JS → GUI/load, não headless)
- [ ] `sf_list_available_reports` chamado antes de gerar relatórios
- [ ] Exports salvos em `output/crawl-export/`
- [ ] `crawl-summary.md` com contagem por response code e lista de exports

## Veto Conditions

- Reportar dados de crawl **sem** ter validado a conexão → refazer com `sf_list_crawls` primeiro
- Rodar `sf_crawl` headless em site JS-dependente e tratar conteúdo ausente como erro → confirmar
  necessidade de JS rendering antes
- Substituir o crawl por estimativas sem avisar o usuário → proibido
