# Research Brief — Data Intelligence Hub

## Domínios Cobertos

1. **Social Media Analytics** — Análise de redes sociais (Instagram, LinkedIn, Facebook, TikTok)
2. **Web Performance Analytics** — Google Analytics 4 (GA4) e Google Search Console (GSC)
3. **Paid Traffic Analytics** — Google Ads e Meta Ads (tráfego pago)
4. **Competitor Analysis** — Análise competitiva digital baseada em dados públicos

---

## 1. Social Media Analytics

### Métricas-Chave

- **Engagement Rate** = (Likes + Comments + Saves + Shares) / Reach × 100. Benchmark por tier: 1K-10K seguidores: 3-6%; 10K-100K: 2-4%; 100K+: 1-3%.
- **Reach** = usuários únicos que viram o conteúdo. Diferenciar de impressões (pode contar o mesmo usuário várias vezes).
- **CTR (Click-Through Rate)** = Cliques / Impressões × 100. Benchmark: 1-3% para feed orgânico; 0.5-1.5% para Stories.
- **Follower Growth Rate** = (Novos seguidores / Seguidores iniciais) × 100. Saudável: 0.5-3% mensais.
- **Save Rate** = Saves / Reach × 100. Indicador de conteúdo de alto valor; benchmark: 1-3%.
- **Share Rate** = Shares / Reach × 100. Indicador de virabilidade; benchmark: 0.5-2%.

### Framework de Análise

1. Segmentar por formato (feed, Reels, Stories, carrossel) e comparar performance entre formatos
2. Identificar top 3 e bottom 3 posts por engagement rate no período
3. Cruzar horário de publicação com engagement para identificar melhores janelas
4. Comparar crescimento de seguidores vs. engagement rate (inversão sinaliza problema de qualidade de audiência)
5. Analisar quais temas/pilares geraram mais saves e shares (conteúdo de valor permanente)

### Erros Comuns

- Confundir impressões com alcance e usar impressões para calcular engagement rate
- Avaliar performance de Reels com os mesmos benchmarks de carrosséis (formatos têm benchmarks distintos)
- Ignorar saves/shares e focar só em likes (saves = intenção de uso; shares = distribuição)

---

## 2. Web Performance Analytics (GA4 + GSC)

### Métricas-Chave — GA4

- **Engaged Sessions** = sessões com duração > 10s, OU evento de conversão, OU 2+ visualizações. Benchmark: 50-70% do total de sessões.
- **Engagement Rate** = Engaged Sessions / Total Sessions × 100. Substitui o bounce rate no GA4.
- **Average Engagement Time** = tempo médio de sessões engajadas. Benchmark: 1-3 minutos por sessão.
- **Events per Session** = indica profundidade de interação. Benchmark: 3-7 eventos por sessão.
- **Conversion Rate** = Conversões / Sessões × 100. Varia por setor: e-commerce: 1-4%; B2B leads: 2-5%.

### Métricas-Chave — GSC

- **Total Clicks** = volume total de visitas orgânicas provenientes do Google.
- **Total Impressions** = quantas vezes páginas apareceram em resultados de busca.
- **Average CTR** = Clicks / Impressions × 100. Benchmark por posição: #1: 25-30%; #3: 8-10%; #10: 2-3%.
- **Average Position** = posição média nos resultados. Meta: < 10 para keywords estratégicas.
- **Core Web Vitals (LCP, FID/INP, CLS)** = indicadores de experiência do usuário. LCP < 2.5s; INP < 200ms; CLS < 0.1.

### Framework de Análise

1. Segmentar tráfego por canal (organic, paid, direct, referral, social) e analisar qualidade por canal
2. Identificar páginas com alto tráfego mas baixo engagement (problema de relevância ou UX)
3. No GSC, filtrar queries com alta impressão mas CTR baixo (oportunidade de otimização de title/meta)
4. Cruzar queries GSC com páginas GA4 para identificar gaps de conteúdo
5. Analisar tendência temporal: crescimento ou queda no período vs. período anterior

### Erros Comuns

