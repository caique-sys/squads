---
step: "04"
name: "Análise de Performance e Insights"
type: agent
agent: analyst
inputFile: squads/data-analyst/output/analysis-focus.md
---

# Análise de Performance — Murilo Métricas

## Contexto

Ler:
1. `output/analysis-focus.md` — foco, período, pergunta de negócio, dados fornecidos pelo usuário
2. `output/collected-data.md` — benchmarks e dados competitivos coletados pela Cláudia
3. `pipeline/data/domain-framework.md` — framework operacional de análise
4. `pipeline/data/quality-criteria.md` — critérios de qualidade e benchmarks por canal
5. `pipeline/data/anti-patterns.md` — erros a evitar
6. `pipeline/data/output-examples.md` — exemplos do padrão de entrega esperado

---

## Instruções de Execução

### Tarefa 1: analyze-performance

Executar análise completa de performance seguindo o framework de 6 fases:

**Fase 1 — Contexto:**
Definir o escopo exato da análise com base no `analysis-focus.md`. Registrar a pergunta de negócio
central que a análise deve responder.

**Fase 2 — Validação dos dados:**
Verificar consistência dos dados fornecidos. Sinalizar qualquer inconsistência (ex: divergência
entre GA4 e GSC). Documentar limitações.

**Fase 3 — Análise de padrões e anomalias:**
Para cada canal disponível, calcular variações e classificar movimentos:
- >±25% = Crítico (🔴)
- ±10% a ±25% = Atenção (⚠️)
- <±10% = Estável (✅)

Identificar top 3 e bottom 3 performers em cada canal.

**Fase 4 — Benchmarking:**
Comparar cada métrica-chave contra: (a) período anterior, (b) benchmark de setor coletado.
Usar tabelas estruturadas com colunas: Métrica | Atual | Anterior | Variação | Benchmark | Status.

**Fase 5 — Síntese de insights:**
Produzir 4-6 insights seguindo a estrutura obrigatória:
```
**[Insight]:** [dado específico com número]
**Implicação:** [o que significa para o negócio]
**Sugere:** [direção de ação]
**Confiança:** [Alta/Média/Baixa] — [justificativa]
```

### Tarefa 2: benchmark-analysis

Aprofundar a análise competitiva e de benchmarks:
- Comparar o cliente contra os competidores coletados pela Cláudia
- Identificar gaps e vantagens em cada dimensão
- Calcular Share of Voice estimado onde os dados permitirem

---

## Output

Salvar análise completa em `output/analysis-report.md` seguindo a estrutura de relatório padrão
do `domain-framework.md`. O relatório deve incluir todas as seções:
Sumário Executivo, Performance por Canal, Insights Aprofundados, Análise Competitiva (se aplicável).
