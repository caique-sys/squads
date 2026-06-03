---
step: "09"
name: "Publicação no Instagram"
type: agent
agent: publisher
tasks:
  - validate-publish
depends_on: step-08
---

# Step 09: Paula Post — Publicação no Instagram

## Para o Pipeline Runner

Executar a task da Paula Post em modo inline. Ela valida as specs técnicas, apresenta preview completo, aguarda confirmação explícita do usuário, e publica a arte no Instagram via Graph API.

## Inputs para este Step

- `output/art/art.png` → imagem PNG da arte (será convertida para JPEG)
- `output/art-concept.md` → legenda completa + hashtags

## Expected Outputs

- `output/art/art.jpg` → imagem JPEG (convertida de PNG para publicação)
- `output/publish-report.md` → resultado com URL do post

## Execution Mode

- **Modo:** Inline
- **Skills:** instagram-publisher

## Notas Técnicas

- Usar `media_type: IMAGE` (não CAROUSEL — este squad publica imagem única)
- Converter PNG para JPEG com sips antes de qualquer upload
- Upload via Cloudinary (cloud: <SEU_CLOUD_NAME>, preset: <SEU_UPLOAD_PRESET>)
- Aguardar status FINISHED do container antes de publicar

## Quality Gate

Após publicação:
- [ ] publish-report.md existe com status PUBLICADO ou FALHOU
- [ ] Se PUBLICADO: URL do post presente no relatório
- [ ] Se FALHOU: erro detalhado e sugestão de correção presentes
