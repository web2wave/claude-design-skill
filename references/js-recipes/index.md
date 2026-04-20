# JS Recipes for web2wave Quizzes

This directory contains copy-pasteable recipes for common JavaScript patterns in web2wave quiz generation. Each recipe shows when to use it, how to implement it, and potential gotchas.

## Recipes

- [window.w2w API](w2w-api.md) — Core API for navigation, analytics, UI, and property management
- [Conditional Logic](conditional-logic.md) — Branch screens or override properties based on user answers
- [Common Patterns](common-patterns.md) — Countdown timers, Lottie, popups, external API calls, purchase events, redirects, fonts, callbacks, and hints

## Quick Start

These recipes are designed to be used in two places:

1. **JS Code blocks** — In a `js-script` block, use the `content` field
2. **HTML blocks** — In an `html` block's `content` field, wrap code in `<script>` tags

When in doubt, start with the `window.w2w` API reference — it's the foundation for most interactions.
