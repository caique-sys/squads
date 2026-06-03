---
task: "implement-fixes"
order: 1
agent: fixer
input: "output/priority-matrix.md (itens aprovados) + crawl-issues.md + gsc-analysis.md"
output: "output/fix-log.md"
---

# Task: Implementação de Correções Técnicas

## Process

1. **Filtrar pelos itens aprovados** na `priority-matrix.md`. Não implementar nada fora do que
   o usuário aprovou no checkpoint do Step 05.

2. **Para cada correção**, entregar sem ambiguidade:
   - **Onde:** arquivo + linha, ou painel de admin específico.
   - **O que:** código/configuração **antes → depois**.
   - **Como verificar:** URL de teste no GSC, validador de schema, PageSpeed Insights, etc.

3. **Adaptar por plataforma:**
   - **WordPress:** Yoast/RankMath (meta), `.htaccess` (redirects), `functions.php` (canonicals).
   - **Next.js:** `generateMetadata`/`next/head` (meta), `next.config.js` (redirects).
   - **Shopify:** `theme.liquid` (meta), URL redirects no admin.
   - **Webflow:** SEO settings por página, código custom no head.
   - **HTML estático:** edição direta + regras de servidor.

4. **Mudanças de indexação em massa** (robots.txt, sitemaps, canonical global) → **apresentar e
   aguardar aprovação explícita** antes de aplicar.

5. **Redirects sempre diretos** — 301 de A→C, nunca cascata A→B→C.

6. **Rollback plan** documentado para cada mudança significativa.

7. Marcar cada item como **Aplicado** (quando o usuário deu acesso) ou **Recomendado**
   (instrução para o usuário aplicar).

## Output Format

```yaml
type: fix_log
fixes:
  - error: "[erro corrigido]"
    platform: "wordpress | nextjs | shopify | webflow | html"
    location: "[arquivo/linha ou painel]"
    before: "[código/config atual]"
    after: "[código/config novo]"
    verify: "[como validar]"
    rollback: "[como reverter]"
    status: "aplicado | recomendado"
    mass_index_change: false
```

## Output Example

```markdown
## Correção 1 — Remover noindex acidental (P1)
**Plataforma:** WordPress (Yoast) · **Status:** Recomendado (requer acesso)
**Onde:** Yoast → Search Appearance → Taxonomies → Categories
**Antes:** `Show Categories in search results? = No` (gera `noindex`)
**Depois:** `= Yes`
**Verificar:** URL Inspection no GSC nas 12 categorias → "Indexação permitida? Sim"
**Rollback:** reverter o toggle.
**Indexação em massa:** sim → confirmado com usuário antes de aplicar.

## Correção 2 — Encadear redirects diretos (P2)
**Plataforma:** Next.js · **Onde:** next.config.js → redirects()
**Antes:** /a→/b, /b→/c, /c→/d (cadeia) **Depois:** /a→/d, /b→/d, /c→/d (diretos, 301)
**Verificar:** `curl -I` retorna 301 direto para /d.
**Rollback:** restaurar as regras antigas (em comentário no PR).
```

## Quality Criteria

- [ ] Só itens aprovados na matriz foram implementados
- [ ] Cada correção tem onde + antes/depois + como verificar + rollback
- [ ] Mudanças de indexação em massa tiveram aprovação explícita
- [ ] Redirects diretos, sem cascata
- [ ] Status (aplicado/recomendado) claro por item

## Veto Conditions

- Implementar item não aprovado na matriz → remover
- Mudança de robots/canonical global sem aprovação explícita → parar e perguntar
- Redirect em cascata → refazer como direto
