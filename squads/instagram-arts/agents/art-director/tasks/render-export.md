---
task: "Render and Export"
order: 2
input:
  - art_html: output/art/art.html (arquivo HTML da arte)
output:
  - art_png: output/art/art.png (imagem PNG renderizada)
  - render_status: Confirmação visual de que a arte está pronta para publicação
---

# Render and Export

Renderiza o HTML da arte como imagem PNG via skill image-creator, verifica visualmente a qualidade, e confirma que está pronta para publicação.

## Process

1. **Renderizar o HTML como PNG.** Usar a skill image-creator para renderizar `output/art/art.html` como `output/art/art.png`.

2. **Verificar a renderização visualmente.** Após renderizar, verificar:
   - O hero é o elemento visualmente dominante? (maior, mais contrastante)
   - A hierarquia visual está clara? (hero → secundário → rodapé)
   - Nenhum texto está cortado ou saindo do container?
   - O contraste está adequado para leitura?
   - O handle @goodyseo está visível no rodapé?
   - A composição geral é impactante em 3 segundos de olhar?

3. **Corrigir se necessário.** Se alguma verificação falhar:
   - Voltar ao HTML e corrigir o problema específico
   - Rerenderizar e reverificar
   - Máximo 2 iterações de correção

4. **Confirmar que a arte está pronta.** Apresentar a imagem renderizada ao Pipeline Runner com status de verificação.

## Quality Criteria

- [ ] art.png renderizado com sucesso (sem erro da skill)
- [ ] Imagem verificada visualmente — hero é dominante
- [ ] Hierarquia legível: hero → secundário → rodapé
- [ ] Nenhum texto cortado ou em overflow
- [ ] @goodyseo visível no rodapé
- [ ] Arte comunica a mensagem principal em menos de 3 segundos

## Veto Conditions

Rejeitar e corrigir HTML se:
1. Texto cortado ou em overflow no PNG renderizado
2. Hero não é visualmente dominante na imagem
3. @goodyseo ausente ou ilegível
4. Contraste visualmente insuficiente (texto difícil de ler)
