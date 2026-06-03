# Setup Guide — Get the Squads Running

This guide takes you from zero to running your first squad. It should take ~15–20
minutes the first time. If anything is unclear, see the [README](README.md) for the
conceptual overview.

> **Big picture:** the squads in this repo are *content* (pipelines + agent
> definitions). They run inside **Claude Code** on top of the **OpenSquad engine**.
> So setup = (1) install Claude Code, (2) get an OpenSquad workspace, (3) drop these
> squads in, (4) configure, (5) run.

---

## 1. Install Claude Code

Claude Code is Anthropic's official CLI/IDE assistant. Install it once.

- **Docs & installer:** https://docs.anthropic.com/claude-code
- **CLI (macOS / Linux):**
  ```bash
  npm install -g @anthropic-ai/claude-code
  ```
- You'll also want **Node.js 18+** installed (some skills render images / run scripts):
  https://nodejs.org

Sign in when prompted (Claude subscription or Anthropic API key). Verify:

```bash
claude --version
```

---

## 2. Get an OpenSquad workspace

OpenSquad provides the **engine** that runs the squads:
- the `/opensquad` skill (the command entrypoint), and
- the `_opensquad/core/` folder (Architect, Pipeline Runner, Skills Engine).

These are maintained **separately from this repo** because they ship with
credentialed integrations — so they are *not* committed here.

**To assemble your workspace, you need these two pieces in one folder:**

| Piece | Where it comes from |
|-------|--------------------|
| The 5 squads + JRPass company profile + shared steps | **this repo** |
| The engine (`/opensquad` skill + `_opensquad/core/`) + shared skills | the team's OpenSquad base workspace |

### Recommended layout

```bash
# 1) Clone this repo — it already has the OpenSquad folder layout
git clone https://github.com/caique-sys/squads.git
cd squads

# 2) Copy the engine + skills from the team OpenSquad base into this folder:
#    - _opensquad/core/            (the engine)
#    - .claude/skills/opensquad/   (the /opensquad command)
#    - skills/                     (shared skills used by the squads)
#    Replace <opensquad-base> with the path to the team's OpenSquad workspace.
cp -R <opensquad-base>/_opensquad/core           ./_opensquad/core
cp -R <opensquad-base>/.claude/skills/opensquad  ./.claude/skills/opensquad
cp -R <opensquad-base>/skills/*                  ./skills/ 2>/dev/null || true
```

> The OpenSquad base is the same workspace the team already uses to build and run
> squads. Ask in the team channel for the current location/snapshot if you don't have
> it — you only need to do this copy once.

Open the folder in Claude Code:

```bash
claude
```

Then verify the engine loaded:

```
/opensquad list
```

You should see the 5 squads listed.

---

## 3. Configure (one time)

1. **Company profile** — already filled in for **JRPass** at
   `_opensquad/_memory/company.md`. No action needed unless you want to tweak it.

2. **Preferences** — edit `_opensquad/_memory/preferences.md`:
   ```
   **Name:** <your name>
   **Language:** pt-BR        # or en, etc.
   **Output language:** Português (Brasil)
   ```

3. **Skills & integrations** — each squad uses certain skills; some need your **own**
   credentials. Install/configure only the ones for the squad you'll run:

   | Squad | Needs | Credentials? |
   |-------|-------|--------------|
   | data-analyst | `web_search`, `web_fetch`, `seo-content-writer` | none required |
   | instagram-artes | + `image-creator`, `instagram-publisher` | Instagram Graph API + a CDN (e.g. Cloudinary) — **your** keys |
   | instagram-carrossel | + `image-creator`, `instagram-publisher` | same as above |
   | paid-traffic | `web_search`, `web_fetch` | ad-account access in-session |
   | technical-seo | + `apify`, `screaming-frog` | Screaming Frog v24+ (local MCP) + Apify key |

   Manage skills with `/opensquad skills`. **Never commit credentials** — keep keys in
   your local environment / skill config, not in Git.

---

## 4. Run a squad

```
/opensquad run <squad-name>
```

Examples: `/opensquad run technical-seo`, `/opensquad run instagram-carrossel`.

The squad will:
1. Load the JRPass company context automatically.
2. Walk through its pipeline step by step.
3. **Pause at checkpoints** for your review/approval — nothing is published or sent
   without your explicit OK.
4. Save outputs to `squads/<name>/output/<timestamp>/`.

---

## 5. Troubleshooting

| Symptom | Fix |
|---------|-----|
| `/opensquad` does nothing / unknown command | The engine isn't installed — redo step 2 (`.claude/skills/opensquad/` + `_opensquad/core/`). |
| `/opensquad list` shows no squads | You're not in the workspace folder, or the `squads/` folder wasn't copied. |
| Onboarding flow starts unexpectedly | `_opensquad/_memory/company.md` lost its content / has the `<!-- NOT CONFIGURED -->` marker. It should contain the JRPass profile. |
| A skill errors about auth | That skill needs your own API key/credentials — configure it via `/opensquad skills`. |
| Screaming Frog step fails (technical-seo) | Open the Screaming Frog app (v24+), ensure it's licensed and *Configuration → MCP Server* is enabled (SSE on `127.0.0.1:11435`). |

---

## Security rules (everyone)

- **Never commit** API keys, tokens, account IDs, or local paths.
- Keep `output/` (work artifacts) and `_memory/memories.md` out of Git — they're
  already covered by `.gitignore`.
- Configure all integrations with **your own** credentials, locally.
