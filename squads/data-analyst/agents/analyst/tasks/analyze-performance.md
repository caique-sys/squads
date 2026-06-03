---
task: "analyze-performance"
order: 1
agent: analyst
input: "analysis-focus.md (dados do usuário + pergunta) + collected-data.md (benchmarks)"
output: "Seções de Performance por Canal e Insights em analysis-report.md"
---

# Task: Análise de Performance por Canal

## Process

1. **Verificar fontes ativas** em `analysis-focus.md`. Para cada fonte ativa, executar análise correspondente:
   - Social media → calcular ER, save rate, follower growth, CTR
   - GA4 → calcular engagement rate, avg. engagement time, conversions, canal breakdown
   - GSC → calcular clicks, impressions, CTR, position — identificar queries de oportunidade
   - Paid → calcular ROAS (plataforma + GA4), CPA, CTR, Frequency (se Meta Ads)

2. **Construir tabela de performance** para cada canal ativo com colunas:
   Métrica | Atual | Anterior | Variação | Benchmark | Status (✅/⚠️/🔴)

3. **Calcular variações** com uma casa decimal. Classificar:
   - 🔴 Crítico: >±25%
   - ⚠️ Atenção: ±10-25%
   - ✅ Estável/Bom: <±10%

4. **Identificar top 3 e bottom 3** em cada canal onde aplicável:
   - Social: por ER dos posts individuais
   - SEO: por variação de CTR nas queries
   - Paid: por CPA por campanha/criativo

5. **Sintetizar 4-6 insights** no formato obrigatório:
   ```
   **[Insight]:** [dado com número e variação]
   **Implicação:** [o que significa para o negócio]
   **Sugere:** [direção de ação]
   **Confiança:** [Alta/Média/Baixa] — [justificativa]
   ```

## Output Format

```yaml
type: performance_analysis
period: "[período analisado]"
channels_analyzed:
  - social_media
  - ga4_gsc
  - paid_traffic
tables:
  social_media: "[markdown table]"
  ga4: "[markdown table]"
  gsc: "[markdown table]"
  paid: "[markdown table]"
top_performers:
  - channel: social
    metric: ER
    items: ["post A: 9.4%", "post B: 8.1%", "post C: 7.2%"]
bottom_performers:
  - channel: social
    metric: ER
    items: ["post X: 1.2%", "post Y: 1.8%", "post Z: 2.1%"]
insights:
  - id: 1
    finding: "[dado específico]"
    implication: "[impacto no negócio]"
    suggests: "[direção de ação]"
    confidence: "Alta/Média/Baixa"
    confidence_reason: "[justificativa]"
```

## Output Example

```markdown
## Performance Social — Instagram (Fev vs. Jan 2026)

| Métrica | Fev 2026 | Jan 2026 | Variação | Benchmark Setor | Status |
|---------|----------|----------|----------|-----------------|--------|
| ER (by Reach) | 4,8% | 3,8% | **+26,3%** | 3-6% (1K-10K) | ✅ Bom |
| Save Rate | 2,1% | 1,6% | +31,2% | 1-3% | ✅ Bom |
| CTR (link bio) | 1,2% | 1,4% | -14,3% | 0.8-2% | ⚠️ Atenção |
| Reach Total | 58.400 | 52.100 | +12,1% | — | ✅ Bom |

**Top Post:** "7 prompts de IA" — ER 9,4%, Saves 180

## Insight 1

**Carrosséis educacionais sobre IA têm ER 2,2x acima da média da conta.**
O ER médio dos 3 posts de carrossel sobre IA foi 8,2% vs. 3,8% geral.
Save rate médio nesses posts: 4,3% vs. 1,6% geral — padrão por 8 semanas consecutivas.
**Implicação:** Audiência considera esse conteúdo de valor permanente.
**Sugere:** Aumentar frequência de carrosséis educacionais sobre IA.
**Confiança:** Alta — 8 semanas consecutivas, corroborado por save rate.
```

## Quality Criteria

- [ ] Todas as tabelas têm coluna de benchmark de setor
- [ ] Todas as variações têm classificação de status (✅/⚠️/🔴)
- [ ] Top 3 e bottom 3 identificados onde aplicável
- [ ] 4-6 insights com estrutura completa (dado + implicação + sugere + confiança)
- [ ] Nenhum qualificador vago presente

## Veto Conditions

- Tabela sem coluna de comparação (período anterior ou benchmark) → adicionar antes de prosseguir
- Insight sem implicação de negócio explícita → reescrever com "Implicação:" obrigatório
