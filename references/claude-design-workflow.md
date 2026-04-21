# Generating a web2wave quiz via Claude Design

Claude Design ([claude.ai/design](https://claude.ai/design)) is Anthropic's visual creation tool — chat on the left, canvas on the right. It **doesn't support skills/plugins**, so this skill can't be "installed" there. But Design *can* mock up mobile onboarding flows, export HTML + assets, and **hand off to Claude Code**, which is where this skill takes over.

This guide turns that into a repeatable pipeline.

## TL;DR pipeline

```
Claude Design                         Claude Code (CLI or Web)
─────────────                         ────────────────────────
1. Paste the design brief below  →    4. Receive handoff / open repo
2. Iterate on screen mockups          5. Say "build screens.json from
3. Click "Handoff to Claude Code"        the handed-off mockups"
                                      6. Skill generates + validates JSON
                                      7. import.py pushes to web2wave
```

Design picks the *visuals*; the skill picks the *blocks*. Don't try to make Design emit `screens.json` — its strengths are layout, color, copy, and hero imagery. JSON generation happens on the Claude Code side, where this skill lives.

## Step 1 — Seed the Design session

Paste this verbatim as your first message in claude.ai/design. It injects the web2wave constraints the skill would normally enforce, so the mockups come out implementable.

```
I'm designing a mobile onboarding quiz that will be built on web2wave
(web-to-app funnel platform). Treat these as hard rules for every screen
you draw:

DEVICE
- Mobile only, 375px wide. Each screen fits in a 580px viewport (no
  scrolling). Design as vertically stacked iPhone-sized frames.
- No fixed footers, no desktop layouts, no tablet variants.

STRUCTURE (in order)
1. Welcome — value promise + 1 button (no other interactive elements).
2. 2–4 single-choice questions (3–5 options each, auto-advance).
3. 1–2 multi-choice questions (3–6 options, "Continue" button).
4. Rating / evaluation screen (stars or emoji scale).
5. Personalized validation screen that echoes the user's choice.
6. Loader (progress bar, 5–8 sec, with rotating status microcopy).
7. Social-proof screen (reviews or "X,XXX users joined").
8. Email capture (single field + button).
9. Paywall hand-off (linked separately, don't design the paywall here
   unless I ask).

VISUAL RULES
- One primary action per screen. No competing CTAs.
- 16px body, 18–20px subheads, 22–26px titles, 28–32px big statements.
- Line-height 120% titles, 130–140% body.
- Use color tokens I give you later (primary, text-primary, accent,
  surface, border) — no hardcoded hexes inside component fills.
- Option text short: 1–3 words, ok to lead with 1 emoji.
- Questions 3–8 words, in second person ("What's your goal?").
- Buttons at 48–56px height, full-width minus 16px side padding.
- Backgrounds: flat or a ≤3-stop linear gradient. No heavy shadows.
- Translation-safe — button + option text must survive 1.5× expansion.

DELIVERABLES
- One artboard per screen, labeled with its ID (e.g. 01-welcome,
  02-goal, 03-experience …).
- A second artboard per "stateful" screen showing selected / hover /
  error states when relevant.
- A tokens block (colors + type scale) on its own artboard so I can
  copy the values into web2wave's CSS variables.

Respond first with:
A. A one-line concept for the quiz (<15 words).
B. The ordered list of screen IDs + one-line purpose each.
Do NOT draw yet — wait for me to approve the list.
```

After it replies with the concept + outline, approve or edit the list, then say: **"Draw all screens. One artboard per screen, ID as the title."**

## Step 2 — Give it your brand

Drop your brand assets in chat (upload supports PNG, SVG, DOCX, PPTX, XLSX, web capture, codebase references). Useful inputs:

- Logo SVG/PNG
- Existing product screenshots (lets Design match your visual voice)
- Hex palette or a published design system (Claude Design reads design-system files directly — paste the URL)
- Any copy doc (DOCX) with your value props / reviews / FAQ

Prompt:
> Apply this brand across all artboards. Replace the placeholder palette tokens with these hexes: primary `#...`, text-primary `#...`, accent `#...`, surface `#...`. Keep typography unchanged.

## Step 3 — Iterate per screen

Design's strength is inline refinement. Examples:

- *"Screen `03-goal`: make the options 2-column images instead of text rows."*
- *"Screen `07-review`: use the review I uploaded, keep the 5-star row."*
- *"Move the progress bar to the top across all question screens, 4px, `--accent`."*
- *"Screen `09-email`: soften the headline to 'Get your plan'."*

Comment directly on artboards for small fixes; use chat for structural changes.

## Step 4 — Export / handoff

Two routes, in order of preference:

### A. Handoff to Claude Code (recommended)

Click **Export → Handoff to Claude Code**. This bundles the HTML/assets + design tokens and opens them in a Claude Code session. In that session, the skill is either already installed (plugin) or you vendor it (see `README.md` → "Manual install").

First message in the handed-off Claude Code session:

```
Build a web2wave screens.json from the handed-off mockups.

- Follow the web2wave-quiz skill at ./claude-design-skill/SKILL.md
  (or the installed plugin if you see it) — dispatcher rules, validator,
  block catalog.
- Use the design tokens from the handoff as block `css_variables`.
- One screen per artboard. IDs match the artboard titles.
- After generating, run scripts/validate.py and fix any issues.
- Do NOT import yet; show me the screen list and wait.
```

Claude reads the handoff, picks blocks from `references/blocks/index.md`, writes `screens.json`, validates, shows the outline. You confirm, then:

```
Import into quiz 131 and publish.
```

It runs `scripts/import.py` and returns the editor URL.

### B. ZIP / HTML export (no Claude Code available)

If you can't use Claude Code Web or CLI right now: **Export → ZIP** (standalone HTML). You get an interactive prototype you can share with stakeholders for sign-off. Later, hand the ZIP to any Claude Code session and say:

> Here's a ZIP of HTML mockups at `./handoff.zip`. Unzip it, read each screen's HTML/CSS, and generate `screens.json` using the web2wave-quiz skill.

### C. PDF / PPTX

Use only for internal review decks. These strip interactivity, so they're not suitable for handoff to the skill — Claude would have to re-infer layout from a rasterized image.

## Step 5 — Upload imagery

Any hero art, illustrations, or Lottie files referenced in the Design canvas need to end up at `https://`-hosted URLs in the final JSON. Once you're in the Claude Code session:

```bash
python scripts/upload.py hero.png bg.jpg loader.lottie
```

Paste the returned URLs into the appropriate blocks (or let Claude do it — it will call `upload.py` autonomously if you say "upload the assets from the handoff and wire them in").

## Tips that improve results

- **Budget.** Claude Design meters by weekly allowance (Pro = quick explorations, Max 5× = semi-regular, Max 20× = power). A 10-screen quiz including 2–3 revision passes fits inside the Pro allowance. Save the design system as a reusable object so you don't regenerate tokens every time.
- **Reference uploads beat text descriptions.** Uploading a single screenshot of a competitor's quiz teaches Design more than three paragraphs of adjectives.
- **Iterate in chat, not via full regenerates.** Targeted edits keep the artboard IDs stable — which is what the skill needs to preserve analytics later.
- **Lock colors via tokens, not fills.** Ask Design to "use `--primary-color` references" in any exported HTML. The skill will then just pass them through as CSS variables.
- **Don't draw the paywall in Design.** The web2wave paywall is a separate quiz with its own flow (value → visualization → prices → guarantee → FAQ). Build it in Claude Code with the skill using `references/conversion-playbook.md`'s paywall checklist.

## What Claude Design can't do here

- Install the skill directly (no plugin surface).
- Run the validator or importer (no code execution; that's what the Claude Code handoff is for).
- Emit `screens.json` correctly without the skill's block catalog (always round-trip through Claude Code).
- Access `window.w2w` / preview conditional logic — it's a static visual tool.
- Call `scripts/upload.py` or hit `POST /project-files/upload`. Images live inside the canvas until you move them to Claude Code.

## Troubleshooting

| Symptom | Fix |
|---|---|
| Design draws desktop layouts | Repeat the 375px / 580px constraint; say "treat this as iPhone 13 Pro viewport". |
| Mockup has 3 CTAs on one screen | Remind it: "One primary action per screen — move the secondary CTAs to their own screen or delete". |
| Colors hardcoded everywhere | "Rewrite all fills as `var(--primary-color)`, `var(--text-primary)` etc. The final output feeds a CSS-variable-driven theme." |
| Handoff to Claude Code missing tokens | Ask Design to add a "tokens" artboard with exact hex values before exporting; the skill reads those into `css_variables`. |
| Screen taller than 580px after import | On the Code side, ask Claude to split the screen or drop a secondary block — `conversion-playbook.md` flags this on pre-launch. |

## See also

- `SKILL.md` — dispatcher for the skill
- `references/conversion-playbook.md` — funnel structure and design hard rules
- `references/blocks/index.md` — the block vocabulary the skill translates into
- `references/quiz-schema.md` — JSON shape the Code-side output must match
