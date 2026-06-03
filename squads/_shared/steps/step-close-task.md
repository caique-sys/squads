---
step: "close-task"
name: "Fechar Task no ClickUp"
type: agent
agent: pm
squad_integration: project-management
description: >
  Step final obrigatório de todos os squads. Marca a task do ClickUp como
  concluída e registra o resumo da entrega como comentário.
---

# Step Final: Fechar Task no ClickUp

## Para o Pipeline Runner

Este é o último step de qualquer pipeline. Após a entrega ser concluída e aprovada,
este step notifica o squad de project-management fechando a task no ClickUp.

**Este step é obrigatório.** Nenhum pipeline está concluído sem ele.

## Inputs Necessários

Recuperar o `task_id` do ClickUp do arquivo `output/intake-brief.md`.

Se o arquivo não contiver o task_id, ou se não existir, perguntar ao usuário:

> 📋 Para fechar esta tarefa no ClickUp, preciso do **ID da task**.
> Você pode encontrar o ID na URL da task: `app.clickup.com/t/[ID]`
> Qual é o ID? (Ex: `86ag7kzcf` — se não houver task, digite `skip`)

Se o usuário digitar `skip`, registrar a entrega somente localmente e finalizar.

## Ações do Pipeline Runner

### 1. Buscar a task (se task_id disponível)

Usar `mcp__claude_ai_ClickUp__clickup_get_task` com o task_id para confirmar
que a task existe e está no workspace correto.

### 2. Adicionar comentário de entrega

Usar `mcp__claude_ai_ClickUp__clickup_create_task_comment` com o task_id e o
seguinte template de comentário:

```
✅ Entrega concluída pelo squad [NOME DO SQUAD]

**Resumo da entrega:**
[Descrever em 2-4 linhas o que foi produzido/entregue]

**Artefatos gerados:**
[Listar os principais outputs: arquivos, links, URLs, etc.]

**Data de conclusão:** [YYYY-MM-DD]
**Squad:** [nome do squad]
```

### 3. Marcar como concluída

Usar `mcp__claude_ai_ClickUp__clickup_update_task` com:
- `task_id`: o ID da task
- `status`: `"complete"`

### 4. Confirmar ao usuário

Exibir mensagem de confirmação:

```
✅ Task [NOME DA TASK] fechada no ClickUp!
🔗 https://app.clickup.com/t/[task_id]

Pipeline encerrado com sucesso.
```

## Tratamento de Erros

- Se a task não for encontrada: informar ao usuário e finalizar sem erro
- Se o status já for `complete`: apenas registrar o comentário e informar
- Se o MCP ClickUp não estiver disponível: salvar o registro em `output/clickup-pending.md`
  para fechamento manual posterior

## Formato de Fallback (output/clickup-pending.md)

```markdown
# ClickUp — Fechamento Pendente

**Task ID:** [task_id ou "desconhecido"]
**Pipeline:** [nome do squad]
**Data:** YYYY-MM-DD
**Status:** Pendente de fechamento manual

## Entrega
[resumo da entrega]
```
