---
step: "03"
name: "Revisão dos Dados Coletados"
type: checkpoint
---

# 🛑 Checkpoint: Revisão dos Dados Coletados

## Para o Pipeline Runner

Mostrar ao usuário o resultado da coleta da Cláudia Coleta e confirmar se há
dados adicionais que o usuário queira incluir antes de continuar a análise.

---

## Para o Usuário

✅ **Cláudia Coleta terminou a pesquisa de benchmarks e dados competitivos.**

O que foi coletado está em `output/collected-data.md`. Leia o resultado e confirme:

1. **Os benchmarks coletados fazem sentido para seu contexto?**
   Se algum benchmark parecer inadequado para o seu setor ou porte, diga agora.

2. **Você quer incluir dados adicionais antes da análise começar?**
   Se tiver exportações de GA4, planilhas do Meta Ads, ou qualquer dado que queira
   que o Murilo analise, cole aqui agora. Caso contrário, continue.

3. **Há competidores específicos que não foram incluídos e você quer comparar?**

---

## Ação do Pipeline Runner

1. Exibir o conteúdo de `output/collected-data.md` ao usuário
2. Receber qualquer dado adicional fornecido pelo usuário
3. Atualizar `output/analysis-focus.md` com quaisquer dados adicionais
4. Avançar para Step 04 (Murilo Métricas — Análise)
