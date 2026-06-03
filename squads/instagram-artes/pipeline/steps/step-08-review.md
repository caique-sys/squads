---
step: "08"
name: "Revisão de Qualidade"
type: agent
agent: reviewer
optional: true
tasks:
  - score-content
depends_on: step-07
---

# Step 08: Vera Veredito — Revisão de Qualidade

## Para o Pipeline Runner

Executar a task da Vera Veredito em modo inline. Ela avalia copy + visual + legenda como conjunto e entrega nota ponderada com recomendação de publicação.

Este step é opcional — se o usuário quiser pular, avançar direto para o Step 09.

## Inputs para este Step

- `output/art-concept.md` → copy da imagem e legenda completa
- `output/art/art.png` → imagem renderizada para avaliação visual

## Expected Outputs

- `output/review-report.md` → nota por critério + nota ponderada + status + feedback

## Execution Mode

- **Modo:** Inline

## Quality Gate

Verificar o resultado da Vera Veredito:
- [ ] review-report.md existe com todos os 8 critérios avaliados
- [ ] Status claro: APROVADO ou REJEITADO
- [ ] Se REJEITADO: feedback com caminho para aprovação presente

Se status REJEITADO:
- Apresentar o feedback ao usuário e perguntar: prosseguir para revisão ou publicar assim mesmo?
- Se revisar: redirecionar para o step correspondente (step-04 para copy, step-06 para visual)
- Se publicar assim mesmo: avançar para step-09

## Nota Especial

A Vera avalia a arte com o 3-second test como critério prioritário (peso 1.5×). Uma arte que não comunica a mensagem principal em 3 segundos é rejeitada independente de outros critérios.
