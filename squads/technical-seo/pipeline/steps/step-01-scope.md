---
step: "01"
name: "Definição do Escopo Técnico"
type: checkpoint
outputFile: squads/technical-seo/output/intake-brief.md
---

# 🛑 Checkpoint: Definição do Escopo Técnico

## Para o Pipeline Runner

Este checkpoint coleta tudo que os steps seguintes precisam **antes** de iniciar o crawl.
O Carlos Crawler (Step 02 — execução do crawl e Step 03 — análise) e a Giovana GSC
(Step 04) dependem dessas respostas. Não avance sem elas.

---

## Contexto do Squad

**Technical SEO** é o time de SEO técnico da **{company_name}**. Identifica e corrige
erros que impedem o crescimento orgânico, combinando o crawl real do site (Screaming Frog)
com os dados do Google Search Console.

---

## Perguntas ao Usuário

**1. Qual é o domínio (ou subdomínio/seção) a auditar?**
Ex.: `https://www.cliente.com` — informe o protocolo e se deve incluir subdomínios.

**2. Qual o tipo de auditoria?**
1. Auditoria completa (crawl do site inteiro + GSC)
2. Auditoria focada (uma seção/diretório específico)
3. Re-auditoria (comparar com auditoria anterior em `output/`)

**3. O site depende de JavaScript para renderizar conteúdo?** (decisivo para o crawl)
- **Não / site server-side** → posso rodar o crawl headless direto pelo MCP (`sf_crawl`).
- **Sim / SPA (React, Vue, Next client-side), faceted navigation, ou área logada** →
  o crawl headless usa config padrão **sem** JS rendering. Nesse caso peça ao usuário para
  **configurar e rodar o crawl na GUI do Screaming Frog** (com JS Rendering ligado) e salvar
  o arquivo `.seospider`; o Step 02 então carrega via `sf_load_crawl`.

**4. Há limites de escopo?**
Limite de URLs, exclusão de parâmetros/diretórios, ou crawl de staging atrás de auth?

**5. Você tem o Screaming Frog conectado?** (necessário para o Step 02)
Confirme: SEO Spider **v24+**, licença paga ativa, **Configuration → MCP Server** habilitado,
e o app **aberto**. O Step 02 valida a conexão com `sf_list_crawls` antes de crawlear.
Se não tiver, o squad pode operar com export CSV manual do Screaming Frog como fallback.

**6. Você tem exportações do Google Search Console?** (para o Step 04)
Performance, Cobertura/Indexação, Core Web Vitals — CSV ou print. Opcional mas recomendado.

**7. Esta auditoria tem uma task no ClickUp?** (opcional)
Informe o ID (`app.clickup.com/t/[ID]`) para o pipeline fechá-la ao final. Senão, `skip`.

---

## Ação do Pipeline Runner

1. Registrar as respostas.
2. Determinar o **modo de crawl** (headless `sf_crawl` vs. GUI + `sf_load_crawl`) a partir da resposta 3.
3. Salvar em `output/intake-brief.md` no formato abaixo.
4. Avançar para o Step 02 (Carlos Crawler — Execução do Crawl).

## Formato de Salvamento

```markdown
# Intake Brief — Technical SEO

**Domínio:** [url + escopo de subdomínios]
**Tipo de auditoria:** [completa / focada / re-auditoria]
**JS rendering necessário:** [sim/não]
**Modo de crawl:** [headless sf_crawl | GUI + sf_load_crawl]
**Limites de escopo:** [limite de URLs / exclusões / staging]
**Screaming Frog conectado:** [sim/não — versão/licença confirmadas?]
**Dados GSC disponíveis:** [sim/não — quais relatórios]
**ClickUp task_id:** [id ou "skip"]
```