- Comparar dados GA4 com Universal Analytics sem considerar que as métricas são definidas diferentemente
- Focar só em sessões e ignorar qualidade (engagement rate, conversão)
- Não segmentar por dispositivo (mobile vs. desktop têm comportamentos radicalmente diferentes)

---

## 3. Paid Traffic Analytics (Google Ads + Meta Ads)

### Métricas-Chave

- **ROAS (Return on Ad Spend)** = Receita gerada / Valor investido. Benchmark saudável: ≥ 3x (3:1).
- **CPA (Cost Per Acquisition)** = Investimento / Número de conversões. Deve ser menor que o LTV do cliente.
- **CTR (Click-Through Rate)** = Cliques / Impressões × 100. Google Search: 3-6%; Google Display: 0.2-0.5%; Meta Feed: 0.5-1.5%; Meta Stories: 0.3-0.8%.
- **CPC (Cost Per Click)** = Custo total / Cliques. Varia amplamente por setor e palavras-chave.
- **CPM (Cost Per Mille)** = Custo por 1.000 impressões. Usado para campanhas de awareness.
- **Quality Score (Google Ads)** = 1-10. Mede relevância do anúncio + landing page + CTR esperado. Score ≥ 7 é saudável.
- **Frequency (Meta Ads)** = Número médio de vezes que cada pessoa viu o anúncio. Acima de 3-4x = fadiga de anúncio.

### Framework de Análise

1. Avaliar ROAS por campanha, conjunto de anúncios e criativo individualmente
2. Identificar anúncios com CTR acima da média e CPA abaixo da meta (escalar)
3. Detectar fadiga de anúncio (CTR caindo + Frequency subindo): sinal de renovação criativa necessária
4. Comparar CPA por fonte de conversão (last-click vs. assistida)
5. Analisar Quality Score e identificar termos com score baixo para otimização de relevância

### Erros Comuns

- Otimizar para CTR sem verificar se os cliques estão convertendo (CTR alto + CPA alto = problema de landing page)
- Não separar análise de campanhas de brand vs. campanhas de prospecção (benchmarks são diferentes)
- Ignorar Frequency em Meta Ads e atribuir queda de performance a causas externas

---

## 4. Competitor Analysis

### Métricas-Chave

- **Share of Voice (SOV)** = visibilidade da marca vs. competidores em canais específicos
- **Organic Keyword Coverage** = quantidade e qualidade de keywords ranqueadas (via ferramentas como SEMrush/Ahrefs)
- **Domain Authority / Domain Rating** = indicador de autoridade do site. Comparar com média dos top concorrentes.
- **Engagement Rate Comparativo** = comparar taxa de engajamento médio entre perfis
- **Content Velocity** = frequência de publicação por canal (posts/semana)
- **Paid Traffic Share** = estimativa de investimento em tráfego pago relativo ao setor

### Framework de Análise

1. Mapear 3-5 concorrentes diretos + 2 concorrentes aspiracionais (líderes do setor)
2. Coletar dados públicos: seguidores, engajamento médio, frequência de publicação, temas de conteúdo
3. Analisar gaps: o que os concorrentes fazem bem que não estamos fazendo? O que fazem mal que podemos explorar?
4. Identificar oportunidades de diferenciação: formatos subexplorados, temas descobertos, palavras-chave não disputadas
5. Cruzar análise competitiva com dados próprios para priorizar onde agir primeiro

### Erros Comuns

- Copiar estratégia do concorrente em vez de identificar o gap que ele deixa
- Analisar só os top concorrentes e ignorar newcomers que podem estar crescendo rápido
- Focar em métricas de vaidade (seguidores) em vez de qualidade de engajamento

---

## Fontes e Benchmarks de Referência

- **Social Media Industry Benchmarks 2025** — Rival IQ, Hootsuite, Sprout Social
- **GA4 Metrics Guide** — Google Analytics Help Center
- **Google Ads Benchmarks 2025** — WordStream Industry Reports
- **Meta Ads Benchmarks 2025** — AdEspresso by Hootsuite
- **SEO Benchmarks** — Ahrefs, SEMrush Blog, Moz
