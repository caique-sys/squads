# Squads — OpenSquad Squad Pack

A collection of **5 ready-to-use squads** for the **[OpenSquad](https://docs.anthropic.com/claude-code)**
multi-agent orchestration platform (running inside Claude Code).

Each squad is a team of AI agents with personas, a step-based pipeline, and
approval checkpoints. You run a squad with a single command and it drives the
whole workflow — from research to delivery.

| Squad | What it does | Steps | Agents |
|-------|--------------|:-----:|:------:|
| [`data-analyst`](#1-data-analyst) | Digital-marketing data analysis (social, GA4/GSC, paid ads, competitors) → evidence-based strategy | 8 | 4 |
| [`instagram-artes`](#2-instagram-artes) | Turns niche insights into single-image art (infographic, stat card, quote card) and publishes | 10 | 5 |
| [`instagram-carrossel`](#3-instagram-carrossel) | Turns a text/news item into a didactic Instagram carousel and publishes via API | 14 | 5 |
| [`paid-traffic`](#4-paid-traffic) | Paid-traffic strategy & management (Google Ads / Meta Ads): campaigns, audiences, creatives, optimization | 7 | 4 |
| [`technical-seo`](#5-technical-seo) | Technical SEO audit: crawl (Screaming Frog), Google Search Console, prioritization, fixes | 8 | 4 |

> **Privacy:** this repository contains **only the squad definitions**.
> No API keys, MCP configuration, real company profile, client data, or local
> paths are included. The context and memory files are **templates** you fill in
> within your own environment.

---

## Prerequisites

1. **Claude Code** installed and working.
2. **The OpenSquad platform** installed in your project. These squads are *content*
   that runs **on top of** the OpenSquad engine — they do not include the engine
   itself. You need an OpenSquad workspace that provides:
   - The `/opensquad` skill (command entrypoint).
   - The core folder `_opensquad/core/` (Architect, Pipeline Runner, Skills Engine).
   - The skills referenced by the squads (see [Required skills](#required-skills--integrations-per-squad)).

   If you don't have an OpenSquad workspace yet, follow the **[SETUP.md](SETUP.md)**
   guide — it walks you through installing Claude Code, assembling the workspace
   (engine + skills), configuring, and running your first squad, step by step.

---

## Installation

### Option A — Add to an existing OpenSquad workspace (recommended)

Copy the squad folders into your workspace:

```bash
# from the root of this repository
cp -R squads/data-analyst        /path/to/your-workspace/squads/
cp -R squads/instagram-artes     /path/to/your-workspace/squads/
cp -R squads/instagram-carrossel /path/to/your-workspace/squads/
cp -R squads/paid-traffic        /path/to/your-workspace/squads/
cp -R squads/technical-seo       /path/to/your-workspace/squads/

# the shared close-task step (if you don't already have it)
cp -R squads/_shared             /path/to/your-workspace/squads/
```

Then confirm inside Claude Code:

```
/opensquad list
```

### Option B — Use this repository as the workspace

Clone the repository and open it in Claude Code. The folder structure already
follows the OpenSquad layout (`_opensquad/_memory/`, `squads/`). You still need to
install the OpenSquad **engine** (`_opensquad/core/` + the `/opensquad` skill) into
this project — see Prerequisites.

```bash
git clone https://github.com/caique-sys/squads.git
cd squads
```

---

## Configuration (one time)

1. **Company profile** — edit `_opensquad/_memory/company.md` with your company
   details (name, sector, audience, tone of voice). This file is loaded on **every**
   squad run. While it contains the `<!-- NOT CONFIGURED -->` marker, `/opensquad`
   triggers onboarding and can fill it in by researching your website.

2. **Preferences** — edit `_opensquad/_memory/preferences.md` (your name and language).

3. **Skills & integrations** — install the skills each squad uses. See
   [Required skills & integrations per squad](#required-skills--integrations-per-squad).
   Skills with credentials (Instagram, Cloudinary, Apify, Screaming Frog MCP, ClickUp)
   must be configured with **your own keys** — never commit credentials.

---

## How to use (any squad)

```
/opensquad run <squad-name>
```

The Pipeline Runner then:

1. Reads `squad.yaml` (pipeline and agent party) and the company context.
2. Executes each step in order, switching between agents/personas.
3. **Pauses at checkpoints** for you to review and approve before continuing.
4. Saves artifacts to `squads/<name>/output/<timestamp>/`.
5. At the end, records learnings in `squads/<name>/_memory/memories.md`.

> Checkpoints are always presented — nothing is published or sent without your
> explicit approval.

Examples:

```
/opensquad run data-analyst
/opensquad run instagram-carrossel
/opensquad run technical-seo
```

---

## Required skills & integrations per squad

| Squad | Required skills / integrations | Notes |
|-------|-------------------------------|-------|
| data-analyst | `web_search`, `web_fetch`, `seo-content-writer` | No mandatory external credentials |
| instagram-artes | `web_search`, `web_fetch`, `image-creator`, `instagram-publisher` | Publishing needs Instagram Graph API + a CDN (e.g. Cloudinary) — configure with **your** keys |
| instagram-carrossel | `web_search`, `web_fetch`, `image-creator`, `instagram-publisher` | Same as above; renders HTML→image |
| paid-traffic | `web_search`, `web_fetch` | Ad-account access is handled in partnership with the user |
| technical-seo | `web_search`, `web_fetch`, `apify`, `screaming-frog` | Screaming Frog v24+ via local MCP (SSE at `127.0.0.1:11435`); requires the app open + license + *Configuration → MCP Server* enabled |

**Optional integration — ClickUp close-out:** the last step of every pipeline
(`squads/_shared/steps/step-close-task.md`) tries to close a ClickUp task via the
`project-management` squad. If you don't use ClickUp, just type `skip` when prompted —
the pipeline finishes normally.

---

## Squad details

### 1. data-analyst
**A top specialist in digital-marketing data analysis.** Analyzes social media,
site performance (GA4/GSC), paid traffic, and competitors to generate accurate,
evidence-based strategy.

- **Agents:** `collector` (collection), `analyst` (analysis), `strategist` (strategy), `reviewer` (review)
- **Pipeline (8 steps):** define focus → collect data & benchmarks → review data → analyze performance → build strategy → quality review → final approval → close task
- **Checkpoints:** analysis focus, data validation, report approval
- **Output:** analysis report + prioritized strategy brief

### 2. instagram-artes
Turns niche trends and data into **single-image art** (infographics, stat cards,
tip cards, quote cards) — from theme to publication.

- **Agents:** `researcher`, `strategist`, `art-director`, `reviewer`, `publisher`
- **Pipeline (10 steps):** content input → find insights → select insight → create concept → approve concept → create art → approve art → review → publish → close task
- **Requires:** `image-creator`, `instagram-publisher` (Graph API + CDN with your keys)
- **Output:** creatives (HTML + image) + feed/story captions

### 3. instagram-carrossel
Turns any text or news item into a **didactic, visual carousel** with automatic
publishing via API.

- **Agents:** `researcher`, `copywriter`, `image-designer`, `reviewer`, `publisher`
- **Pipeline (14 steps):** input → find news → select story → generate angles → select angle → create copy → approve copy → propose visuals → select visual → create slides → approve images → review → publish → close task
- **Requires:** `image-creator`, `instagram-publisher` (Graph API + CDN with your keys)
- **Output:** carousel slides (HTML→image) + caption

### 4. paid-traffic
**Paid-traffic** strategy and management (Google Ads / Meta Ads): conversion-driven
campaigns, qualified audiences, creatives, and continuous ROAS/CPA optimization.

- **Agents:** `campaign-strategist`, `audience-builder`, `creative-director`, `optimizer`
- **Pipeline (7 steps):** ends in approval + task close-out
- **Note:** operates in partnership with the user for platform setup and access
- **Output:** campaign plan, audiences, creative briefing, optimization plan

### 5. technical-seo
A **technical SEO** team: identifies and fixes errors that block organic growth,
with Screaming Frog crawling and Google Search Console integration.

- **Agents:** `crawler` (Carlos Crawler), `gsc-analyst` (Giovana GSC), `fixer` (Felipe Fix), `reporter` (Tereza Técnica)
- **Pipeline (8 steps):** scope → crawl execution → crawl analysis → GSC analysis → prioritization (impact×effort) → fixes → technical report → close task
- **Requires:** Screaming Frog v24+ with MCP Server enabled (local, SSE `127.0.0.1:11435`) + `apify`
- **Output:** technical report with a health score + prioritized fixes

---

## Repository structure

```
.
├── _opensquad/
│   └── _memory/
│       ├── company.md        # TEMPLATE — fill in with your company
│       └── preferences.md    # TEMPLATE — your name and language
└── squads/
    ├── _shared/steps/        # shared step (task close-out)
    ├── data-analyst/
    ├── instagram-artes/
    ├── instagram-carrossel/
    ├── paid-traffic/
    └── technical-seo/
        ├── squad.yaml         # definition (pipeline + agent party)
        ├── squad-party.csv    # personas (when applicable)
        ├── pipeline/          # pipeline.yaml + steps/ + data/
        ├── agents/            # personas + tasks for each agent
        ├── _memory/           # memories.md (empty template)
        └── output/            # generated at runtime (empty in the repo)
```

## Security & best practices

- **Never** commit API keys, tokens, account IDs, or local paths.
  The `_memory/memories.md` and `output/` files are intentionally ignored/cleaned.
- Configure integrations with **your own credentials**, locally.
- The artifacts under `output/` are client work — keep them out of Git.

---

> **Note:** the agent personas and squad workflows communicate in **Portuguese (pt-BR)**
> by default, matching the original configuration. Change the output language in
> `_opensquad/_memory/preferences.md`.
