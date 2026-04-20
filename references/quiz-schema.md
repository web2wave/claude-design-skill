# Quiz JSON Schema (top-level)

A quiz is a **JSON array of screen objects**. Each screen has an `id`, a `content` array of blocks, and screen-level properties.

```jsonc
[
  {
    "id": "welcome",              // REQUIRED: stable, unique, kebab-case. Used for navigation + analytics.
    "content": [ /* blocks */ ],  // REQUIRED: array of block objects (see blocks/*.md)

    // === Flow control (all optional) ===
    "next_screen": "",            // Force navigation to a specific screen id; leave "" for linear
    "screen-skip": "",            // If truthy, this screen is skipped
    "id_for_analytics": "",       // Override analytics label (default is id)
    "screen_type": "",            // "" | "popup" — popups float over the current screen

    // === Top bar / progress ===
    "top_bar": "",                // "" | "hide"
    "topbar_html": "",            // Custom HTML for the top bar
    "progress_bar": "",           // "" | "hide"
    "progress_bar_back": "",      // "" | "hide" — hides the back button
    "progress_bar_progress": "",  // Override progress 0–100
    "progress_bar_icon": "",
    "top_bar_top_app": "hide",    // Top "open app" banner: "" | "hide"
    "top_bar_rating": "hide",
    "top_bar_logo": "",

    // === Background ===
    "background_color": "#051644",
    "background_image": "",
    "background_size": "cover",          // CSS background-size
    "background_repeat": "no-repeat",
    "background_position": "center",

    // === Misc ===
    "style": "",                 // Inline CSS string applied to the screen
    "class": "",                 // CSS class(es) applied to the screen
    "📝 Internal note": ""       // Author notes, ignored at runtime
  }
]
```

## Popup screens

Popup screens use a reduced property set. They appear as modals triggered by blocks with `onclick: "open-popup:<popup-id>"`.

```json
{
  "id": "confirm-popup",
  "screen_type": "popup",
  "onclose": "",
  "onclose_url": "",
  "content": [ /* blocks */ ]
}
```

## Block shape (universal)

Every block object has at minimum a `type`. Beyond that, properties vary per block (see `blocks/*.md`). Common properties:

```jsonc
{
  "type": "title",                  // REQUIRED: block type from blocks/index.md
  "content": "...",                 // Most content-carrying blocks use this
  "css_variables": {                // CSS custom properties scoped to this block
    "--type-title-font-size": "24px"
  },
  "answers_alignment": "bottom",    // "" | "bottom" — pin to the bottom of the screen
  "show_on_answer": "",             // Conditional visibility, same shape as _property_overrides rules
  "visible": "",                    // "" | "hide"
  "style": "",                      // Inline CSS
  "class": "",                      // CSS class
  "attributes": "",                 // Extra HTML attributes
  "📝 Internal note": "",

  "_property_overrides": {          // Conditional property rewrites (see below)
    "content": [
      { "value": "Override text", "conditions": { /* rules */ } }
    ]
  }
}
```

## `_property_overrides` — conditional values per property

Lets any property take different values based on conditions evaluated at runtime. The key under `_property_overrides` is the property name to override; its value is an ordered array of `{ value, conditions }` — the first matching rule wins.

```json
"_property_overrides": {
  "content": [
    {
      "value": "You selected: 5",
      "conditions": {
        "type": "AND",
        "rules": [
          { "property": "conversion", "operator": "contains", "value": "5" }
        ]
      }
    }
  ]
}
```

- `conditions.type`: `"AND"` or `"OR"`.
- `conditions.rules`: array of `{ property, operator, value }`.
- `rules[].property`: any answer id (`conversion`, `screen_abc123`), or a built-in (`user_location.country_code`, `user_language`, `user.platform`, `viewport.format`, `utm_source`, `exp_<id>`, `subscriptions.paywall_ids`, etc.).
- `rules[].operator`: `exists` | `not exists` | `==` | `!=` | `>` | `<` | `contains` | `not contains` | `in` | `not in`.

See `js-recipes/conditional-logic.md` for the full operator/property reference.

## Minimum viable quiz

```json
[
  {
    "id": "welcome",
    "content": [
      { "type": "title", "content": "Hi there" },
      { "type": "button", "content": "Start" }
    ],
    "background_color": "#fff"
  }
]
```

## Canonical example

See `examples/web2wave-demo.json` — covers welcome → single-choice → multi-choice → rating → conditional text → review → loader → email capture.

## Validation rules (enforced by `scripts/validate.py`)

1. Top-level must be a JSON array.
2. Each element must have `id` (non-empty string) and `content` (array).
3. `id` values must be unique across screens.
4. Each block must have a `type` that exists in `blocks/index.md`.
5. `css_variables` keys must start with `--`.
6. Colors must be valid CSS (`#hex`, `rgb()`, gradients, or `var(--...)`).
7. Asset URLs (`src`, `background_image`) must be `https://` or empty.
8. `_property_overrides` structure must match the shape above.

## Import pipeline

After generation:
1. Run `python scripts/validate.py screens.json`.
2. Run `python scripts/import.py --quiz-id <id> screens.json` (see `scripts/import.py`).
3. Open preview URL from the CLI output and verify in a mobile viewport.
