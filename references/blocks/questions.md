# Questions Blocks

Common implicit properties (omitted below): `show_on_answer`, `answers_alignment`, `visible`, `style`, `class`, `attributes`, `📝 Internal note`.

Blocks with a `css_type` accept a `css_variables` object for style tokens.

---

### options
**Purpose:** Single-choice question (radio-style list of options).
**Properties:** `columns`, `options`, `name`, `icon_type`
**Minimal example:**
```json
{
  "type": "options",
  "name": "goal",
  "options": [
    { "text": "Lose weight", "value": "lose" },
    { "text": "Build muscle", "value": "build" }
  ]
}
```
**Notes:** Selecting an option usually advances the quiz. `columns` controls layout.

---

### options-multiple
**Purpose:** Multi-select question (checkbox-style).
**Properties:** `required_answer`, `columns`, `options`, `name`, `css_variables`
**Minimal example:**
```json
{
  "type": "options-multiple",
  "name": "diet_preferences",
  "options": [
    { "text": "Vegan", "value": "vegan" },
    { "text": "Keto", "value": "keto" }
  ]
}
```
**Notes:** Has `css_type: "options"`.

---

### options-images
**Purpose:** Single-choice options with image + label per option.
**Properties:** `options`, `name`
**Minimal example:**
```json
{
  "type": "options-images",
  "name": "body_type",
  "options": [
    { "text": "Slim", "image": "/img/slim.png", "value": "slim" }
  ]
}
```

---

### options-images-small
**Purpose:** Compact single-choice image options.
**Properties:** `options`, `name`
**Minimal example:**
```json
{ "type": "options-images-small", "name": "icon", "options": [] }
```

---

### options-multiple-images
**Purpose:** Multi-select options with images.
**Properties:** `required_answer`, `options`, `name`
**Minimal example:**
```json
{
  "type": "options-multiple-images",
  "name": "interests",
  "options": [
    { "text": "Yoga", "image": "/img/yoga.png", "value": "yoga" }
  ]
}
```

---

### options-audio
**Purpose:** Single-choice options each with an audio clip.
**Properties:** `columns`, `options`, `name`, `icon_type`, `css_variables`
**Minimal example:**
```json
{
  "type": "options-audio",
  "name": "sound_preference",
  "options": [
    { "text": "Rain", "audio": "/audio/rain.mp3", "value": "rain" }
  ]
}
```
**Notes:** Has `css_type: "options-audio"`.

---

### options-evaluation
**Purpose:** 1-5 rating scale question.
**Properties:** `hide_number`, `options`, `text_left`, `text_right`, `name`
**Minimal example:**
```json
{
  "type": "options-evaluation",
  "name": "energy_level",
  "text_left": "Low",
  "text_right": "High"
}
```

---

### text
**Purpose:** Text input field.
**Properties:** `label`, `placeholder`, `value`, `name`, `isAutofocus`, `required`, `isTextarea`, `callback`, `css_variables`
**Minimal example:**
```json
{ "type": "text", "name": "first_name", "label": "Your name", "required": true }
```
**Notes:** Has `css_type: "input"`. Set `isTextarea: true` for multiline.

---

### email
**Purpose:** Email input with domain validation.
**Properties:** `label`, `required`, `isAutofocus`, `placeholder`, `domains`, `name`, `callback`, `css_variables`
**Minimal example:**
```json
{ "type": "email", "name": "email", "label": "Your email", "required": true }
```
**Notes:** Has `css_type: "input"`. `domains` restricts allowed email domains.

---

### popup-email
**Purpose:** Email entry inside a modal popup.
**Properties:** `title`, `paragraph`, `label`, `placeholder`, `required`, `isAutofocus`, `domains`, `continue_button_text`, `error_message`
**Minimal example:**
```json
{
  "type": "popup-email",
  "title": "Enter your email",
  "continue_button_text": "Continue"
}
```

---

### password
**Purpose:** Password input field.
**Properties:** `label`, `placeholder`, `isAutofocus`, `required`, `name`, `eye`, `css_variables`
**Minimal example:**
```json
{ "type": "password", "name": "password", "label": "Password", "eye": true }
```
**Notes:** Has `css_type: "input"`. `eye` toggles a show-password button.

---

