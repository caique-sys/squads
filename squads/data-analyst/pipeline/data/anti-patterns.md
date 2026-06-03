# Anti-Patterns — Data Intelligence Hub

## Erros que Destroem a Credibilidade de uma Análise de Dados

---

## Nunca Fazer

### 1. Dados sem contexto comparativo
**Erro:** Reportar "Tivemos 45.000 impressões este mês."
**Por quê é crítico:** Um número sem comparação não tem significado. O leitor não sabe se é alto, baixo, ou normal.
**Correto:** "45.000 impressões — alta de 12,3% vs. mês anterior e 8,7% acima do nosso benchmark histórico de 30 dias."

### 2. Correlação apresentada como causalidade
**Erro:** "O aumento no número de posts causou o crescimento de 20% no alcance."
**Por quê é crítico:** Dois eventos simultâneos não são prova de causalidade. Outros fatores (sazonalidade, algorithm change, conteúdo viral) podem explicar o mesmo resultado.
**Correto:** "O crescimento de 20% no alcance coincidiu com o aumento na frequência de publicação — há correlação positiva (r=0.72), mas a causalidade não foi isolada. Teste controlado recomendado."

### 3. Qualificadores vagos sem dados
**Erro:** "O site teve um desempenho significativamente melhor este mês."
**Por quê é crítico:** "Significativamente" não comunica nada sem a cifra por trás.
**Correto:** "A taxa de engajamento subiu de 48,2% para 61,7% — alta de 28,0% — o maior salto em 6 meses."

### 4. Otimizar métricas de vaidade sem conexão com negócio
**Erro:** Recomendar "continuar crescendo seguidores" porque o número de seguidores subiu 500 no mês.
**Por quê é crítico:** Seguidores sem conversão não geram receita. A métrica certa é o que os seguidores fazem.
**Correto:** Avaliar a taxa de conversão de social para site, o custo de aquisição via social, e o LTV dos leads originados via social.

### 5. ROAS de plataforma sem cruzamento com GA4
**Erro:** "Nossa campanha teve ROAS de 8x no Meta Ads."
**Por quê é crítico:** O Meta Ads usa janela de 7-day click + 1-day view por padrão, que infla sistematicamente as conversões vs. last-click GA4.
**Correto:** "Meta Ads reporta ROAS de 8x. GA4 last-click atribui ROAS de 3,2x para o mesmo período — gap de atribuição de 150%. Usando ROAS blended de 4,8x como referência conservadora."

### 6. Ignorar segmentação e reportar apenas agregados
**Erro:** "A taxa de engajamento do site foi de 58%."
**Por quê é crítico:** Agregados escondem sinais acionáveis. Mobile pode estar em 40% enquanto desktop em 75%.
**Correto:** Sempre segmentar por device, canal de aquisição, e geografia antes de apresentar qualquer conclusão.

### 7. Recomendar imitar o concorrente sem diferenciar
**Erro:** "O Concorrente X posta 10x por semana — devemos fazer o mesmo."
**Por quê é crítico:** Imitação sem diferenciação gera conteúdo redundante que compete pelo mesmo espaço sem vantagem.
**Correto:** "O Concorrente X posta 10x/semana mas com ER médio de 1,8% — abaixo do nosso ER de 3,2% com 5 posts. A diferenciação está na qualidade, não no volume. Oportunidade: aumentar qualidade e manter frequência atual."

### 8. Outliers ignorados ou excluídos silenciosamente
**Erro:** Calcular a média de ER do mês sem mencionar que um post viral com 150K de alcance distorce o número.
**Por quê é crítico:** Outliers podem ser os dados mais importantes (evento replicável ou erro de rastreamento).
**Correto:** Identificar, documentar e classificar todo outlier: erro de dados, evento externo, conteúdo viral, ou mudança estrutural. Calcular médias com e sem o outlier.

### 9. Análise estática sem cadência de monitoramento
**Erro:** Entregar uma análise competitiva sem definir quando será atualizada.
**Por quê é crítico:** O mercado muda. Uma análise de 90 dias atrás sobre keywords competitivas é obsoleta.
**Correto:** Toda análise deve incluir: frequência de revisão recomendada + métricas a monitorar continuamente + thresholds que disparam revisão antecipada.

### 10. Não documentar limitações metodológicas
**Erro:** Apresentar análise de conversão sem mencionar que 30% do tráfego é "Direct" (provável atribuição perdida/dark social).
**Por quê é crítico:** Decisões tomadas com dados incompletos têm risco não comunicado.
**Correto:** A seção de metodologia SEMPRE documenta: amostras pequeñas, dados ausentes, janelas de atribuição, exclusões, e inconsistências entre fontes.

---

## Sempre Fazer

### 1. Contextualizar toda métrica com comparação dupla
Sempre comparar contra: (a) período anterior E (b) benchmark do setor ou meta interna. Uma métrica sem dois pontos de referência é incompleta.

### 2. Terminar todo insight com "isso significa que..."
O valor do analista não está nos dados — está na interpretação. Todo insight deve responder "then what?" com uma implicação de negócio explícita.

### 3. Atribuir nível de confiança a toda recomendação
As recomendações têm pesos diferentes. Uma baseada em 3 meses de dados consistentes é diferente de uma baseada em uma semana. O tomador de decisão precisa saber.

### 4. Priorizar recomendações explicitamente
Nunca entregar uma lista de 5 recomendações sem ordem de prioridade. A hierarquia respeita o tempo e os recursos do cliente.

### 5. Documentar o que não foi encontrado (Gaps)
Dados ausentes são tão informativos quanto dados presentes. "Não temos dados de conversão atribuída a redes sociais porque UTMs não estão configurados" é um insight acionável.

---

## Vocabulário a Evitar (Sinaliza Análise de Baixa Qualidade)

| Frase Amadora | Substituta Profissional |
|---------------|------------------------|
| "melhorou bastante" | "subiu X% vs. período anterior" |
| "crescimento significativo" | "crescimento de X% acima do benchmark de Y%" |
| "bom engajamento" | "ER de X%, acima do benchmark de setor de Y%" |
| "o site está indo bem" | "a taxa de engajamento está em X%, Y pontos acima da meta de Z%" |
| "o concorrente está forte" | "o Concorrente X cresceu X% em SOV orgânico e captura X% mais de cliques em nossas keywords-alvo" |
| "dados preliminares sugerem" | "dado único de um período; Confiança: Baixa — validar no próximo ciclo" |
| "houve um aumento" | "subiu X%" |
| "talvez seja" | "Hipótese: [afirmação] — validação requer [dado/teste]" |
