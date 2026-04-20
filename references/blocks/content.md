# Content Blocks

All blocks also accept the common properties appended by the editor: `show_on_answer`, `answers_alignment`, `visible`, `style`, `class`, `attributes`, `📝 Internal note`. These are omitted from the per-block lists below.

Blocks with a `css_type` in the JS also accept a `css_variables` object for style tokens.

---

### title
**Purpose:** Headline text at the top of a screen.
**Properties:** `content`
**Minimal example:**
```json
{ "type": "title", "content": "What is your goal?" }
```
**Notes:** Plain text or HTML-capable string.

---

### paragraph
**Purpose:** Body paragraph text.
**Properties:** `content`
**Minimal example:**
```json
{ "type": "paragraph", "content": "Answer a few questions to personalize your plan." }
```

---

### sub-title
**Purpose:** Secondary subtitle between title and content.
**Properties:** `content`
**Minimal example:**
```json
{ "type": "sub-title", "content": "Tell us a bit about yourself" }
```

---

### sub-title-gray
**Purpose:** Muted / gray-colored subtitle variant.
**Properties:** `content`
**Minimal example:**
```json
{ "type": "sub-title-gray", "content": "Optional — helps us personalize" }
```

---

### image
**Purpose:** Static image rendered from a URL.
**Properties:** `src`
**Minimal example:**
```json
{ "type": "image", "src": "/img/hero.png" }
```

---

### video
**Purpose:** Video player.
**Properties:** `src`, `attrs`, `fullscreen_adaptable`, `show_controls`, `on_video_end`, `click_to_play_pause`
**Minimal example:**
```json
{ "type": "video", "src": "/video/intro.mp4", "show_controls": true }
```
**Notes:** `on_video_end` can trigger navigation; `attrs` is a dict of native video attributes.

---

### audio
**Purpose:** Audio player with optional elapsed-time display.
**Properties:** `content`, `src`, `show_time`
**Minimal example:**
```json
{ "type": "audio", "src": "/audio/sample.mp3", "content": "Intro narration" }
```

---

### button
**Purpose:** Primary "Next" button advancing the quiz.
**Properties:** `content`, `icon`, `attrs`, `css_variables`
**Minimal example:**
```json
{ "type": "button", "content": "Continue" }
```
**Notes:** Has `css_type: "button"` — style via `css_variables`.

---

### button-link
**Purpose:** Button that opens an external URL (no quiz navigation).
**Properties:** `content`, `url`, `css_variables`
**Minimal example:**
```json
{ "type": "button-link", "content": "Learn more", "url": "https://example.com" }
```
**Notes:** Has `css_type: "button"`.

---

### html
**Purpose:** Arbitrary HTML snippet rendered inline.
**Properties:** `content`, `attributes`
**Minimal example:**
```json
{ "type": "html", "content": "<div class='note'>Hello</div>" }
```

---

### js-script
**Purpose:** Inline JavaScript executed when the screen renders.
**Properties:** `content`
**Minimal example:**
```json
{ "type": "js-script", "content": "console.log('screen shown');" }
```

---

### list
**Purpose:** Bulleted or animated list content.
**Properties:** `content`, `duration`, `show-condition`
**Minimal example:**
```json
{ "type": "list", "content": "• Item one\n• Item two" }
```
**Notes:** `duration` is used when list items animate in sequence.

---

### graph
**Purpose:** Two-line comparison graph (typical "before/after" projection).
**Properties:** `lines_count`, `graph_direction`, `zero_point`, `line_1_colors`, `line_1_background`, `line_1_point`, `line_1_text`, `line_1_text_style`, `line_2_colors`, `line_2_background`, `line_2_point`, `line_2_text`, `line_2_text_style`, `wavy_line`, `wavy_colors`, `wavy_background`, `axis_x`, `axis_x_color`, `axis_y`, `axis_y_color`, `axis_y_position`
**Minimal example:**
```json
{
  "type": "graph",
  "lines_count": 2,
  "line_1_text": "Without plan",
  "line_2_text": "With plan"
}
```

---

### graph-new
**Purpose:** Beta graph variant with symmetric top/down lines.
**Properties:** `set_lines`, `top_zero_point`, `down_zero_point`, `top_down_1_colors`, `down_top_1_colors`, `top_down_1_background`, `down_top_1_background`, `top_line_1_point`, `down_line_1_point`, `top_down_2_colors`, `down_top_2_colors`, `top_down_2_background`, `down_top_2_background`, `top_line_2_point`, `down_line_2_point`, `top_wavy_colors`, `top_wavy_background`, `axis_x`, `axis_x_color`, `axis_y`, `axis_y_color`, `axis_y_position`
**Minimal example:**
```json
{ "type": "graph-new", "set_lines": 2 }
```
**Notes:** Marked Beta in the title.

---

### answer-hint
**Purpose:** Small typing-style hint shown above/below an input.
**Properties:** `content`
**Minimal example:**
```json
{ "type": "answer-hint", "content": "Start typing to see suggestions" }
```

---

### background-draggable
**Purpose:** Draggable background element for custom interactions.
**Properties:** `content`
**Minimal example:**
```json
{ "type": "background-draggable", "content": "..." }
```