### number
**Purpose:** Numeric input.
**Properties:** `label`, `isAutofocus`, `placeholder`, `required`, `name`, `callback`, `css_variables`
**Minimal example:**
```json
{ "type": "number", "name": "age", "label": "Your age" }
```
**Notes:** Has `css_type: "input"`.

---

### date
**Purpose:** Native date input.
**Properties:** `label`, `placeholder`, `how_much_add_month`, `required`, `name`, `min_date`, `max_date`, `css_variables`
**Minimal example:**
```json
{ "type": "date", "name": "birthday", "label": "Date of birth" }
```
**Notes:** Has `css_type: "input"`.

---

### date-format
**Purpose:** Date entered via 3 dropdowns (day/month/year).
**Properties:** `label`, `required`, `date_format`, `placeholder_day`, `placeholder_month`, `placeholder_year`, `value`, `min_date`, `max_date`, `css_variables`
**Minimal example:**
```json
{ "type": "date-format", "label": "Date of birth", "date_format": "DMY" }
```
**Notes:** Has `css_type: "select"`.

---

### time-input
**Purpose:** Native time input.
**Properties:** `label`, `placeholder`, `required`, `step`, `value`, `name`, `css_variables`
**Minimal example:**
```json
{ "type": "time-input", "name": "bedtime", "label": "Bedtime" }
```
**Notes:** Has `css_type: "input"`.

---

### time-format
**Purpose:** Time entered via 2 dropdowns (hour/minute).
**Properties:** `label`, `required`, `placeholder_hour`, `placeholder_minute`, `value`, `name`, `css_variables`
**Minimal example:**
```json
{ "type": "time-format", "label": "Wake up time", "name": "wake" }
```
**Notes:** Has `css_type: "select"`.

---

### weight
**Purpose:** Weight input with kg/lbs unit toggle (tab style).
**Properties:** `required`, `name`, `isAutofocus`, `second`, `default_user_units_system`, `tab_text_style`, `default`, `min_kg`, `min_lbs`, `max_kg`, `max_lbs`, `placeholder_kg`, `placeholder_lbs`, `callback`, `css_variables`
**Minimal example:**
```json
{ "type": "weight", "name": "weight", "default_user_units_system": "metric" }
```
**Notes:** Has `css_type: "dimension-input"`.

---

### weight-scroller
**Purpose:** Scroll-picker weight input.
**Properties:** `required`, `name`, `isAutofocus`, `default_user_units_system`, `unit_label_metric`, `unit_label_imperial`, `default`, `default_lbs`, `min_kg`, `min_lbs`, `max_kg`, `max_lbs`, `callback`, `css_variables`
**Minimal example:**
```json
{ "type": "weight-scroller", "name": "weight", "default": 70 }
```
**Notes:** Has `css_type: "weight-scroller"`.

---

### height
**Purpose:** Height input with cm/ft-in unit toggle.
**Properties:** `required`, `name`, `isAutofocus`, `second`, `default`, `default_user_units_system`, `tab_text_style`, `min_ft`, `min_in`, `max_ft`, `max_in`, `min_cm`, `max_cm`, `placeholder_cm`, `placeholder_ft`, `placeholder_in`, `callback`, `css_variables`
**Minimal example:**
```json
{ "type": "height", "name": "height", "default_user_units_system": "metric" }
```
**Notes:** Has `css_type: "dimension-input"`.

---

### height-scroller
**Purpose:** Scroll-picker height input.
**Properties:** `required`, `name`, `isAutofocus`, `default_user_units_system`, `unit_label_metric`, `unit_label_imperial`, `default`, `default_ft`, `default_in`, `min_cm`, `max_cm`, `min_ft`, `min_in`, `max_ft`, `max_in`, `callback`, `css_variables`
**Minimal example:**
```json
{ "type": "height-scroller", "name": "height", "default": 170 }
```
**Notes:** Has `css_type: "height-scroller"`.

---

### number-scroller
**Purpose:** Scroll-picker numeric input.
**Properties:** `required`, `name`, `isAutofocus`, `min`, `max`, `default`, `label_text`, `callback`, `css_variables`
**Minimal example:**
```json
{ "type": "number-scroller", "name": "age", "min": 18, "max": 80, "default": 30 }
```
**Notes:** Has `css_type: "number-scroller"`.

---

### country
**Purpose:** Country autocomplete select.
**Properties:** `value`, `css_variables`
**Minimal example:**
```json
{ "type": "country" }
```
**Notes:** Has `css_type: "select-autocomplete"`.

