---
step: "02"
name: "Coleta de Dados Públicos e Benchmarks"
type: agent
agent: collector
inputFile: squads/data-analyst/output/analysis-focus.md
---

# Coleta de Dados Públicos — Cláudia Coleta

## Instrução ao Pipeline Runner

Ativar Cláudia Coleta como **subagent** com as seguintes instruções.

---

## Contexto

Ler o arquivo `output/analysis-focus.md` para entender:
- Quais fontes de dados estão disponíveis
- Qual o período de análise
- Quais competidores foram mencionados (se houver)
- Qual a pergunta de negócio central

---

## Tarefas a Executar (em paralelo onde possível)

### Tarefa 1: Benchmarks de Setor (collect-competitor-benchmarks)

Buscar dados públicos de benchmarks para as fontes ativas na análise:

**Se redes sociais estão incluídas:**
- Buscar benchmarks de Engagement Rate para o setor/niche do cliente
- Buscar benchmarks de Follower Growth Rate para o tier de seguidores
- Fontes preferidas: Sprout Social Benchmark Report, Rival IQ, Hootsuite Industry Benchmarks

**Se GA4/GSC estão incluídos:**
- Buscar benchmarks de Engagement Rate GA4 para o vertical do cliente
- Buscar CTR médio por posição no Google para o setor
- Fontes preferidas: Google Benchmark Data, CXL.com benchmarks, Conductor research

**Se tráfego pago está incluído:**
- Buscar benchmarks de CTR, CPC, e CPA para o setor nos canais relevantes (Google Ads, Meta Ads)
- Buscar ROAS médio para o vertical e modelo de negócio
- Fontes preferidas: WordStream Industry Report, AdEspresso Benchmarks, Meta Ads benchmarks

**Se análise de competidores está incluída:**
- Buscar dados públicos dos competidores mencionados usando WebSearch
- Dados a coletar (públicos): seguidores nas redes, frequência aparente de posts, presença orgânica, domínio do site
- Usar web_fetch para inspecionar perfis públicos quando necessário

### Tarefa 2: Standards de Indústria (collect-industry-standards)

- Buscar quaisquer relatórios de indústria relevantes publicados nos últimos 6 meses para o setor do cliente
- Identificar tendências do setor que sejam contexto relevante para a análise

---

## Output Esperado

Salvar em `output/collected-data.md` seguindo este formato:

```markdown
# Dados Coletados — [Data]

## Benchmarks de Setor

### Social Media
| Métrica | Benchmark (setor/tier) | Fonte | Data |
|---------|------------------------|-------|------|

### Web / SEO
| Métrica | Benchmark | Fonte | Data |
|---------|-----------|-------|------|

### Tráfego Pago
| Métrica | Benchmark | Fonte | Data |
|---------|-----------|-------|------|

## Dados de Competidores (se aplicável)
| Concorrente | Métrica | Valor | Fonte | Data de Acesso |
|-------------|---------|-------|-------|----------------|

## Contexto de Mercado
[Tendências relevantes encontradas]

## Gaps de Dados
[O que não foi possível encontrar e por quê]
```
