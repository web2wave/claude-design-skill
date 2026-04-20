# Structures Blocks

Common implicit properties (omitted below): `show_on_answer`, `answers_alignment`, `visible`, `style`, `class`, `attributes`, `📝 Internal note`.

Blocks with a `css_type` accept a `css_variables` object for style tokens.

---

### container
**Purpose:** Layout container grouping child blocks with column/spacing control.
**Properties:** `columns`, `horizontal_spacing`, `vertical_spacing`, `width`, `content`
**Minimal example:**
```json
{
  "type": "container",
  "columns": 2,
  "content": [
    { "type": "title", "content": "Left" },
    { "type": "title", "content": "Right" }
  ]
}
```
**Notes:** `content` holds nested blocks. `cannotChangeType` is set — type cannot be swapped in the editor.

---

### columns
**Purpose:** Columns layout with child blocks (legacy; hidden in UI, prefer `container`).
**Properties:** `content`
**Minimal example:**
```json
{ "type": "columns", "content": [ /* child blocks */ ] }
```
**Notes:** Marked `hidden: true` in the editor — use `container` for new quizzes.

---

### review
**Purpose:** Review card with star rating.
**Properties:** `image`, `title`, `content`, `name`, `star_rating`
**Minimal example:**
```json
{
  "type": "review",
  "name": "Jane D.",
  "title": "Life-changing",
  "content": "Great experience",
  "star_rating": 5
}
```

---

### review-card
**Purpose:** Expert review card with image + name + quote.
**Properties:** `image`, `content`, `name`
**Minimal example:**
```json
{
  "type": "review-card",
  "name": "Dr. Smith",
  "image": "/img/expert.jpg",
  "content": "A solid approach."
}
```

---

### review-fb
**Purpose:** Facebook-styled review card.
**Properties:** `name`, `date`, `comment`, `image`, `app_name`
**Minimal example:**
```json
{
  "type": "review-fb",
  "name": "Alex", "date": "Mar 10", "app_name": "MyApp",
  "comment": "Loved it!"
}
```

---

### twitter-review
**Purpose:** Twitter-styled review with counts.
**Properties:** `name`, `username`, `image`, `comment_count`, `retweet_count`, `likes_count`, `comment`
**Minimal example:**
```json
{
  "type": "twitter-review",
  "name": "Alex", "username": "@alex",
  "comment": "Amazing!",
  "likes_count": 120
}
```

---

### slider-results
**Purpose:** Image + title + text carousel (swiper).
**Properties:** `hide_header`, `delay`, `content`
**Minimal example:**
```json
{
  "type": "slider-results",
  "content": [
    { "image": "/img/r1.png", "title": "Result 1", "text": "..." }
  ]
}
```

---

### faq-question
**Purpose:** Expandable FAQ item.
**Properties:** `title`, `content`, `show-condition`
**Minimal example:**
```json
{ "type": "faq-question", "title": "Can I cancel?", "content": "Yes, anytime." }
```

---

### customers-joined
**Purpose:** "N customers joined" social proof widget.
**Properties:** `title`, `customers`
**Minimal example:**
```json
{
  "type": "customers-joined",
  "title": "2M+ people joined",
  "customers": [ "/img/u1.png", "/img/u2.png" ]
}
```

---

### lottie
**Purpose:** Lottie animation player.
**Properties:** `src`, `options`
**Minimal example:**
```json
{
  "type": "lottie",
  "src": "/projects/templates/lottie-sample.json",
  "options": { "loop": true, "autoplay": true }
}
```

---

### toggle
**Purpose:** On/off toggle switch.
**Properties:** `label`, `name`, `default`, `js_callback`
**Minimal example:**
```json
{ "type": "toggle", "name": "notifications", "label": "Email me updates", "default": true }
```

---

### paywall-selector
**Purpose:** Trial/price selector (used near paywalls).
**Properties:** `content`, `selected_index`, `options`
**Minimal example:**
```json
{
  "type": "paywall-selector",
  "selected_index": 1,
  "options": [
    { "label": "7-day trial", "price_id": "price_a" },
    { "label": "No trial", "price_id": "price_b" }
  ]
}
```

---

### subscriptions-list
**Purpose:** Displays the current user's subscriptions.
**Properties:** (none in `properties` array — only common props)
**Minimal example:**
```json
{ "type": "subscriptions-list" }
```

---

### update-subscription-button
**Purpose:** Button to switch the user to a new subscription price.
**Properties:** `price_id`, `subscription_id`, `label`, `success_action`, `success_action_url`, `upsell_failed_action`, `upsell_failed_popup_id`, `upsell_failed_js_callback`, `upsell_failed_redirect_url`, `success_message`, `success_message_type`, `success_message_seconds`, `css_variables`
**Minimal example:**
```json
{
  "type": "update-subscription-button",
  "label": "Switch to yearly",
  "price_id": "price_yearly",
  "subscription_id": "{subscription_id}"
}
```
**Notes:** Has `css_type: "button"`.

---

### cancel-subscription-button
**Purpose:** Button to cancel the user's subscription.
**Properties:** `content`, `subscription_id`, `cancel_at_period_end`, `cancel_success_action`, `cancel_success_js_callback`, `cancel_success_url`, `css_variables`
**Minimal example:**
```json
{
  "type": "cancel-subscription-button",
  "content": "Cancel subscription",
  "subscription_id": "{subscription_id}"
}
```
**Notes:** Has `css_type: "button"`.

---

### download-app-banners
**Purpose:** App Store / Google Play / QR code banners for app downloads.
**Properties:** `download_app_mode`, `img_appstore`, `img_googleplay`, `qr_code_text`, `app_store_link`, `google_play_link`, `web_link`
**Minimal example:**
```json
{
  "type": "download-app-banners",
  "app_store_link": "https://apps.apple.com/...",
  "google_play_link": "https://play.google.com/..."
}
```

---

### send-download-link
**Purpose:** Button that emails the app download link to the user.
**Properties:** `content`, `css_variables`
**Minimal example:**
```json
{ "type": "send-download-link", "content": "Send me the app link" }
```
**Notes:** Has `css_type: "button"`.

---

### redirect-url
**Purpose:** Automatically redirects to a URL after an optional delay.
**Properties:** `url`, `delay`
**Minimal example:**
```json
{ "type": "redirect-url", "url": "https://example.com", "delay": 3000 }
```
**Notes:** `delay` is in milliseconds.