---

### city
**Purpose:** Geo location (city) input.
**Properties:** `label`, `placeholder`, `name`, `isAutofocus`, `required`, `css_variables`
**Minimal example:**
```json
{ "type": "city", "name": "city", "label": "City" }
```
**Notes:** Has `css_type: "input"`.

---

### liking
**Purpose:** Tinder-style swipe like/dislike over a set of items.
**Properties:** `options`, `text_left`, `text_right`, `image_left`, `image_right`, `reverse`, `visible_btns`
**Minimal example:**
```json
{
  "type": "liking",
  "options": [
    { "text": "Yoga" },
    { "text": "Running" }
  ],
  "text_left": "No",
  "text_right": "Yes"
}
```

---

### range-slider
**Purpose:** Numeric range slider question.
**Properties:** `title`, `name`, `start_option`, `options`
**Minimal example:**
```json
{
  "type": "range-slider",
  "name": "activity_level",
  "title": "How active are you?",
  "start_option": 2,
  "options": [ "Low", "Medium", "High" ]
}
```

---

### range-4-variants
**Purpose:** 4-variant range/selector slider.
**Properties:** `variant1`, `variant2`, `variant3`, `variant4`, `textRight`, `textLeft`, `variantColorBackground`, `variantColorText`
**Minimal example:**
```json
{
  "type": "range-4-variants",
  "variant1": "Never", "variant2": "Rarely",
  "variant3": "Often", "variant4": "Always"
}
```

---

### text-range-slider
**Purpose:** Slider with textual options and start/end labels.
**Properties:** `title`, `name`, `start_option`, `start_content`, `end_content`, `options`
**Minimal example:**
```json
{
  "type": "text-range-slider",
  "name": "mood",
  "start_content": "Bad",
  "end_content": "Great",
  "options": ["Bad", "Okay", "Good", "Great"]
}
```

---

### sort-select
**Purpose:** Sortable select list.
**Properties:** `placeholder`, `required`, `options`
**Minimal example:**
```json
{
  "type": "sort-select",
  "placeholder": "Select priorities",
  "options": ["Sleep", "Energy", "Weight"]
}
```

---

### signature
**Purpose:** Canvas-based signature capture.
**Properties:** `required`
**Minimal example:**
```json
{ "type": "signature", "required": true }
```

---

### file-upload
**Purpose:** File upload field.
**Properties:** `url`, `callback`, `label`, `accept_types`, `required`, `name`
**Minimal example:**
```json
{
  "type": "file-upload",
  "name": "id_document",
  "label": "Upload ID",
  "accept_types": "image/*,application/pdf"
}
```

---

### required-checkbox
**Purpose:** Standalone required checkbox (e.g., consent).
**Properties:** `content`, `name`, `required`, `default`, `css_variables`
**Minimal example:**
```json
{
  "type": "required-checkbox",
  "name": "consent",
  "content": "I agree to the terms",
  "required": true
}
```
**Notes:** Has `css_type: "tos-check"`.

---

### spin-wheel
**Purpose:** Interactive spin-the-wheel prize selector.
**Properties:** `button_text`, `on_end`, `hide_button_on_spin`, `selected_segment`, `segment_1`, `segment_2`, `segment_3`, `segment_4`, `segment_5`, `segment_6`
**Minimal example:**
```json
{
  "type": "spin-wheel",
  "button_text": "Spin",
  "selected_segment": "3",
  "on_end": "next-screen",
  "segment_1": "50% off", "segment_2": "No prize",
  "segment_3": "10% off", "segment_4": "1 month free",
  "segment_5": "Try again", "segment_6": "Free trial"
}
```

---

### scratch-discount
**Purpose:** Scratch-card interaction that reveals a discount.
**Properties:** `scratch_image`, `scratch_color`, `reveal_text`, `on_end`
**Minimal example:**
```json
{
  "type": "scratch-discount",
  "scratch_color": "#FFD700",
  "reveal_text": "60% off",
  "on_end": "next-screen"
}
```

---

### translations
**Purpose:** Language / translations switcher.
**Properties:** `language_list_type`, `css_variables`
**Minimal example:**
```json
{ "type": "translations", "language_list_type": "short" }
```
**Notes:** Has `css_type: "select-autocomplete"`.
