---
task: "collect-competitor-benchmarks"
order: 1
agent: collector
input: "analysis-focus.md — fontes de dados ativas, setor do cliente, competidores mencionados"
output: "Seção de benchmarks de setor e dados de competidores em collected-data.md"
---

# Task: Coletar Benchmarks de Setor e Dados de Competidores

## Process

1. **Ler `output/analysis-focus.md`** e extrair: (a) fontes de dados ativas, (b) setor/vertical do cliente, (c) tier de tamanho (seguidores, tráfego estimado), (d) URLs de competidores mencionados.

2. **Para cada canal ativo, buscar benchmarks de setor** usando WebSearch:
   - Social Media: query `"[setor] instagram engagement rate benchmark 2025"` + `"[setor] social media benchmarks report 2025"`
   - GA4/GSC: query `"GA4 engagement rate benchmark [setor] 2025"` + `"google search console CTR benchmark 2025"`
   - Paid: query `"[setor] meta ads benchmarks 2025"` + `"google ads CPA benchmark [setor] 2025"`
   Usar WebFetch nas páginas mais promissoras para extrair dados específicos.

3. **Para cada competidor mencionado** (se houver), coletar dados públicos:
   - Buscar perfil público no Instagram/LinkedIn: seguidores, posts recentes, frequência aparente
   - Buscar site via WebSearch para identificar presença orgânica básica

4. **Registrar todos os dados em tabela** com colunas: Métrica | Valor | Setor/Tier | Fonte | Data | Confiança.

5. **Documentar gaps** — benchmarks procurados mas não encontrados em fontes confiáveis.

## Output Format

```yaml
type: benchmark_collection
benchmarks:
  social_media:
    - metric: "Engagement Rate Instagram (by Reach)"
      value: "3.5-6%"
      tier: "Serviços, 1K-10K seguidores"
      source: "Rival IQ 2025 Report"
      source_url: "https://..."
      access_date: "YYYY-MM-DD"
      confidence: "Alta"
  web_ga4:
    - metric: "Engagement Rate GA4"
      value: "55-68%"
      source: "..."
  paid:
    - metric: "CTR Google Search Ads"
      value: "3-6% (serviços)"
      source: "..."
competitors:
  - name: "Concorrente X"
    ig_followers: 24000
    ig_posts_per_week_est: 6
    source: "Perfil público Instagram"
    access_date: "YYYY-MM-DD"
gaps:
  - metric: "DR Competidores"
    reason: "Requer ferramenta paga (Ahrefs/Moz)"
  - metric: "ROAS médio setor [X]"
    reason: "Dado não disponível em fontes públicas confiáveis"
```

## Output Example

```markdown
## Benchmarks de Setor — Social Media

| Métrica | Benchmark | Setor/Tier | Fonte | Data | Confiança |
|---------|-----------|------------|-------|------|-----------|
| ER Instagram (by Reach) | 3.5-6% | Marketing/Serviços, 1K-10K | Rival IQ 2025 | 2025-02 | Alta |
| Save Rate | 1.0-2.5% | Serviços B2B | Hootsuite 2025 | 2025-01 | Média |
| Follower Growth mensal | 0.5-1.5% | Agências <10K | Sprout Social 2025 | 2025-03 | Alta |

## Gaps de Dados

- **DR dos competidores**: requer Ahrefs/Moz pago — não disponível
- **ROAS médio de agências**: não encontrado em fontes públicas gratuitas
```

## Quality Criteria

- [ ] Benchmarks encontrados têm fonte com URL e data de acesso
- [ ] Nível de confiança está atribuído a cada benchmark
- [ ] Gaps estão documentados com razão
- [ ] Dados de competidores são apenas de fontes públicas verificáveis
- [ ] Nenhuma interpretação ou opinião está incluída

## Veto Conditions

- Apresentar benchmarks sem URL de fonte → reexecutar com busca de fontes
- Incluir dado de competidor não verificável publicamente → remover e documentar como gap
