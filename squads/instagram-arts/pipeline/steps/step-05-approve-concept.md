---
step: "05"
name: "Aprovação do Conceito"
type: checkpoint
depends_on: step-04
---

# 🛑 Checkpoint: Aprovação do Conceito Visual e Copy

## Para o Pipeline Runner

Apresentar o conceito criado pela Sofia Estratégia ao usuário para aprovação antes de criar a arte.

## Apresentação ao Usuário

Ler o `output/art-concept.md` e apresentar no seguinte formato:

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
💡 Sofia criou o conceito da arte
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎨 Formato: [formato visual]

📋 Hierarquia da Imagem:
   HERO: [texto hero]
   Secundário: [texto secundário]
   Suporte: [itens de suporte, se houver]
   Rodapé: [fonte + @goodyseo]

🎨 Paleta: [background + accent + texto]

📝 Primeiras linhas da legenda:
   [primeiros 125 chars do hook]...

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
O conceito está bom ou quer ajustes?
(Aprovar / Descreva os ajustes)
```

## Ação do Pipeline Runner

- Se **aprovado**: avançar para o Step 06 (Artur Arte — Criação da Arte)
- Se **ajustes solicitados**: passar o feedback para a Sofia Estratégia revisar o art-concept.md e reapresentar

Máximo 2 ciclos de revisão. Após 2 ciclos sem aprovação, apresentar ao usuário para decisão manual.
