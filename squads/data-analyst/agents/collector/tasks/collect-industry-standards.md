---
task: "collect-industry-standards"
order: 2
agent: collector
input: "analysis-focus.md — setor, período, pergunta de negócio"
output: "Seção de contexto de mercado em collected-data.md"
---

# Task: Coletar Standards de Indústria e Contexto de Mercado

## Process

1. **Identificar o contexto de mercado relevante** para a análise. Baseado no setor e na pergunta de negócio do `analysis-focus.md`, identificar 1-2 tendências ou mudanças de setor que podem ser relevantes.

2. **Buscar relatórios recentes (últimos 6 meses)** que incluam dados de performance digital para o setor do cliente. Query padrão: `"[setor] digital marketing report 2025"` + `"[setor] marketing trends 2026"`.

3. **Extrair dados específicos e mensuráveis** — não tendências genéricas. Ex: "engagement em vídeo curto cresceu 28% YoY no setor de serviços profissionais" (com fonte).

4. **Verificar se há mudanças de plataforma ou algoritmo recentes** relevantes para os canais ativos na análise. Ex: mudanças no algoritmo do Instagram, atualizações do GA4, novidades do Meta Ads.

5. **Compilar em seção "Contexto de Mercado"** no formato de bullets com fonte.

## Output Format

```markdown
## Contexto de Mercado

### Tendências Relevantes — [Setor] — [Data]

- **[Tendência 1]:** [dado específico com número]
  Fonte: [Nome] | URL: [link] | Data: [YYYY-MM]
  Confiança: [Alta/Média/Baixa]

- **[Tendência 2]:** [dado específico com número]
  Fonte: ...

### Mudanças de Plataforma (últimos 90 dias)

- **[Plataforma]:** [mudança específica e seu impacto esperado]
  Fonte: ...
```

## Output Example

```markdown
## Contexto de Mercado

### Tendências Relevantes — Marketing Digital B2B — Mar 2026

- **Conteúdo de vídeo curto (Reels/TikTok) cresceu 34% em alcance orgânico no setor de serviços profissionais** vs. 2025. Isso sugere que formatos de vídeo continuam ganhando distribuição algorítmica.
  Fonte: Sprout Social Index 2026 | Data: 2026-01 | Confiança: Média

- **CPAs médios de Google Ads para serviços B2B subiram 12% em 2025**, pressionados pelo aumento de concorrência no leilão.
  Fonte: WordStream Google Ads Benchmarks 2025 | Data: 2025-10 | Confiança: Alta

### Mudanças de Plataforma

- **Instagram (Jan 2026):** algoritmo passou a dar mais peso para saves e compartilhamentos em Direct Messages vs. likes na distribuição orgânica de posts de feed. Impacto: save rate e DM shares são indicadores mais críticos para alcance orgânico.
  Fonte: Meta for Creators Blog | Data: 2026-01 | Confiança: Alta
```

## Quality Criteria

- [ ] Apenas dados específicos e mensuráveis (não tendências genéricas)
- [ ] Cada item tem fonte + URL + data
- [ ] Mudanças de plataforma relevantes estão incluídas quando disponíveis
- [ ] Máximo de 5 tendências — qualidade sobre quantidade

## Veto Conditions

- Incluir "tendências" sem dados quantitativos → substituir por dados concretos ou remover
- Citar fonte sem URL → buscar URL específica ou remover
