---
task: "Create Art HTML"
order: 1
input:
  - art_concept: output/art-concept.md (conceito completo + copy + paleta)
output:
  - art_html: output/art/art.html (arquivo HTML da arte 1080×1080px ou 1080×1350px)
---

# Create Art HTML

Cria o arquivo HTML auto-suficiente da arte de imagem única, implementando exatamente o conceito definido no art-concept.md. A arte é um arquivo HTML de 1080×1080px (ou 1080×1350px) que será renderizado via Playwright.

## Process

1. **Ler o art-concept.md.** Identificar:
   - Formato visual escolhido (Stat Card, Tip Card, Infográfico, Quote Card, Checklist Card)
   - Hierarquia completa (hero, secundário, suporte, rodapé)
   - Paleta de cores (background, hero color, texto secundário, rodapé)
   - Copy exato de cada camada

2. **Definir o tamanho da arte:**
   - Usar **1080×1080px** como padrão (quadrado 1:1, melhor para grid)
   - Usar **1080×1350px** (4:5) se o conceito precisar de mais espaço vertical (ex: Checklist com 6 itens, Infográfico complexo)

3. **Criar o HTML com base no formato:**

   **Estrutura obrigatória para TODOS os formatos:**
   - Import Google Fonts (Inter ou Poppins)
   - Container fixo com o tamanho definido
   - Hierarquia hero → secundário → suporte → rodapé
   - Handle @goodyseo no rodapé

   **Para Stat Card:**
   - Número hero centralizado, fonte 100-160px, cor accent
   - Contexto abaixo em 32-40px
   - Fonte em rodapé com 50% opacity

   **Para Tip Card:**
   - Título em destaque (hero), fonte 56-72px
   - Lista de bullets/passos com ícones em 28-36px
   - Espaçamento generoso entre itens (line-height 1.8+)

   **Para Infográfico:**
   - Dado principal em destaque (hero)
   - Elementos visuais SVG inline para relações entre dados (barras, setas, ícones simples)
   - Hierarquia clara de leitura top-down

   **Para Quote Card:**
   - Aspas decorativas grandes (SVG ou caractere Unicode, 80px+)
   - Citação em fonte grande e bem espaçada (48-64px)
   - Fonte/autor em rodapé

   **Para Checklist Card:**
   - Título no topo (hero)
   - Checkboxes visuais (□ ou ○) em 28-32px com texto ao lado
   - Espaçamento consistente entre itens

4. **Verificar a hierarquia antes de renderizar.** O elemento hero é o maior e mais contrastante? O olho sabe por onde começar?

5. **Salvar em `output/art/art.html`.**

## HTML Template Structure

```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=1080">
  <title>Arte — GoodySEO</title>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;700;900&display=swap');

    * { box-sizing: border-box; margin: 0; padding: 0; }

    :root {
      --bg: #0F172A;          /* Background */
      --accent: #FF6B6B;      /* Hero color */
      --text-primary: #FFFFFF;
      --text-muted: rgba(255,255,255,0.5);
      --font: 'Inter', sans-serif;
    }

    body {
      width: 1080px;
      height: 1080px; /* ou 1350px conforme o formato */
      overflow: hidden;
      font-family: var(--font);
      background: var(--bg);
      color: var(--text-primary);
    }

    .art {
      width: 1080px;
      height: 1080px; /* ou 1350px */
      padding: 72px 80px;
      display: flex;
      flex-direction: column;
      justify-content: center;
      align-items: center;
      position: relative;
      text-align: center;
      overflow: hidden;
    }

    /* Estilos específicos do formato aqui */
  </style>
</head>
<body>
  <div class="art">
    <!-- Conteúdo da arte aqui -->
  </div>
</body>
</html>
```

## Critical Rules

1. **NUNCA** usar JavaScript de qualquer tipo
2. **NUNCA** referenciar imagens externas (apenas Google Fonts via @import é permitido)
3. **NUNCA** usar CSS frameworks externos (Bootstrap, Tailwind)
4. **SEMPRE** usar container fixo (não responsivo)
5. **SEMPRE** ter overflow: hidden no body
6. **SEMPRE** incluir @goodyseo no rodapé da arte
7. **SEMPRE** verificar que o hero é o elemento visualmente dominante
8. **Fonte mínima:** 28px para corpo, 64px para hero

## Quality Criteria

- [ ] HTML criado com tamanho correto (1080×1080 ou 1080×1350)
- [ ] Formato visual implementa exatamente o conceito do art-concept.md
- [ ] Hero é o elemento visualmente dominante (maior + mais contrastante)
- [ ] Hierarquia 3 camadas visível: hero → secundário → rodapé
- [ ] @goodyseo presente no rodapé
- [ ] Nenhum JavaScript presente
- [ ] Contraste hero ≥ 4.5:1 com o background
- [ ] Nenhum texto ultrapassa os limites do container

## Veto Conditions

Rejeitar e corrigir se:
1. JavaScript encontrado no HTML
2. @goodyseo ausente do rodapé
3. Hero não é o elemento visualmente dominante
4. Texto ultrapassando os limites do container
5. Contraste abaixo de 4.5:1 entre texto e fundo
