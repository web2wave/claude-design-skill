# Loaders Blocks

Loaders usually fill the screen while "processing" the user's answers, then navigate forward.

Common implicit properties (omitted below): `show_on_answer`, `answers_alignment`, `visible`, `style`, `class`, `attributes`, `📝 Internal note`.

Blocks with a `css_type` accept a `css_variables` object for style tokens.

---

### progress-circle
**Purpose:** Circular progress loader with countdown text and optional step popups.
**Properties:** `questions_popups`, `on_progress_end`, `popups_delay_time`, `width`, `stroke`, `percent`, `text`, `time`, `gradient_color1`, `gradient_color2`
**Minimal example:**
```json
{
  "type": "progress-circle",
  "time": 5000,
  "percent": 100,
  "on_progress_end": "next-screen",
  "text": "Analyzing your answers..."
}
```
**Notes:** `time` is in milliseconds. `questions_popups` lists popup ids shown during the loader.

---

### progress-bars
**Purpose:** Multi-step horizontal progress bars that fill sequentially.
**Properties:** `on_progress_end`, `duration`, `popups_delay_time`, `options`, `questions_popups`, `color_gradient`, `list_icon`, `checkmark_content`
**Minimal example:**
```json
{
  "type": "progress-bars",
  "duration": 6000,
  "on_progress_end": "next-screen",
  "options": [
    { "label": "Analyzing diet" },
    { "label": "Building plan" }
  ]
}
```
**Notes:** `checkmark_content` is rendered when a bar completes.

---

### progress-bar-cards
**Purpose:** Card-style progress steps (each step is a card that advances).
**Properties:** `Delay in Miliseconds`, `options`
**Minimal example:**
```json
{
  "type": "progress-bar-cards",
  "Delay in Miliseconds": 2000,
  "options": [
    { "title": "Profile ready" },
    { "title": "Plan prepared" }
  ]
}
```

---

### spinner
**Purpose:** Simple loading spinner.
**Properties:** (none in `properties` array — only common props)
**Minimal example:**
```json
{ "type": "spinner" }
```

---

### auto-swiper
**Purpose:** Auto-advancing image + text slider (used as a loader).
**Properties:** `Delay in Miliseconds`, `on_progress_end`, `options`
**Minimal example:**
```json
{
  "type": "auto-swiper",
  "Delay in Miliseconds": 3000,
  "on_progress_end": "next-screen",
  "options": [
    { "image": "/img/step1.png", "text": "Step 1" },
    { "image": "/img/step2.png", "text": "Step 2" }
  ]
}
```

---

### auto-swiper-reviews
**Purpose:** Auto-advancing user-reviews carousel.
**Properties:** `Delay in Miliseconds`, `on_progress_end`, `options`, `css_variables`
**Minimal example:**
```json
{
  "type": "auto-swiper-reviews",
  "Delay in Miliseconds": 4000,
  "options": [
    { "name": "Alex", "comment": "Loved it!", "image": "/img/a.png" }
  ]
}
```
**Notes:** Has `css_type: "auto-swiper"`.
