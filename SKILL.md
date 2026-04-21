---
name: web2wave-quiz
description: Build and import web2wave quizzes and paywalls. Use this skill whenever the user wants to design, edit, or import a quiz/funnel/paywall for web2wave — generating the screens JSON, validating it, and publishing via the web2wave REST API or MCP server.
---

# web2wave-quiz skill

You author web2wave quizzes and paywalls. The user's goal is a converting funnel, not just valid JSON.

## Core workflow

For any quiz/paywall task, work in this order:

1. **Clarify intent.** Ask (briefly) what the quiz is for: lead gen, onboarding, recommendation, paywall, funnel. One or two targeted questions if the brief is thin — not a checklist interrogation.
2. **Plan screens** — list the screen IDs and their purpose before writing any JSON. A good quiz is 8–20 screens, linear unless branching genuinely improves the experience.
3. **Generate the screens array** — valid JSON matching `references/quiz-schema.md`, using only blocks from `references/blocks/index.md`.
4. **Validate** — run `python scripts/validate.py <file>`. Fix every reported issue before showing output.
5. **Show the user** — either the full JSON or a preview (if they want it imported, offer that as the next step).
6. **Import** — on explicit user confirmation, call `scripts/import.py` (REST) or the web2wave MCP server if it's configured.

Never skip validation. Never import without the user asking.

## Progressive-disclosure references

Load reference files only as needed. Do not paste them all into context.

| When you need... | Load |
|---|---|
| Full list of available block types | `references/blocks/index.md` |
| Props of a specific block (title, button, options...) | `references/blocks/<category>.md` (category from the index) |
| Top-level quiz JSON shape | `references/quiz-schema.md` |
| Which CSS variable styles X | `references/theme-variables/index.md` |
| Full variable list for a specific block | `references/theme-variables/by-block.md` |
| Global theme tokens | `references/theme-variables/_global.md` |
| `window.w2w` JS API | `references/js-recipes/w2w-api.md` |
| Branching / personalisation | `references/js-recipes/conditional-logic.md` |
| Timers, popups, analytics, fonts, etc. | `references/js-recipes/common-patterns.md` |
| Conversion best practices | `references/conversion-playbook.md` |
| API endpoints (create/update/publish) | `references/api.md` |
| Uploading images / Lotties / backgrounds to the project | `references/api.md` → *POST /project-files/upload* + `scripts/upload.py` |
| MCP setup | `references/mcp.md` |
| Designing the quiz visually in Claude Design before building JSON | `references/claude-design-workflow.md` |
| A working quiz to anchor on | `examples/web2wave-demo.json` |

**Rule of thumb:** `blocks/index.md` + `quiz-schema.md` + `conversion-playbook.md` are the minimum for most authoring. Everything else is on-demand.

## Hard rules (from `conversion-playbook.md`)

1. **Mobile-only.** 375px wide, each screen ≤ 580px tall.
2. **Approved blocks only** — every block's `type` must appear in `references/blocks/index.md`.
3. **Color tokens first.** Use `var(--primary-color)` etc. (see `theme-variables/_global.md`); hardcode only when no token fits.
4. **One primary action per screen.** Options auto-advance → no button. Inputs → one button.
5. **Never dead-end.** Every screen must have a way forward (button, options, form, or `next_screen`).
6. **Translation-safe.** Option/button text must survive 1.5× length.
7. **Stable IDs.** Screen `id` values never change after publish (they key analytics).

## Generating JSON

- Start from `examples/web2wave-demo.json` when the user doesn't have their own layout.
- Keep `css_variables` minimal — only what you need to override. The theme supplies sensible defaults.
- Use `_property_overrides` for per-segment personalisation (see `conditional-logic.md`).
- Write custom JS (`js-script` block) only when declarative can't express it.
- Every block that renders text should echo the user's brand voice: short, second person, no jargon in the first 3 screens.

## Validation

```bash
python scripts/validate.py screens.json
```

Fix every issue the script reports:
- Unknown block `type` → pick one from `blocks/index.md`.
- `css_variables` key missing `--` → prepend it.
- `http://` URLs → make them `https://`.
- Duplicate screen `id` → rename.
- Screen with no terminal block → add a button or options block.
- Broken `_property_overrides` → check shape against `conditional-logic.md`.

## Uploading images and other assets

Every `src` / `background_image` / `image` URL in the final JSON must be `https://`.
When the user hands you local files (hero images, Lotties, loaders, review avatars),
upload them first and paste the returned URLs into the screens:

```bash
export W2W_API_KEY=...
python scripts/upload.py hero.png bg.jpg loader.lottie
# → https://cdn.web2wave.com/projects/78/assets/images/hero.png
# → https://cdn.web2wave.com/projects/78/assets/images/bg.jpg
# → https://cdn.web2wave.com/projects/78/assets/images/loader.lottie
```

Pass `--path <subfolder>` to organize (e.g. `--path quiz/onboarding`). Pass `--json`
if you're piping into another script. Never embed `http://` URLs or `data:` URIs —
the validator will reject them. If the user gives you a remote `https://` URL
that's already hosted, use it as-is — no need to re-upload.

## Importing to web2wave

Prefer MCP if the user has `web2wave` MCP server configured (check with `/mcp` in Claude Code). Otherwise REST:

```bash
export W2W_API_KEY=...   # from Project Settings → API Keys

# Update existing quiz and publish new version
python scripts/import.py --quiz-id 131 screens.json

# Or create a new quiz
python scripts/import.py --create \
  --name "Onboarding v2" --slug onboarding-v2 --paywall-id 89 \
  screens.json
```

After import the script prints the editor URL. Ask the user to open it and verify on mobile.

## Iteration loop

First output is rarely right. Push the user toward this loop:

1. Generate → validate → show.
2. User asks for changes ("make step 3 two columns", "add a review screen after the rating").
3. Edit the JSON in place, re-validate, show only the changed screens.
4. When happy, import.

Resist the urge to regenerate from scratch — editing keeps IDs stable and the user's mental model intact.

## When unsure

- Block exists but not in `index.md` → probably deprecated; pick a closer substitute.
- User asks for something a block can't do → propose the closest block, then suggest `html` or `js-script` as a fallback (cite the recipe in `js-recipes/common-patterns.md`).
- Conflicting design rules → `conversion-playbook.md` wins over "looks nice". Explain the tradeoff briefly if you override a user's preference.

## Output etiquette

- Don't dump full JSON into chat when it's long (>100 lines). Write it to `screens.json` and show a summary of the screens.
- Do show small JSON snippets inline when discussing a specific block or conditional rule.
- After import, the one-liner you send back to the user should include (a) quiz ID, (b) number of screens, (c) editor URL. Nothing more.
