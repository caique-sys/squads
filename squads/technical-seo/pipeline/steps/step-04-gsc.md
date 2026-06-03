---
step: "04"
name: "Análise do Google Search Console"
type: agent
agent: gsc-analyst
outputFile: squads/technical-seo/output/gsc-analysis.md
---

# Step 04: Análise do Google Search Console

## Para o Pipeline Runner

Ativar a **Giovana GSC** (📈) para analisar os dados do Search Console fornecidos pelo
usuário — indexação, performance, CTR e Core Web Vitals. Depende apenas do Step 01, então
pode rodar **em paralelo** com os Steps 02/03.

Executar a task: `agents/gsc-analyst/tasks/analyze-gsc.md`.

## Inputs

- Exportações CSV do GSC (Performance, Cobertura/Indexação, Melhorias, Core Web Vitals)
  do `intake-brief.md`. Se ausentes, solicitar ao usuário ou marcar a seção como "sem dados".

## Procedimento (resumo — detalhe na task)

1. **Cobertura de indexação:** válidas vs. excluídas vs. com erro; padrões de exclusão não intencional.
2. **Performance:** queries com >500 impressões e CTR <3% (oportunidade de título/meta);
   queries em posição 8–15 (push para top 5); quedas súbitas (algoritmo/canibalização).
3. **Core Web Vitals:** páginas "Ruim" em LCP/INP/CLS → escalar para o Felipe Fix; mobile vs. desktop.
4. **Correlacionar** sinais (queda de cliques + alta de impressões = CTR; queda de ambos = ranking).

## Output esperado

`output/gsc-analysis.md` — indexação, oportunidades de CTR, queries de push, e issues de CWV
priorizadas. Sempre comparando períodos equivalentes (evitar sazonalidade) e sem alarmar com
1–2 dias de dados.

Quando os Steps 03 e 04 concluírem, avançar para o Step 05 (Priorização).
