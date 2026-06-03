---
step: "04"
name: "Conceito Visual e Copy"
type: agent
agent: strategist
tasks:
  - create-concept
depends_on: step-03
---

# Step 04: Sofia Estratégia — Conceito Visual e Copy

## Para o Pipeline Runner

Executar a task da Sofia Estratégia em modo inline. Ela vai criar o conceito completo da arte: formato visual, hierarquia de informação, copy de cada camada da imagem, e legenda completa com hashtags.

## Inputs para este Step

- `output/selected-insight.yaml` → insight escolhido e eventuais ajustes do usuário
- `_opensquad/_memory/company.md` → contexto e tom de voz da GoodySEO

## Expected Outputs

- `output/art-concept.md` → conceito completo (formato, hierarquia, copy da imagem, legenda, hashtags)

## Execution Mode

- **Modo:** Inline
- **Skills permitidas:** web_search (para verificar dados adicionais se necessário)

## Quality Gate

Antes de avançar para o Step 05, verificar:
- [ ] art-concept.md existe com formato visual escolhido e justificado
- [ ] Hierarquia visual tem pelo menos 3 camadas (hero, secundário, rodapé)
- [ ] Hero tem máximo 10 palavras
- [ ] Legenda tem hook nos primeiros 125 chars + corpo + CTA
- [ ] Hashtags entre 8-12

Se qualquer verificação falhar, solicitar que Sofia Estratégia revise o item específico.
