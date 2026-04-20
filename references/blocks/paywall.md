# Paywall Blocks

Common implicit properties (omitted below): `show_on_answer`, `answers_alignment`, `visible`, `style`, `class`, `attributes`, `📝 Internal note`.

Blocks with a `css_type` accept a `css_variables` object for style tokens.

Several paywall blocks have `maxCount: 1`, meaning only one instance is allowed per screen (noted per block).

---

### prices-list
**Purpose:** Selectable list of subscription price plans.
**Properties:** `comparison-period`, `list_position`, `period-interval`, `selected_price`, `prices_override`, `price_content`, `button_text`, `pay_button_onclick`, `more_button_text`, `price_url`
**Minimal example:**
```json
{
  "type": "prices-list",
  "selected_price": "{selected_price_id}",
  "button_text": "Start my plan"
}
```
**Notes:** Ties into the project's configured prices; `pay_button_onclick` often targets a payment form id.

---

### pay-button
**Purpose:** Primary pay/purchase button wired to a checkout form.
**Properties:** `content`, `pay_button_onclick`, `css_variables`
**Minimal example:**
```json
{ "type": "pay-button", "content": "Pay now", "pay_button_onclick": "payment-form" }
```
**Notes:** Has `css_type: "button"`.

---

### button-inline
**Purpose:** Normal inline button variant used inside paywall layouts.
**Properties:** `content`, `attrs`, `css_variables`
**Minimal example:**
```json
{ "type": "button-inline", "content": "Continue" }
```
**Notes:** Has `css_type: "button"`.

---

### button-after-pay
**Purpose:** Post-purchase continue button that links forward.
**Properties:** `content`, `url`, `css_variables`
**Minimal example:**
```json
{ "type": "button-after-pay", "content": "Continue", "url": "/welcome" }
```
**Notes:** Has `css_type: "button"`.

---

### payment-accordion
**Purpose:** Accordion selector for multiple payment methods.
**Properties:** `options`
**Minimal example:**
```json
{
  "type": "payment-accordion",
  "options": [
    { "method": "card" },
    { "method": "paypal" }
  ]
}
```

---

### personalization-block
**Purpose:** Renders the user's previously selected goals/answers.
**Properties:** `blocks`
**Minimal example:**
```json
{ "type": "personalization-block", "blocks": [ "goal", "diet_preferences" ] }
```

---

### express-checkout
**Purpose:** Stripe wallets express checkout (Apple Pay / Google Pay / PayPal).
**Properties:** `Fallback Button Text`, `Other payment methods Button Text`, `pay_button_onclick`, `apple_pay_product_info`, `request_shipping`, `phoneNumberRequired`, `billingAddressRequired`, `oncancel`, `oncancel_url`, `options`, `payment_failed_actions`
**Minimal example:**
```json
{
  "type": "express-checkout",
  "Fallback Button Text": "Claim my plan",
  "pay_button_onclick": "payment-form"
}
```
**Notes:** `maxCount: 1` — only one per screen.

---

### stripe-form
**Purpose:** Stripe Checkout card form (full Stripe Elements form).
**Properties:** `add_email_field`, `add_name_field`, `Submit Button Text`, `auto_fill_billing_from_ip`, `custom_terms`, `payment_failed_actions`, `form-options`, `form-appearance`, `form-mode`
**Minimal example:**
```json
{
  "type": "stripe-form",
  "Submit Button Text": "Pay",
  "add_email_field": true
}
```
**Notes:** `maxCount: 1`.

---

### stripe-embedded-form
**Purpose:** Stripe's hosted embedded checkout form.
**Properties:** (none in `properties` array — only common props)
**Minimal example:**
```json
{ "type": "stripe-embedded-form" }
```

---

### stripe-address-element
**Purpose:** Stripe Address Element for billing/shipping collection.
**Properties:** `address-element-options`
**Minimal example:**
```json
{
  "type": "stripe-address-element",
  "address-element-options": { "mode": "billing" }
}
```
**Notes:** `maxCount: 1`.

---

### stripe-payment-request-button
**Purpose:** Stripe Apple Pay / Payment Request button.
**Properties:** `applePayNotAvailableBehavior`, `content`, `addApplePayText`, `Other payment methods Button Text`, `addApplePayStyling`, `pay_button_onclick`, `oncancel`, `oncancel_url`, `apple_pay_product_info`, `request_shipping`, `phoneNumberRequired`, `requestPayerEmail`, `requestPayerName`, `payment_failed_actions`, `css_variables`
**Minimal example:**
```json
{
  "type": "stripe-payment-request-button",
  "content": "Continue with payment",
  "pay_button_onclick": "payment-form"
}
```
**Notes:** Has `css_type: "button"`.

---

### google-pay-button
**Purpose:** Stripe-backed Google Pay button.
**Properties:** `googlePayNotAvailableBehavior`, `content`, `addGooglePayText`, `Other payment methods Button Text`, `addGooglePayStyling`, `pay_button_onclick`, `oncancel`, `oncancel_url`, `request_shipping`, `phoneNumberRequired`, `requestPayerEmail`, `requestPayerName`, `payment_failed_actions`, `css_variables`
**Minimal example:**
```json
{
  "type": "google-pay-button",
  "content": "Continue",
  "pay_button_onclick": "payment-form"
}
```
**Notes:** Has `css_type: "button"`.

