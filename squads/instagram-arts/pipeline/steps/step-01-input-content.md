---
step: "01"
name: "Entrada de Conteúdo"
type: checkpoint
description: O usuário define o tema e o período de pesquisa que será transformado em arte de imagem única.
outputFile: output/research-focus.md
---

# 🛑 Checkpoint: Entrada de Conteúdo

## Para o Pipeline Runner

Este é o checkpoint de entrada do pipeline. Solicitar ao usuário o tema e o período de pesquisa.

## Solicitação ao Usuário

🎯 Vamos criar uma arte para o Instagram.

Qual é o **tema** que você quer explorar hoje?
Pode ser um tema geral (ex: "SEO para pequenas empresas"), uma área específica (ex: "automação com IA", "Google Search Console") ou qualquer assunto relevante para a audiência da GoodySEO.

Qual é o **período de pesquisa**?
Exemplos: "últimas 24 horas", "última semana", "março de 2026".

Esta arte tem uma **task no ClickUp**? (opcional)
Se sim, informe o ID da task para que o pipeline a feche automaticamente ao finalizar.
Exemplos: `86ag7kzcf` — encontrado na URL `app.clickup.com/t/[ID]`
Se não houver task, deixe em branco ou responda `skip`.

## Ação do Pipeline Runner

1. Receber o tema, período e task_id (se fornecido) do usuário
2. Salvar em `output/intake-brief.md` no formato abaixo
3. Avançar para o Step 02 (Pesquisadora — Busca de Insights)

## Formato de Salvamento

```markdown
# Intake Brief

**Topic:** [tema fornecido pelo usuário]
**Time Range:** [período fornecido pelo usuário]
**ClickUp Task ID:** [task_id ou "skip"]
**Date:** YYYY-MM-DD
```
