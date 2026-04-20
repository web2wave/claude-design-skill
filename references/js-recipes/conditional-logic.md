# Conditional Logic

Two patterns for branching / personalisation:

1. **Declarative (`_property_overrides`)** — runtime-evaluated rules on any property of any block.
2. **Imperative (JS)** — `w2w.get()` + `w2w.moveToScreen()` or `location.href`.

Prefer declarative for copy/style/visibility tweaks. Use JS only when you need calculations or external calls.

---

## 1. `_property_overrides` (declarative)

Attach an `_property_overrides` object to a block. Keys are the property name to override; values are an ordered list of `{ value, conditions }` — **first matching rule wins**.

```jsonc
{
  "type": "title",
  "content": "You selected: ",
  "_property_overrides": {
    "content": [
      {
        "value": "You selected: Premium",
        "conditions": {
          "type": "AND",
          "rules": [
            { "property": "plan", "operator": "==", "value": "premium" }
          ]
        }
      },
      {
        "value": "You selected: Free",
        "conditions": {
          "type": "AND",
          "rules": [
            { "property": "plan", "operator": "==", "value": "free" }
          ]
        }
      }
    ]
  }
}
```

### Override ANY property

Not just `content`. Common targets:

| Property | Effect |
|---|---|
| `content` | Text on titles, paragraphs, buttons |
| `src` | Image/video URL |
| `visible` | `"hide"` to conditionally hide the block |
| `onclick` | Different destination per segment |
| `css_variables` | Swap colors for variants |
| `options` | Swap the entire option array |

### `conditions` shape

```json
{
  "type": "AND" | "OR",
  "rules": [
    { "property": "<name>", "operator": "<op>", "value": "<v>" },
    ...
  ]
}
```

Nested groups are supported — put another `{ type, rules }` object as an item in `rules`.

---

## Available condition `property` values

### User answers
- Any screen `id` — resolves to that screen's answer. E.g. `"property": "goal"` for a screen with `"id": "goal"`.
- `screen_<id>` — same as above, older naming.

### Geolocation (auto-detected)
- `user_location.country_code` — ISO alpha-2 (`US`, `GB`, `DE`)
- `user_location.country_name`
- `user_location.city_name`
- `user_location.state_name`
- `user_location.zip`

### Device / viewport
- `user.platform` — `iOS` | `Android` | `Windows` | `Mac` | `Other`
- `viewport.format` — `mobile` | `desktop`
- `viewport.width`, `viewport.height` — pixels

### Locale
- `user_language` — browser language (`en`, `fr`, `de`)

### Marketing
- `utm_source`, `utm_medium`, `utm_campaign`, `utm_term`, `utm_content`

### Experiments
- `exp_<id>` — variant label for experiment `<id>` (e.g. `exp_42` → `"Variant A"`)

### Subscriptions
- `subscriptions.paywall_ids`
- `subscriptions.price_ids`
- `subscriptions.price_external_codes`

---

## Operators

| Operator | Meaning |
|---|---|
| `exists` | Property is set and non-empty |
| `not exists` | Property is missing / empty |
| `==` | Equals |
| `!=` | Not equals |
| `>` / `<` | Numeric greater/less |
| `contains` | Substring match |
| `not contains` | No substring match |
| `in` | Matches any value in a list (value is comma-separated) |
| `not in` | Matches none of a list |

Example with `in`:
```json
{ "property": "user_location.country_code", "operator": "in", "value": "US,CA,GB" }
```

---

## Common declarative recipes

### Localize price per country

```json
{
  "type": "paragraph",
  "content": "Just $29/month",
  "_property_overrides": {
    "content": [
      { "value": "Nur 29€ pro Monat",
        "conditions": { "type": "AND", "rules": [
          { "property": "user_location.country_code", "operator": "==", "value": "DE" }]}},
      { "value": "Solo 29€ al mes",
        "conditions": { "type": "AND", "rules": [
          { "property": "user_location.country_code", "operator": "in", "value": "ES,MX,AR" }]}}
    ]
  }
}
```

### Hide a block for returning subscribers

```json
{
  "type": "button",
  "content": "Start free trial",
  "_property_overrides": {
    "visible": [
      { "value": "hide",
        "conditions": { "type": "AND", "rules": [
          { "property": "subscriptions.paywall_ids", "operator": "exists", "value": "" }]}}
    ]
  }
}
```

### Echo the user's own answer

```json
{
  "type": "title",
  "content": "Your plan",
  "_property_overrides": {
    "content": [
      { "value": "Your plan for weight loss",
        "conditions": { "type": "AND", "rules": [
          { "property": "goal", "operator": "contains", "value": "loss" }]}},
      { "value": "Your plan for muscle gain",
        "conditions": { "type": "AND", "rules": [
          { "property": "goal", "operator": "contains", "value": "muscle" }]}}
    ]
  }
}
```

### A/B-test a headline via experiment

```json
{
  "_property_overrides": {
    "content": [
      { "value": "Transform your day — in just 3 steps",
        "conditions": { "type": "AND", "rules": [
          { "property": "exp_42", "operator": "==", "value": "Variant A" }]}}
    ]
  }
}
```

---

## 2. JS-driven navigation (imperative)

Use when branching depends on calculation, external data, or multiple properties that are awkward to express as rules.

Place this inside a `js-script` block's `content`:

```javascript
const goal = w2w.get("goal", "");
const country = w2w.get("user_location.country_code", "");

if (goal === "lose-weight" && country === "US") {
  w2w.moveToScreen("us-weight-loss-paywall");
} else if (goal === "build-muscle") {
  w2w.moveToScreen("muscle-paywall");
} else {
  w2w.moveToNextScreen();   // fallback — never dead-end
}
```

### Branching on multiple answers

```javascript
const answers = {
  goal: w2w.get("goal", ""),
  experience: w2w.get("experience", ""),
  age: parseInt(w2w.get("age", "0"))
};

if (answers.age >= 50 && answers.experience === "beginner") {
  w2w.moveToScreen("gentle-intro");
} else {
  w2w.moveToNextScreen();
}
```

### End-of-quiz redirect (runs right before paywall)

Configure in **Quiz Settings → Custom JS function to execute before Quiz finish**:

```javascript
function (answers, callback) {
  if (answers.gender === "female") {
    location.href = "/paywall/womens";
    return;  // no callback — we're navigating away
  }
  callback();  // continue to default paywall
}
```

See `common-patterns.md` → "Callback before quiz ends" for more on this hook.

---

## Choosing between the two

| Need | Pattern |
|---|---|
| Change text/image/color for a segment | `_property_overrides` |
| Hide a block conditionally | `_property_overrides` on `visible` |
| Simple navigation branching | `next_screen` on the screen + `_property_overrides` |
| Compute from multiple answers | JS |
| Call an external API before branching | JS |
| A/B tests | `_property_overrides` with `exp_<id>` |

---

## Gotchas

- Property names are **case-sensitive** (`screen_1` ≠ `Screen_1`).
- Rules are evaluated **in order** — the first match wins. Put the most specific rules first.
- `contains` on a multi-select returns true if ANY selected value matches.
- `_property_overrides` is evaluated every time the screen renders, including after back navigation.
- You cannot chain JS and declarative overrides in the same property — pick one.
