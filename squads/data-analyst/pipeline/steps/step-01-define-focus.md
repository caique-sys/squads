---
step: "01"
name: "Definição do Foco da Análise"
type: checkpoint
outputFile: squads/data-analyst/output/analysis-focus.md
---

# 🛑 Checkpoint: Definição do Foco da Análise

## Para o Pipeline Runner

Este checkpoint coleta as informações necessárias antes de iniciar a análise.
A Cláudia Coleta (Step 02) e o Murilo Métricas (Step 04) dependem dessas respostas.

---

## Contexto do Squad

**Data Intelligence Hub** é o especialista em análise de dados de marketing digital da **{company_name}**.
Analisa redes sociais, performance de site (GA4/GSC), tráfego pago e competidores para gerar estratégias com acurácia.

---

## Perguntas ao Usuário

**1. Que dados você tem disponíveis para esta análise?**
Selecione todos que se aplicam (responda com os números separados por espaço):
1. Redes sociais (Instagram, LinkedIn, etc.) — dados de posts, alcance, engajamento
2. Google Analytics 4 (GA4) — sessões, conversões, comportamento no site
3. Google Search Console (GSC) — queries, impressões, CTR orgânico
4. Tráfego Pago (Google Ads e/ou Meta Ads) — campanhas, ROAS, CPA, criativos
5. Análise de competidores — URLs de competidores para comparação

**2. Qual é o período da análise?**
Exemplos: "fevereiro de 2026", "últimos 30 dias", "Q1 2026 vs. Q1 2025"

**3. Qual é a principal pergunta de negócio que você quer responder?**
Exemplos:
- "Por que o tráfego orgânico caiu esse mês?"
- "Quais canais estão trazendo os melhores leads?"
- "Estamos perdendo terreno para os concorrentes no Instagram?"
- "As campanhas pagas estão com ROAS acima da meta?"

**4. Você tem dados para colar diretamente aqui?** (opcional)
Cole aqui qualquer exportação de dados que você tenha — tabela do GA4, CSV do Meta Ads,
print de Instagram Insights, etc. Se não tiver, tudo bem — Cláudia Coleta vai buscar
benchmarks públicos e eu analiso com o que você descrever.

**5. Esta análise tem uma task no ClickUp?** (opcional)
Se sim, informe o ID para que o pipeline a feche automaticamente ao finalizar.
Exemplos: `86ag7kzcf` — encontrado na URL `app.clickup.com/t/[ID]`
Se não houver task, deixe em branco ou responda `skip`.

---

## Ação do Pipeline Runner

1. Registrar as respostas do usuário
2. Identificar quais fontes de dados estão disponíveis (da resposta 1)
3. Salvar em `output/intake-brief.md` no formato abaixo
4. Avançar para Step 02 (Cláudia Coleta — Coleta de Dados Públicos)

## Formato de Salvamento

```markdown
# Intake Brief

**Período:** [período fornecido]
**Pergunta Principal:** [pergunta de negócio]
**Data Sources Available:** [lista das fontes selecionadas]
**Data Provided:** [dados colados pelo usuário, se houver — ou "none"]
**ClickUp Task ID:** [task_id ou "skip"]
**Company:** [nome da empresa do company.md]
**Date:** YYYY-MM-DD
```
