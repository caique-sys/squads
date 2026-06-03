---
task: "Validate and Publish"
order: 1
input:
  - art_png: output/art/art.png (imagem PNG da arte)
  - art_concept: output/art-concept.md (legenda + hashtags)
output:
  - publish_report: output/publish-report.md (resultado da publicação com URL do post)
---

# Validate and Publish

Valida a arte contra as specs da Instagram Graph API, apresenta preview completo ao usuário, aguarda confirmação explícita, publica, e reporta a URL do post publicado.

## Process

1. **Converter PNG para JPEG.** A API do Instagram exige JPEG:
   ```bash
   sips -s format jpeg output/art/art.png --out output/art/art.jpg
   ```

2. **Validar specs técnicas:**
   - Formato: JPEG ✓ (após conversão)
   - Dimensões: 1080×1080 ou 1080×1350 pixels
   - Tamanho do arquivo: < 30MB
   - Caption: verificar se não excede 2.200 chars
   - Hashtags: verificar se estão entre 8-12

3. **Apresentar preview completo ao usuário:**
   ```
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
   📋 Preview para Publicação
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

   🖼️ Imagem: art.jpg ([dimensões] · [tamanho])
   📝 Caption: [primeiras 125 chars]...
   🏷️ Hashtags: [lista de hashtags]
   ✅ Validações: [status de cada spec]

   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
   Confirmar publicação? (sim/não)
   ```

4. **Aguardar confirmação explícita do usuário.** NUNCA publicar sem "sim" explícito.

5. **Fazer upload para Cloudinary.** Usar Cloudinary (cloud: <SEU_CLOUD_NAME>, preset: <SEU_UPLOAD_PRESET>) para hospedar a imagem e obter a URL pública do JPEG.

6. **Publicar via Instagram Graph API:**
   - Endpoint: `POST /{ig-user-id}/media`
   - Parâmetros: `image_url`, `caption`, `media_type: IMAGE`
   - Aguardar o container ser criado (status FINISHED)
   - Publicar com: `POST /{ig-user-id}/media_publish`

7. **Reportar resultado.** Após publicação bem-sucedida:
   - URL do post (`https://www.instagram.com/p/{shortcode}/`)
   - ID do post
   - Horário de publicação

8. **Salvar em output/publish-report.md.**

## Output Format

```markdown
# Publish Report

**Status:** PUBLICADO | FALHOU
**Data/Hora:** YYYY-MM-DD HH:mm
**Post ID:** [id]
**URL:** https://www.instagram.com/p/[shortcode]/

## Specs Validadas
- Formato: JPEG ✓
- Dimensões: [WxH] ✓
- Tamanho: [X]MB ✓
- Caption: [X] chars ✓
- Hashtags: [X] tags ✓

## Detalhes de Falha *(se aplicável)*
[Erro da API + sugestão de correção]
```

## Quality Criteria

- [ ] PNG convertido para JPEG antes de qualquer upload
- [ ] Todas as specs validadas antes do preview
- [ ] Preview apresentado com dimensões, tamanho, e primeiros 125 chars da legenda
- [ ] Confirmação explícita do usuário recebida antes de publicar
- [ ] Cloudinary usado para upload (não imgbb)
- [ ] publish-report.md salvo com URL do post

## Veto Conditions

Rejeitar e não publicar se:
1. Caption excede 2.200 chars — apresentar erro ao usuário
2. Usuário não confirmou explicitamente
3. Arquivo JPEG maior que 30MB
