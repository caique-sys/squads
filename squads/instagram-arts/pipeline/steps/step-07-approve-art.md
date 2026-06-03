---
step: "07"
name: "Aprovação da Arte"
type: checkpoint
depends_on: step-06
---

# 🛑 Checkpoint: Aprovação da Arte

## Para o Pipeline Runner

Apresentar a arte renderizada ao usuário para aprovação visual antes de publicar.

## Apresentação ao Usuário

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🎨 Artur criou a arte!
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🖼️ Arte renderizada: output/art/art.png

Verifique:
✓ O hero comunica a mensagem em 3 segundos?
✓ A hierarquia visual está clara?
✓ O @goodyseo está visível no rodapé?
✓ O design é on-brand e impactante?

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
A arte está aprovada ou quer ajustes?
(Aprovar / Descreva os ajustes)
```

## Ação do Pipeline Runner

- Se **aprovada**: avançar para o Step 08 (Vera Veredito — Revisão de Qualidade)
- Se **ajustes solicitados**: passar o feedback para o Artur Arte revisar o HTML e rerenderizar

Máximo 2 ciclos de correção. Após 2 ciclos sem aprovação, apresentar ao usuário para decisão manual.
