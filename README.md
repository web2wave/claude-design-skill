# web2wave Claude Design Skill

A Claude Skill + Plugin for authoring [web2wave](https://web2wave.com) quizzes and paywalls. Given a brief, Claude produces a validated `screens.json` and can push it into your web2wave project via REST API or MCP.

## What's in it

| Path | Purpose |
|---|---|
| `SKILL.md` | Dispatcher Claude reads first |
| `references/blocks/` | All ~105 block types organized by category |
| `references/theme-variables/` | ~1400 CSS variables, globals + per-block |
| `references/quiz-schema.md` | Top-level JSON shape (screens, blocks, conditions) |
| `references/js-recipes/` | `window.w2w` API, conditional logic, countdown/popup/etc. recipes |
| `references/conversion-playbook.md` | Design rules that convert |
| `references/claude-design-workflow.md` | Two-stage workflow: mock up in Claude Design, build JSON in Claude Code |
| `references/api.md` + `references/mcp.md` | Import paths |
| `examples/web2wave-demo.json` | Canonical working quiz (seed) |
| `scripts/validate.py` | Pre-import JSON schema check |
| `scripts/import.py` | REST importer (create/update/publish) |
| `scripts/upload.py` | Upload images / Lotties / backgrounds to the project file store |

## Install

### As a plugin (recommended)

```bash
claude /plugin install https://github.com/web2wave/claude-design-skill
```

Restart Claude Code. The skill auto-activates whenever you mention web2wave quizzes, paywalls, or funnels.

### Manual install to `~/.claude/skills/`

```bash
git clone https://github.com/web2wave/claude-design-skill ~/.claude/skills/web2wave-quiz
```

### Local dev / fork

```bash
git clone https://github.com/web2wave/claude-design-skill
ln -s "$PWD/claude-design-skill" ~/.claude/skills/web2wave-quiz
```

## Getting your web2wave API key

The helper scripts (`import.py`, `upload.py`) and the MCP server all authenticate with a **project-scoped API key**. One key → one project. A key issued in Project A cannot read or write Project B.

1. Sign in at <https://app.web2wave.com>.
2. Pick the project you want the skill to work against in the project switcher.
3. Sidebar → **Project Settings → API Keys**.
4. Click **Create new key**, give it a name (e.g. `claude-skill`), copy the value. It will look like `w2w_live_…` — treat it like a password.
5. If you manage multiple projects, repeat per project; the key you use at import time determines the target.

What this key unlocks:

| Endpoint | Used by |
|---|---|
| `POST /quizzes`, `PUT /quizzes/screens`, `POST /quizzes/versions` | `scripts/import.py` |
| `POST /project-files/upload` | `scripts/upload.py` |
| web2wave MCP server (`https://docs.web2wave.com/mcp`) | Claude via the MCP integration |

Rotate the key (same page) any time — old keys are revoked immediately.

## Using the API key

All scripts read the key from the `W2W_API_KEY` environment variable. Pick the option that fits your workflow.

### Option 1 — per-shell export (quickest)

```bash
export W2W_API_KEY=w2w_live_xxxxxxxxxxxxxxxxxxxx
python scripts/import.py --quiz-id 131 screens.json
```

The variable persists for the life of the shell. Re-exporting is required in every new terminal.

### Option 2 — per-project `.env` (recommended)

In the directory where you author quizzes:

```bash
echo 'W2W_API_KEY=w2w_live_xxxxxxxxxxxxxxxxxxxx' >> .env
echo '.env' >> .gitignore     # make sure you never commit it
set -a; source .env; set +a   # load into the current shell
```

Claude Code running in that directory will pick up the var automatically for subsequent tool calls.

### Option 3 — secret manager (1Password, doppler, etc.)

```bash
op run --env-file=.env.tpl -- python scripts/import.py --quiz-id 131 screens.json
```

Where `.env.tpl` contains `W2W_API_KEY=op://Personal/web2wave/api_key`. The key never touches disk.

### Verify it's set

```bash
python -c "import os; k=os.getenv('W2W_API_KEY'); print('set' if k else 'MISSING', f'(len={len(k) if k else 0})')"
```

Or just run the importer — it exits with `error: set W2W_API_KEY in your environment` if the variable is missing.

### Optional env vars

```bash
export W2W_API_BASE_URL=https://api.web2wave.com/api   # default, rarely overridden
```

### Don't commit the key

- `.gitignore` in this repo already excludes `.env` / `.env.*`.
- If you accidentally push one, rotate it immediately via Project Settings → API Keys.
- In CI, inject via your platform's secret store (GitHub Actions: `secrets.W2W_API_KEY`).

## Use

Start Claude Code in a project where you want to author a quiz:

> Build me a 10-screen onboarding quiz for a meditation app. Questions about goals, experience, preferred session length. Ends on an email capture screen.

Claude will:

1. Ask any clarifying questions.
2. Plan the screens (list of IDs).
3. Generate `screens.json`.
4. Run `python scripts/validate.py screens.json`.
5. Show you the plan and output file path.
6. On request, import via `python scripts/import.py --quiz-id <id> screens.json`.

## Import

### Update an existing quiz

```bash
python scripts/import.py --quiz-id 131 screens.json
```

### Create a new quiz

```bash
python scripts/import.py --create \
  --name "My Quiz" --slug my-quiz --paywall-id 89 \
  screens.json
```

### Skip publishing a new version

```bash
python scripts/import.py --quiz-id 131 --no-publish screens.json
```

## Upload images and other assets

Every asset URL in the JSON must be `https://`. Upload local files first, paste the returned URLs into your blocks:

```bash
python scripts/upload.py hero.png bg.jpg loader.lottie
# https://cdn.web2wave.com/projects/78/assets/images/hero.png
# https://cdn.web2wave.com/projects/78/assets/images/bg.jpg
# https://cdn.web2wave.com/projects/78/assets/images/loader.lottie

# Custom subfolder + full JSON output
python scripts/upload.py --path quiz/onboarding --json hero.png
```

Uses `POST /project-files/upload`. 100 MB per file max.

## Using with Claude Design

Claude Design ([claude.ai/design](https://claude.ai/design)) is Anthropic's
browser-based visual tool. Plugins/skills can't be installed there, but Design
can mock up quiz screens and hand off to Claude Code where this skill runs.

The full workflow — paste-in design brief, per-screen prompts, handoff
procedure, limitations — lives in
[`references/claude-design-workflow.md`](references/claude-design-workflow.md).

High level:

1. Open claude.ai/design, paste the design brief from the workflow doc.
2. Iterate on screens until the mockups look right.
3. **Export → Handoff to Claude Code.**
4. In the handed-off session say *"Build `screens.json` from these mockups
   following the web2wave-quiz skill."*
5. `scripts/import.py` pushes the result to web2wave.

## MCP (alternative to REST)

Add to `~/.claude/settings.json`:

```json
{
  "mcpServers": {
    "web2wave": { "url": "https://docs.web2wave.com/mcp" }
  }
}
```

See `references/mcp.md` for full setup. The MCP server uses the same project API key.

## Validate manually

```bash
python scripts/validate.py screens.json
# examples/web2wave-demo.json: OK (8 screen(s))
```

Exits non-zero with a list of issues if the JSON doesn't match the schema.

## Regenerating references

If the source files (`public/lk/sass/assets/js/quiz-editor-blocks.js` or `theme-variables.js`) change:

```bash
python scripts/parse_theme.py            # re-extracts to scripts/theme_parsed.json
python scripts/generate_theme_docs.py    # regenerates references/theme-variables/{by-block,index}.md
# Block references (references/blocks/*.md) are hand-maintained — update by hand when new blocks ship.
```

## Contributing

1. Add/edit a reference file under `references/`.
2. Update `SKILL.md`'s dispatcher table if you add a new reference category.
3. Test by running Claude Code with the skill installed and asking for a quiz that exercises your change.
4. Run `python scripts/validate.py examples/web2wave-demo.json` to make sure the validator still passes.

## License

MIT — see [LICENSE](LICENSE).
