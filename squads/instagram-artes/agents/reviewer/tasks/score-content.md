---
task: "Score Content"
order: 1
input:
  - art_concept: output/art-concept.md (conceito + copy + legenda)
  - art_png: output/art/art.png (imagem renderizada)
output:
  - review_report: output/review-report.md (nota, feedback detalhado e recomendação)
---

# Score Content

Avalia a qualidade da arte e da legenda com base nos critérios ponderados do squad instagram-artes. Entrega nota final, feedback por critério, e recomendação de aprovação ou rejeição.

## Process

1. **Aplicar o 3-Second Test (C1 — peso 1.5×).** Simular olhar para a imagem por 3 segundos sem focar. Qual é a mensagem que ficou? A mensagem central é a que foi planejada no conceito? Se não: REJEIÇÃO DIRETA.

2. **Verificar Data Integrity (C2).** Toda afirmação factual na imagem tem dado específico e fonte identificável? Se não: REJEIÇÃO DIRETA.

3. **Verificar Brand Voice (C3).** O copy da imagem e da legenda soa como GoodySEO? Direto, confiante, com autoridade técnica e sem buzzwords vazios?

4. **Avaliar Caption Quality (C4).** A legenda amplia o que está na imagem ou apenas repete? Os primeiros 125 chars funcionam como hook standalone? O corpo adiciona contexto real?

5. **Avaliar CTA Specificity (C5).** O CTA é específico e conectado ao tema? Evita fórmulas genéricas?

6. **Verificar Hierarquia Visual (V1 — peso 1.5×).** As 3 camadas (hero → secundário → rodapé) estão visualmente distintas e claras? O olho sabe por onde começar?

7. **Verificar Contraste e Legibilidade (V2).** Todo o texto é legível com contraste adequado? Nenhum elemento está cortado?

8. **Verificar Identidade Visual / Branding (V3).** O handle @goodyseo está presente e legível? A paleta é coesa e on-brand?

9. **Calcular a nota ponderada.** Nota de 0-10 por critério, aplicar pesos, calcular média.

10. **Salvar em output/review-report.md.**

## Output Format

```markdown
# Review Report — [Título do Insight]

## Resultado
**Status:** APROVADO | REJEITADO
**Nota Ponderada:** X.X / 10.0
**Nota mínima para aprovação:** 7.0

## Avaliação por Critério

### Copy
| Critério | Nota | Peso | Notas |
|----------|------|------|-------|
| C1: 3-Second Test | X | 1.5× | [observação] |
| C2: Data Integrity | X | 1.0× | [observação] |
| C3: Brand Voice | X | 1.0× | [observação] |
| C4: Caption Quality | X | 1.0× | [observação] |
| C5: CTA Specificity | X | 1.0× | [observação] |

### Visual
| Critério | Nota | Peso | Notas |
|----------|------|------|-------|
| V1: Hierarquia Visual | X | 1.5× | [observação] |
| V2: Contraste e Legibilidade | X | 1.0× | [observação] |
| V3: Identidade Visual | X | 1.0× | [observação] |

## Strength
[O que está funcionando especialmente bem — reforçar para as próximas execuções]

## Feedback de Melhoria
[Se REJEITADO: lista específica do que corrigir, onde, e como]
[Se APROVADO: sugestões opcionais de refinamento]
```

## Quality Criteria

- [ ] Todos os 8 critérios avaliados com nota e observação
- [ ] 3-Second Test aplicado antes de qualquer outro critério
- [ ] Nota ponderada calculada corretamente
- [ ] Status claro: APROVADO ou REJEITADO
- [ ] Feedback de melhoria com caminho claro para aprovação (se rejeitado)
- [ ] Strength identificado

## Veto Conditions para Rejeição Automática

Rejeitar (nota 0 no critério e status REJEITADO) se qualquer um dos seguintes:
1. 3-Second Test falhou — mensagem principal não ficou clara
2. Dado sem fonte identificável na imagem
3. @goodyseo ausente ou ilegível
4. Qualquer critério com nota abaixo de 4.0
