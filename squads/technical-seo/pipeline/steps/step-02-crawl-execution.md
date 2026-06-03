---
step: "02"
name: "Execução do Crawl (Screaming Frog MCP)"
type: agent
agent: crawler
outputFile: squads/technical-seo/output/crawl-export/
---

# Step 02: Execução do Crawl com Screaming Frog (MCP)

## Para o Pipeline Runner

Ativar o **Carlos Crawler** (🕷️) para executar o crawl real do site usando o servidor MCP
nativo do Screaming Frog SEO Spider. Este step **produz os dados**; o Step 03 os analisa.

Executar a task: `agents/crawler/tasks/run-screaming-frog-crawl.md`.

Pré-requisito: a skill **screaming-frog** (`skills/screaming-frog/SKILL.md`). Leia-a se ainda
não conhece os nomes das tools (`sf_*`) e as limitações.

## Inputs

- `output/intake-brief.md` — domínio, modo de crawl (headless vs. GUI), limites de escopo.

## Procedimento (resumo — detalhe na task)

1. **Validar a conexão** com `sf_list_crawls`. Se falhar, parar e instruir o usuário
   (app aberto? v24+? licença? Configuration → MCP Server habilitado?). **Não** estimar dados.
2. **Iniciar o crawl** conforme o modo definido no brief:
   - **Headless:** `sf_crawl(url=...)` com os limites de escopo aplicáveis.
   - **GUI/JS:** o usuário rodou o crawl na GUI; carregar com `sf_load_crawl`.
3. **Monitorar** com `sf_crawl_progress` até 100% (sites grandes levam minutos — avisar o usuário).
4. **Exportar os relatórios-chave** (`sf_list_available_reports` → `sf_generate_report`) e os
   dados brutos (`sf_export_seo_element_urls` / `sf_generate_bulk_export`) para
   `output/crawl-export/`.
5. **Registrar o sumário do crawl** (URLs encontradas, % por response code, tempo) em
   `output/crawl-export/crawl-summary.md`.

## Checkpoint humano implícito

Se o crawl exceder os limites de escopo ou o site exigir JS rendering não previsto no brief,
**pausar e confirmar com o usuário** antes de continuar — não desperdiçar tempo/banda.

## Output esperado

- `output/crawl-export/` com os relatórios e exports brutos do Screaming Frog.
- `output/crawl-export/crawl-summary.md` com os números do crawl.

Avançar para o Step 03 (Análise de Crawl).
