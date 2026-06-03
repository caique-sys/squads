---
task: "Create Visual Concept and Copy"
order: 1
input:
  - selected_insight: output/selected-insight.yaml (insight escolhido pelo usuário)
  - company_context: _opensquad/_memory/company.md
output:
  - art_concept: output/art-concept.md (conceito completo + copy da imagem + legenda)
---

# Create Visual Concept and Copy

Recebe o insight selecionado e cria o conceito completo da arte: formato visual, hierarquia de informação na imagem, copy de cada camada, e legenda completa com hashtags.

## Process

1. **Ler o selected-insight.yaml.** Identificar o insight escolhido, o visual_anchor, e eventuais ajustes do usuário.

2. **Escolher o formato visual.** Selecionar o formato mais adequado ao insight:
   - **Stat Card** → insight é um dado numérico único e surpreendente
   - **Tip Card** → insight é uma lista de práticas ou passos acionáveis
   - **Infográfico** → insight envolve relação entre dois ou mais dados
   - **Quote Card** → insight é uma afirmação poderosa ou contraintuitiva
   - **Checklist Card** → insight é uma lista de verificação ou rotina

3. **Definir a hierarquia visual da imagem.** Para cada formato, definir:
   - **Hero (camada 1):** O elemento principal — dado, título, ou afirmação. Máximo 10 palavras.
   - **Secundário (camada 2):** Contexto, explicação ou subtítulo. Máximo 20 palavras.
   - **Suporte (camada 3, opcional):** Bullet points, dados adicionais, ou passos. Máximo 6 itens ou 15 palavras por item.
   - **Rodapé (camada 4):** Fonte do dado + @goodyseo. Máximo 1 linha.

4. **Escrever o copy completo da imagem.** Cada camada com o texto exato que vai aparecer na arte.

5. **Criar a legenda completa.** A legenda amplifica o que está na imagem — não repete. Estrutura:
   - Hook (primeiras 125 chars): cria urgência ou curiosidade com base no dado visual
   - Corpo: expande o contexto, explica a implicação prática, conta a história por trás do dado
   - CTA: pergunta provocativa ou ação específica relacionada ao tema
   - Hashtags: 8-12 tags mix niche + mid-range + broad

6. **Salvar em output/art-concept.md.**

## Output Format

```markdown
# Conceito da Arte — [Título do Insight]

## Formato Visual
[Stat Card / Tip Card / Infográfico / Quote Card / Checklist Card]

**Justificativa:** [Por que este formato é o melhor para este insight]

## Hierarquia Visual da Imagem

**Hero (camada 1):**
[Texto exato — máximo 10 palavras]

**Secundário (camada 2):**
[Texto exato — máximo 20 palavras]

**Suporte (camada 3):** *(se aplicável)*
- [Item 1]
- [Item 2]
- [Item 3]

**Rodapé (camada 4):**
Fonte: [Nome da pesquisa/veículo] • @goodyseo

## Paleta de Cores Sugerida

**Background:** [ex: Deep navy #0F172A]
**Hero color (accent):** [ex: Coral #FF6B6B]
**Texto secundário:** [ex: Branco #FFFFFF]
**Texto rodapé:** [ex: Branco 50% opacity]

## Legenda Completa

[Hook — primeiras 125 chars que funcionam como teaser standalone]

[Corpo — contexto, implicação prática, história por trás do dado]

[CTA — pergunta ou ação específica]

[AI disclosure se aplicável]

## Hashtags

#hashtag1 #hashtag2 #hashtag3 [8-12 hashtags, mix niche + mid + broad]

## Fonte do Dado

**Pesquisa:** [Nome completo]
**Veículo:** [Nome do veículo]
**URL:** [URL verificada]
**Data:** [YYYY-MM-DD]
```

## Quality Criteria

- [ ] Formato visual escolhido com justificativa clara
- [ ] Hero tem máximo 10 palavras e é o visual_anchor do insight
- [ ] Hierarquia tem no mínimo 3 camadas (hero + secundário + rodapé)
- [ ] Copy da imagem é enxuto — cada palavra ganha seu espaço
- [ ] Legenda começa com hook forte nos primeiros 125 chars
- [ ] Legenda amplia o insight, não apenas repete o texto da imagem
- [ ] CTA é específico e conectado ao tema
- [ ] Hashtags entre 8-12, mix de niche e broad
- [ ] Fonte do dado está identificada e verificável

## Veto Conditions

Rejeitar e refazer se:
1. Hero com mais de 10 palavras — comprometer a hierarquia visual
2. Legenda que repete apenas o texto da imagem sem adicionar contexto
3. CTA genérico ("nos siga", "link na bio") sem conexão ao tema
4. Dado sem fonte identificável na imagem
