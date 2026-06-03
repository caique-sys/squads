---
step: "06"
name: "Criação da Arte"
type: agent
agent: art-director
tasks:
  - create-art
  - render-export
depends_on: step-05
---

# Step 06: Artur Arte — Criação da Arte HTML e Renderização

## Para o Pipeline Runner

Executar as duas tasks do Artur Arte em sequência:

1. **create-art**: Cria o arquivo HTML da arte de imagem única (1080×1080 ou 1080×1350px) implementando exatamente o conceito aprovado
2. **render-export**: Renderiza o HTML como PNG via skill image-creator, verifica visualmente, e confirma que está pronta

## Inputs para este Step

- `output/art-concept.md` → conceito completo (formato, hierarquia, copy, paleta)

## Expected Outputs

- `output/art/art.html` → arquivo HTML da arte
- `output/art/art.png` → imagem PNG renderizada e verificada

## Execution Mode

- **Modo:** Inline
- **Skills permitidas:** image-creator (para renderizar), image-fetcher (se necessário)

## Quality Gate

Antes de avançar para o Step 07, verificar:
- [ ] art.html existe com o tamanho correto (1080×1080 ou 1080×1350)
- [ ] art.png existe (renderização bem-sucedida)
- [ ] @goodyseo está visível no rodapé da imagem
- [ ] Hero é o elemento visualmente dominante
- [ ] Nenhum JavaScript presente no HTML

Se qualquer verificação falhar, o Artur Arte deve corrigir antes de avançar.

## Nota sobre Logo

Se necessário incluir a logo GoodySEO na arte:
- Usar arquivo: `<caminho-para-o-logo-da-sua-marca>/logo.png`
- Copiar para `output/art/logo-branco.png` antes de referenciar no HTML
- Referenciar com caminho relativo no HTML
