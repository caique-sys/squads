---
step: "03"
name: "Seleção de Insight"
type: checkpoint
depends_on: step-02
outputFile: output/selected-insight.yaml
---

# 🛑 Checkpoint: Seleção de Insight

## Para o Pipeline Runner

Apresentar os insights ranqueados pela Ângela Ângulo e solicitar ao usuário que escolha qual virar arte. Registrar a escolha e eventuais ajustes em selected-insight.yaml.

## Apresentação ao Usuário

Ler o `output/ranked-insights.yaml` e apresentar no seguinte formato:

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🔍 Ângela encontrou [N] insights sobre "[tema]"
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

#1 (Score: X) — [Título do insight]
📌 Âncora visual: [visual_anchor]
📰 Fonte: [source] · [date]
💡 Por que vai engajar: [why_shareable]

#2 (Score: X) — [Título do insight]
📌 Âncora visual: [visual_anchor]
📰 Fonte: [source] · [date]
💡 Por que vai engajar: [why_shareable]

[... continuar para todos os insights]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Qual insight você quer transformar em arte?
Digite o número (1-[N]) e adicione ajustes se quiser.
```

## Ação do Pipeline Runner

1. Receber o número escolhido e eventuais ajustes do usuário
2. Salvar em `output/selected-insight.yaml`:

```yaml
selected_rank: [número escolhido]
title: "[título do insight]"
visual_anchor: "[âncora visual]"
source: "[fonte]"
url: "[url]"
date: "[data]"
summary: "[resumo]"
user_adjustments: "[ajustes ou observações do usuário, ou 'nenhum']"
```

3. Avançar para o Step 04 (Sofia Estratégia — Conceito Visual e Copy)
