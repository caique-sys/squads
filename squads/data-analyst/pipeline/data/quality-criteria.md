# Quality Criteria — Data Intelligence Hub

## Critérios de Qualidade para Relatórios de Análise

Este documento define os critérios que TODA análise produzida pelo Data Intelligence Hub
deve satisfazer antes de ser entregue.

---

## Checklist de Qualidade (obrigatório para o Revisor)

### Estrutura e Completude

- [ ] O sumário executivo contém exatamente 3 bullets com implicação de negócio
- [ ] O sumário executivo pode ser lido de forma independente sem o relatório completo
- [ ] Todas as seções do relatório padrão estão presentes (performance, insights, recomendações, metodologia)
- [ ] As recomendações estão ordenadas por prioridade (P1 primeiro, P4 por último)
- [ ] A seção de metodologia especifica período, fontes, modelos de atribuição e limitações

### Precisão Métrica

- [ ] Toda métrica tem pelo menos uma coluna de comparação (período anterior, benchmark, ou meta)
- [ ] Todas as variações percentuais usam uma casa decimal consistentemente (ex: 12.3%, não "~12%")
- [ ] Anomalias (>25% de variação) estão explicitamente sinalizadas como críticas
- [ ] Nenhuma métrica é apresentada como número bruto sem contexto narrativo

### Qualidade dos Insights

- [ ] Cada insight contém: o que aconteceu + implicação para negócio + o que sugere
- [ ] Nenhum insight começa com vague qualifiers ("significativo", "bom desempenho", "relativamente")
- [ ] Todo insight tem nível de confiança atribuído (Alta/Média/Baixa) com justificativa
- [ ] Máximo de 6 insights por relatório — prioridade sobre volume

### Qualidade das Recomendações

- [ ] Cada recomendação inclui todos os 5 campos: ação, impacto esperado, confiança, esforço, prioridade
- [ ] Impacto esperado é quantificado onde possível (não "melhorar engajamento" mas "+15% ER estimado")
- [ ] Mínimo de 3, máximo de 5 recomendações por relatório
- [ ] Nenhuma recomendação propõe copiar o concorrente — toda recomendação deve articular diferenciação

### Integridade Analítica

- [ ] Correlação não é apresentada como causalidade em nenhum ponto do relatório
- [ ] Dados de plataformas pagas são comparados com GA4 e a discrepância de atribuição é documentada
- [ ] Outliers (picos, quedas extremas) são investigados e classificados: erro de dados / evento externo / tendência real
- [ ] Fontes conflitantes (quando presentes) são ambas apresentadas com suas evidências

### Formato

- [ ] Todas as tabelas markdown renderizam corretamente com colunas consistentes
- [ ] Nenhum qualificador vago: "significativo", "bom", "ruim", "adequado", "bastante", "relativamente"
- [ ] Números de porcentagem e valores monetários têm unidades explícitas
- [ ] O relatório não excede 2.500 palavras no corpo principal (metodologia e dados brutos podem ser apêndice)

---

## Escala de Pontuação de Qualidade

O Revisor pontua o relatório antes da aprovação final:

| Critério | Peso | Score (0-3) |
|----------|------|-------------|
| Estrutura e completude | 1x | 0=ausente, 1=parcial, 2=presente, 3=excelente |
| Precisão métrica | 1.5x | 0=erros críticos, 1=imprecisões, 2=correto, 3=rigoroso |
| Qualidade dos insights | 1.5x | 0=superficial, 1=descritivo, 2=interpretativo, 3=estratégico |
| Qualidade das recomendações | 2x | 0=ausente, 1=genérico, 2=acionável, 3=preciso e priorizado |
| Integridade analítica | 1x | 0=falhas graves, 1=imprecisões, 2=sólido, 3=impecável |

**Score mínimo para aprovação**: 80% do máximo possível (≥ 24 de 30 pontos ponderados)

**Score abaixo de 80%**: Retornar ao agente responsável com feedback específico e lista de falhas.

---

## Thresholds de Rejeição Automática (Veto Conditions)

O revisor DEVE rejeitar o relatório automaticamente se qualquer uma das seguintes condições for verdadeira:

1. **Dados sem comparação**: qualquer tabela de métricas sem pelo menos uma coluna comparativa
2. **Recomendações sem dados de suporte**: qualquer recomendação que não cita a métrica ou insight que a originou
3. **Correlação apresentada como causalidade**: uso de "causou", "resultou em", "levou a" sem evidência de experimento controlado
4. **Qualificadores vagos**: presença de "significativo", "bom desempenho", "razoável", "relativamente alto" sem dado numérico
5. **Sugestão de imitar concorrente**: qualquer recomendação que propõe replicar o que um concorrente faz sem articular diferenciação
6. **ROAS sem cruzamento**: relatório de tráfego pago que reporta ROAS apenas da plataforma sem cruzar com GA4

---

## Benchmarks de Referência por Canal

### Social Media

| Métrica | Abaixo da Média | Médio | Bom | Excelente |
|---------|----------------|-------|-----|-----------|
| ER Instagram (by Reach, 10K-100K) | <1.5% | 1.5-3% | 3-6% | >6% |
| ER LinkedIn (by Reach) | <2% | 2-4% | 4-7% | >7% |
| Save Rate Instagram | <0.5% | 0.5-1.5% | 1.5-3% | >3% |
| Follower Growth Rate (mensal) | <0.3% | 0.3-0.8% | 0.8-2% | >2% |

### Web (GA4)

| Métrica | Abaixo | Médio | Bom | Excelente |
|---------|--------|-------|-----|-----------|
| Engagement Rate | <40% | 40-55% | 55-70% | >70% |
| Avg. Engagement Time (sessões) | <45s | 45s-2min | 2-4min | >4min |
| Conversion Rate (leads B2B) | <1% | 1-3% | 3-5% | >5% |

### SEO (GSC)

| Métrica | Abaixo | Médio | Bom | Excelente |
|---------|--------|-------|-----|-----------|
| CTR Orgânico (posição #1) | <15% | 15-22% | 22-28% | >28% |
| CTR Orgânico (posição #3-5) | <3% | 3-6% | 6-10% | >10% |

### Tráfego Pago

| Métrica | Abaixo | Médio | Bom | Excelente |
|---------|--------|-------|-----|-----------|
| ROAS E-commerce | <2x | 2-3x | 3-5x | >5x |
| CTR Google Search | <2% | 2-5% | 5-10% | >10% |
| Quality Score Google | <4 | 5-6 | 7-8 | 9-10 |
| CTR Meta Feed | <0.5% | 0.5-1% | 1-2.5% | >2.5% |
