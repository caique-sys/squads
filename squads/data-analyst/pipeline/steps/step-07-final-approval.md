---
step: "07"
name: "Aprovação Final"
type: checkpoint
---

# 🛑 Checkpoint: Aprovação Final

## Para o Pipeline Runner

Exibir o relatório final ao usuário para aprovação antes de concluir o pipeline.

---

## Para o Usuário

✅ **O Data Intelligence Hub concluiu a análise.**

**Renata Revisão aprovou o relatório** com score de qualidade acima de 80%.

O relatório final está em `output/analysis-report.md`. Por favor, revise e confirme:

1. **O relatório responde à sua pergunta de negócio original?**
2. **As recomendações estão alinhadas com sua realidade (recursos, prioridades, timing)?**
3. **Há algum dado ou contexto importante que deve ser adicionado ou corrigido?**

Responda:
- **"Aprovado"** — relatório está pronto para uso
- **"Ajustar: [descreva o que mudar]"** — indicar exatamente o que precisa ser ajustado

---

## Ação do Pipeline Runner

Se aprovado:
1. Salvar versão final em `output/final-report.md` (cópia de `analysis-report.md`)
2. Atualizar `_memory/memories.md` com aprendizados desta análise:
   - Quais fontes de dados estavam disponíveis
   - Principais padrões identificados
   - Recomendações que foram priorizadas e por quê
3. Informar ao usuário que o relatório está completo

Se ajuste necessário:
1. Implementar os ajustes solicitados
2. Retornar ao Step 06 para revisão final de qualidade
