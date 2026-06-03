---
task: "benchmark-analysis"
order: 2
agent: analyst
input: "analysis-report.md (parcial) + collected-data.md (competidores)"
output: "Seção de Análise Competitiva em analysis-report.md"
---

# Task: Análise de Benchmarks e Posição Competitiva

## Process

1. **Verificar se há dados de competidores** em `collected-data.md`. Se não houver, pular esta task.

2. **Construir tabela comparativa multi-dimensional** entre cliente e competidores para cada dimensão disponível:
   - Social: seguidores, ER médio estimado, frequência de posts
   - SEO/web: DR estimado, volume de conteúdo, tráfego estimado
   - Paid: presença em anúncios (verificável por search)
   - SOV estimado nas queries mais relevantes

3. **Calcular Share of Voice estimado** para as keywords/queries mais relevantes quando os dados permitirem.

4. **Identificar gaps (onde cliente está abaixo do competidor)** e **vantagens (onde cliente está acima)**.

5. **Identificar oportunidades de diferenciação** — dimensões onde nenhum competidor está forte,
   ou onde o cliente tem vantagem não explorada.

6. **Não recomendar imitação de competidor.** Toda análise competitiva deve resultar em identificação
   de gap para explorar, não de estratégia a copiar.

## Output Format

```markdown
## Análise Competitiva — [Data]

### Mapa Competitivo

| Dimensão | [Cliente] | [Concorrente A] | [Concorrente B] | Benchmark Setor |
|----------|-----------|-----------------|-----------------|-----------------|
| [Métrica 1] | ... | ... | ... | ... |

### Gaps e Vantagens

**Gaps (áreas abaixo dos concorrentes):**
1. [Gap 1]: [dado que evidencia + implicação]

**Vantagens (áreas acima dos concorrentes):**
1. [Vantagem 1]: [dado que evidencia + como explorar]

**Oportunidades de Diferenciação:**
1. [Oportunidade]: [espaço não explorado pelos concorrentes + potencial estimado]
```

## Output Example

```markdown
## Análise Competitiva — Mar 2026

### Mapa Competitivo

| Dimensão | GoodySEO | Agência X | Agência Y | Benchmark Setor |
|----------|----------|-----------|-----------|-----------------|
| Seguidores IG | 4.820 | 24.000 | 11.200 | — |
| ER Médio IG (est.) | 4,8% | ~2,1% | ~2,9% | 3-5% |
| Posts/semana IG | 4,5 | 7 | 5 | — |
| DR (Ahrefs est.) | 22 | 48 | 35 | 35 médio |

### Gaps

1. **Autoridade de domínio (DR)**: GoodySEO está 37% abaixo da média dos concorrentes (22 vs. 35 médio). Isso significa menor capacidade de ranquear para keywords competitivas sem investimento em link building.

### Vantagens

1. **Engajamento qualitativo**: ER de 4,8% é 2,3x superior ao ER da Agência X (líder em seguidores). Audiência menor mas mais engajada — diferencial de qualidade sobre quantidade.

### Oportunidades de Diferenciação

1. **"SEO + IA" como categoria própria**: nenhum dos concorrentes tem conteúdo de qualidade cruzando SEO e automação de IA. GoodySEO lidera em SOV nesse cluster (4,1% vs. max. 2,8% dos concorrentes).
```

## Quality Criteria

- [ ] Tabela comparativa inclui benchmark de setor como coluna
- [ ] Gaps e vantagens são evidenciados por dados, não por opinião
- [ ] Oportunidades articulam diferenciação, não imitação
- [ ] Nenhuma recomendação de "fazer o mesmo que o concorrente X"

## Veto Conditions

- Apresentar dados de competidores sem citar fonte → remover ou marcar como estimativa
- Recomendar imitar estratégia de concorrente → reescrever como oportunidade de diferenciação
