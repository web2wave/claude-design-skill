# Conversion Playbook

Rules distilled from web2wave's quiz/paywall design guide + patterns that convert. **Read before generating a quiz.**

## Hard constraints (design review will reject otherwise)

- **Mobile-only.** Width 375px, everything adapts.
- **Viewport cap.** Each screen fits in 600–620px. The WebView safe area is 580px — build to that.
- **No fixed footers** unless pre-approved. They overlap on short screens.
- **No nested blocks** or containers with colored backgrounds wrapping multiple blocks.
- **Approved blocks only** (everything in `blocks/*.md`). No custom HTML layouts except for niche cases the HTML block covers.
- **Color tokens, not hardcodes.** Use `var(--primary-color)`, `var(--text-primary)`, etc. Only use raw hex when the token doesn't exist.
- **Simple effects.** Minimal blur/shadow. Avoid heavy gradients that don't degrade.
- **Translation-safe layouts.** Button text, option content, and titles must survive 1.5× length for German/French.

## Typography

| Element | Size | Weight |
|---|---|---|
| Body / paragraph | 16px | 400 |
| Sub-title | 18–20px | 400–500 |
| Headline / title | 22–26px | 600–700 |
| Big statement | 28–32px | 700 |

Line-height: 120% for titles, 130–140% for body. Use Google Fonts.

## Funnel structure that converts

### Quiz (lead-gen / onboarding)

1. **Welcome** — promise of value + big CTA. One button, no distractions.
2. **2–4 single-choice questions** that personalize downstream screens.
3. **1–2 multi-choice questions** for richer segmentation (use `options-multiple`).
4. **Rating / evaluation** — signals investment (`options-evaluation`).
5. **Validation screen** — echo user's choices back ("You picked X — here's what that means"). Use `_property_overrides` on a `title` block.
6. **Loader** — `progress-bars` with popups, 5–8 sec. Builds commitment.
7. **Social proof** — reviews, customers-joined, partner logos.
8. **Email capture** — single field, soft CTA ("Get your plan"), clear reward.
9. **Paywall** (own screen flow or redirect to paywall quiz).

### Paywall structure (per W2W design guide)

1. Value offer (multiple options)
2. Visualization (2–3 before/after)
3. Prices
4. Pay button
5. 30-day money-back guarantee
6. How it works
7. Features / benefits
8. For who
9. User reviews
10. Video review / before-after
11. Prices (second)
12. FAQ
13. Pay button (second)
14. Guarantee (repeat)
15. Company info + policy links

## Screen-level rules

- **One primary action per screen.** If a screen has `options`, no `button` (options auto-advance). If it has form inputs, one `button`.
- **Name screens narratively.** `01-welcome`, `02-gender`, `03-age` — helps analytics + maintenance.
- **Include selected + disabled states** — the block defaults handle this, but verify colors stay on-brand.
- **Prefer linear flow.** Branch only when it genuinely improves relevance.
- **Never ask what you already know.** If user picked "male" on screen 2, don't show screens only relevant to female users.

## Copy rules

- **Questions are short.** 3–8 words. "What's your goal?" beats "Which of the following best describes…".
- **Options are short.** 1–3 words or emoji + 1 word. "🚀 Yes" / "❌ No".
- **Second person.** "You'll see…" not "Users will see…".
- **Use emoji sparingly** to anchor options visually. 1 per option max, at the start.
- **Avoid jargon** in the first 3 screens — qualify users before using industry terms.

## Visual / asset rules

- **Every static asset under 200KB** when possible. Lottie for animations, not video.
- **Provide Lottie/MOV/RIVE for animations**, not gifs.
- **Name assets semantically** (`welcome-hero.png`, not `image22.png`).
- **Background gradients** with 3 stops max. Linear > radial for perf.
- **No custom fonts without @font-face + preload.**
- **Host assets in the project.** Run `python scripts/upload.py <files...>` to push local
  files to `POST /project-files/upload`; paste the returned `https://` URL into the block.
  Never inline `data:` URIs, and never leave `http://` URLs — the validator rejects both.

## Loading screens

- Use `progress-bars` block. Duration 5–8s feels real; under 3s feels fake; over 10s loses users.
- Interleave `questions_popups` (micro-interactions) — keeps the user active.
- `on_progress_end: "next-screen"` — never leave them on a stuck loader.

## Social proof placement

- **Between question blocks and the CTA / email capture.** A review right before the ask reduces dropoff.
- Use `review` for one-at-a-time hero reviews, `auto-swiper` for a rotating carousel of 3+.
- Keep names realistic (avoid "User1234"); use first-name + last-initial.

## Conditional personalization

Use `_property_overrides` to echo the user's own input. High-converting patterns:

- Title that repeats their goal: *"Your plan for {goal}"*.
- Paragraph that addresses their blocker: *"Most people stuck on {blocker} see results in…"*.
- Price unit matched to region: `user_location.country_code == US → $29`, `... == DE → 29€`.

See `js-recipes/conditional-logic.md` for mechanics.

## Analytics hygiene

- Give each screen a stable `id` (never change after launch — breaks historical comparisons).
- Use `id_for_analytics` to group variant screens under one label.
- Log custom events at commitment moments via `w2w.logEvent()` — email submit, rating given, first option picked.

## Pre-launch checklist

- [ ] Every screen fits 580px height at 375px width.
- [ ] Every screen works with default theme variables (no hardcoded brand color that breaks when theme changes).
- [ ] All option text fits at 1.5× length.
- [ ] No broken asset URLs (run `scripts/validate.py`).
- [ ] Every branch has a terminal screen (no dead ends).
- [ ] Email capture fires `w2w.setUserProperty('email', ...)`.
- [ ] Paywall is linked / next_screen set after the final capture screen.