---

### paypal-button
**Purpose:** PayPal smart button.
**Properties:** `onlyPaypal`
**Minimal example:**
```json
{ "type": "paypal-button", "onlyPaypal": false }
```

---

### paddle-form
**Purpose:** Paddle checkout form.
**Properties:** `paddle-form-settings`
**Minimal example:**
```json
{ "type": "paddle-form", "paddle-form-settings": { "theme": "light" } }
```
**Notes:** `maxCount: 1`.

---

### primer-form
**Purpose:** Primer checkout form.
**Properties:** `form-options`, `payment_failed_actions`
**Minimal example:**
```json
{ "type": "primer-form" }
```
**Notes:** `maxCount: 1`.

---

### hubx-form
**Purpose:** Hubx checkout form.
**Properties:** `form-options`, `payment_failed_actions`
**Minimal example:**
```json
{ "type": "hubx-form" }
```
**Notes:** `maxCount: 1`.

---

### solidgate-form
**Purpose:** Solidgate checkout form.
**Properties:** `form-options`, `formStyles`, `formParams`
**Minimal example:**
```json
{ "type": "solidgate-form" }
```
**Notes:** `maxCount: 1`. `formStyles` and `formParams` forward Solidgate SDK options.

---

### billerix-form
**Purpose:** Billerix checkout form.
**Properties:** (none in `properties` array — only common props)
**Minimal example:**
```json
{ "type": "billerix-form" }
```
**Notes:** `maxCount: 1`.

---

### one-click-pay-button
**Purpose:** Upsell one-click purchase button using an existing payment method.
**Properties:** `price_id`, `paypal_price_id`, `label`, `upsell_failed_action`, `upsell_failed_popup_id`, `upsell_failed_js_callback`, `upsell_failed_redirect_url`, `success_message`, `success_message_type`, `success_message_seconds`, `show_loading_overlay`, `css_variables`
**Minimal example:**
```json
{
  "type": "one-click-pay-button",
  "label": "Add to my plan",
  "price_id": "price_upsell_a"
}
```
**Notes:** Has `css_type: "button"`.

---

### sale-timer
**Purpose:** Promo-code sale timer showing original vs. discounted prices.
**Properties:** `sale_old`, `sale`, `user_old`, `user`, `time`, `on_timer_end_action`, `on_timer_end_popup_id`, `on_timer_end_js_callback`, `on_timer_end_redirect_url`
**Minimal example:**
```json
{
  "type": "sale-timer",
  "sale_old": "$99", "sale": "$49",
  "time": 600,
  "on_timer_end_action": "nothing"
}
```
**Notes:** `time` is the countdown length (seconds).

---

### timer-sticky
**Purpose:** Sticky-top countdown timer with optional CTA.
**Properties:** `content`, `time`, `on_timer_end_action`, `on_timer_end_popup_id`, `on_timer_end_js_callback`, `on_timer_end_redirect_url`, `pay_button_onclick`, `Button text`
**Minimal example:**
```json
{
  "type": "timer-sticky",
  "content": "Your discount expires in",
  "time": 900,
  "Button text": "Claim now"
}
```

---

### block-back-time-counter
**Purpose:** Plain countdown timer block.
**Properties:** `content`, `time`, `on_timer_end_action`, `on_timer_end_popup_id`, `on_timer_end_js_callback`, `on_timer_end_redirect_url`
**Minimal example:**
```json
{ "type": "block-back-time-counter", "content": "Offer ends in", "time": 600 }
```

---

### tos-check
**Purpose:** Terms-of-service / privacy checkbox.
**Properties:** `content`
**Minimal example:**
```json
{
  "type": "tos-check",
  "content": "By purchasing, you agree to our Terms and Privacy Policy."
}
```
**Notes:** `maxCount: 1`.

---

### checkout-summary
**Purpose:** Order summary showing original price, discount, and total.
**Properties:** `content`, `original_price_text`, `discount_text`, `total_text`
**Minimal example:**
```json
{
  "type": "checkout-summary",
  "original_price_text": "Subtotal",
  "discount_text": "Discount",
  "total_text": "Total"
}
```

---

### safe-checkout-banners
**Purpose:** Payment system logos / trust banners.
**Properties:** (none in `properties` array — only common props)
**Minimal example:**
```json
{ "type": "safe-checkout-banners" }
```

---

### powered-stripe
**Purpose:** "Powered by Stripe" badge.
**Properties:** (none in `properties` array — only common props)
**Minimal example:**
```json
{ "type": "powered-stripe" }
```

---

### payment-terms
**Purpose:** Small legal payment-terms text.
**Properties:** `content`
**Minimal example:**
```json
{ "type": "payment-terms", "content": "Auto-renews. Cancel anytime." }
```

---

### before-after-animated
**Purpose:** Before/after image reveal with arrow animation.
**Properties:** `show-condition`, `content`
**Minimal example:**
```json
{ "type": "before-after-animated", "content": { "before": "/b.png", "after": "/a.png" } }
```
