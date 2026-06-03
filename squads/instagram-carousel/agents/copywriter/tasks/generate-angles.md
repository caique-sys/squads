---
task: "Generate Angles"
order: 1
input:
  - selected_story: News item chosen by the user (read from output/selected-story.yaml)
  - domain_framework: pipeline/data/domain-framework.md (angle framework)
  - company_context: _opensquad/_memory/company.md
  - tone_of_voice: pipeline/data/tone-of-voice.md
output:
  - insights_brief: Core facts and tension extracted from the news (output/insights-brief.yaml)
  - angles_brief: 5 distinct viral angles with a draft hook (output/angles-brief.yaml)
---

# Generate Angles

Read the selected news item, extract the strongest insights, and generate 5 distinct viral angles for the Instagram carousel. This task combines research and editorial creativity — the Copywriter knows which facts to extract because they already know how they will frame them.

## Process

### Part 1: Extract Insights from the News

1. **Access the news item.** Use web_fetch on the URL from `output/selected-story.yaml` to read the full content. If the URL is not accessible, use the summary from selected-story.yaml as a basis.

2. **Inventory every concrete data point.** Extract: statistics, percentages, dates, names, companies, quantities, deadlines, results. Record each one with its context.

3. **Identify the core tension.** The most surprising, counterintuitive, or revealing fact. It is the "turn" that can shift the reader's perspective.

4. **Select hook candidates.** The 3-5 strongest data points for slide 1. Prioritize: impactful numbers, counterintuitive revelations, paradoxes.

5. **Save to `output/insights-brief.yaml`.**

### Part 2: Generate 5 Viral Angles

6. **Consult the angle framework.** Read `pipeline/data/domain-framework.md` for the available angle types.

7. **Build exactly 5 distinct angles.** Each angle is the SAME news item told through a different emotional lens. For each one:
   - Title (2-4 words that capture the emotional lens)
   - Type (Revelatory / Comparative / Uncomfortable Question / Trend / Step-by-Step)
   - Draft hook for slide 1 (using the anchor data point best suited to that angle)
   - Suggested slide structure (slide 2 through slide N)
   - Primary emotional trigger
   - The angle's strength and risk

8. **Select the recommended angle.** Based on the company's audience, indicate which one has the greatest potential. Justify it.

9. **Save to `output/angles-brief.yaml`.**

## Output Format — insights-brief.yaml

```yaml
source_title: "News title"
source_url: "URL"
source_date: "YYYY-MM-DD"

key_facts:
  - fact: "Exact factual claim"
    data: "Specific number or data point"
    source: "Source name"
    confidence: "HIGH | MEDIUM | LOW"

core_tension: "The central revelation or conflict — the 'turn' of the content"

hook_candidates:
  - data: "Specific data point"
    hook_draft: "Draft of how it could appear on slide 1"
    emotional_trigger: "SURPRISE | FOMO | DISSONANCE | URGENCY | CURIOSITY"
```

## Output Format — angles-brief.yaml

```yaml
content_summary: "One-line summary of the news"

angles:
  - id: 1
    title: "Angle name"
    type: "Revelatory | Comparative | Uncomfortable Question | Trend | Step-by-Step"
    emotional_trigger: "SURPRISE | FOMO | DISSONANCE | URGENCY"
    hook_draft: |
      [Full draft of slide 1 — 2-4 lines]
    slide_structure:
      - slide_2: "Slide 2 theme"
      - slide_3: "Slide 3 theme"
      - slide_4: "Slide 4 theme"
      - slide_5: "Slide 5 theme"
      - slide_6: "Reflection"
      - slide_7: "CTA"
    strength: "Why this angle works for this audience"
    weakness: "The risk or limitation of this angle"

recommended_angle: 1
recommendation_reason: "Justification based on the company's audience"
```

## Quality Criteria

- [ ] insights-brief.yaml has at least 3 key_facts with concrete data
- [ ] core_tension captures the most impactful "turn", not a generic paraphrase
- [ ] angles-brief.yaml has exactly 5 angles
- [ ] The 5 angles are distinct types — not two "Revelatory" angles with different wording
- [ ] Each hook_draft uses a specific data point from the brief (never a vague claim)
- [ ] The recommended angle has a justification based on the company's audience
- [ ] Strengths and weaknesses are honest — not all perfect and risk-free

## Veto Conditions

Reject and redo if:
1. Two or more angles are essentially the same with different wording
2. Any hook_draft does not use a specific data point from the brief
3. The core_tension is a generic paraphrase rather than the real tension
4. Fewer than 5 angles generated
