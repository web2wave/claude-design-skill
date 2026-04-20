# `window.w2w` API Reference

The `w2w` global object is the runtime API available inside every Web2Wave quiz and
paywall. Use it from JS Code blocks, HTML blocks (`<script>` tags), and Custom JS
hooks. All methods are synchronous unless a callback is documented.

See also:
- [conditional-logic.md](./conditional-logic.md) — for choosing screens declaratively
- [common-patterns.md](./common-patterns.md) — real-world recipes that combine these calls

---

## Navigation

### `w2w.moveToNextScreen()`

Advance to the next screen in the quiz flow.

```javascript
w2w.moveToNextScreen();
```

### `w2w.moveToScreen(screen_id)`

Jump to a specific screen by its ID.

```javascript
w2w.moveToScreen("welcome");
w2w.moveToScreen("screen-abc123");
```

### `w2w.moveToPreviousScreen()`

Go back one screen in history.

```javascript
w2w.moveToPreviousScreen();
```

---

## Properties (user data)

### `w2w.get(key, defaultValue)`

Read a saved user property. Returns `defaultValue` when the key is missing.

```javascript
const email = w2w.get('email', '');
const score = w2w.get('score', 0);
const answers = JSON.parse(w2w.get('quiz_answers', '{}'));
```

### `w2w.set(key, value, callback)`

Write a user property. Persists across screens and is accessible in conditional
logic. Pass an optional callback to run after save.

```javascript
w2w.set('user_preference', 'dark_mode');
w2w.set('score', 95);

w2w.set('api_token', 'abc123', function () {
  w2w.moveToNextScreen();
});
```

### `w2w.setUserProperty(key, value, callback)`

Alias for `set` that also pushes the property to connected analytics platforms
(Amplitude, PostHog, Mixpanel). Keys named `email` are mirrored to a cookie.

```javascript
w2w.setUserProperty('user_level', 'premium', function () {
  console.log('Property synced');
});
```

### `w2w.setUserProperties(properties, callback)`

Batch variant of `setUserProperty` — more efficient than multiple calls because
all values ship to the backend in one request.

```javascript
w2w.setUserProperties({
  user_level: 'premium',
  subscription_type: 'annual',
  age: 25,
}, function () {
  console.log('All properties set');
});
```

---

## Events

### `w2w.logEvent(event, event_properties)`

Send a custom analytics event.

```javascript
w2w.logEvent('Button Clicked');

w2w.logEvent('Purchase Completed', {
  product_id: '123',
  price: 29.99,
  currency: 'USD',
});
```

### `w2w.onEvent(eventName, callback)`

Listen for analytics events. Use `"*"` to catch everything.

```javascript
// Specific event
w2w.onEvent('Purchase', function (eventProperties) {
  console.log('Purchase:', eventProperties);
});

// Wildcard — callback receives (eventProperties, eventName)
w2w.onEvent('*', function (eventProperties, eventName) {
  console.log(eventName, eventProperties);
});
```

Listeners run **before** events ship to analytics platforms, so you can modify
or log them locally first.

### `w2w.onSet(property, callback)`

Listen for property writes (from `set`, `setUserProperty`, `setUserProperties`).
Callback receives `(value, key)`. Use `"*"` to listen to all writes.

```javascript
w2w.onSet('email', function (value, key) {
  console.log('Email set to', value);
});

w2w.onSet('*', function (value, key) {
  console.log(key, '=', value);
});
```

---

## UI

### `w2w.showToast(message, type, time)`

Show a toast banner. `type` is `'success'` (default) or `'error'`. `time` is
seconds (default `10`). `\n` in `message` becomes `<br>`.

```javascript
w2w.showToast('Saved!', 'success', 5);
w2w.showToast('Something went wrong', 'error');
w2w.showToast('Hello');
```

### `w2w.hideToast()`

Dismiss the current toast immediately.

```javascript
w2w.hideToast();
```

### `w2w.showPopup(config)`

Show a modal popup with a title, HTML content, and action buttons. Each button
may have `action` as a single function or an array of functions.

```javascript
w2w.showPopup({
  title: 'Save Changes',
  content: '<h1>Do you want to save your changes?</h1>',
  buttons: [
    { text: 'Cancel',   action: () => w2w.hidePopup(), style: 'popup-btn-secondary' },
    { text: 'Continue', action: [() => saveData(), () => w2w.hidePopup()] },
  ],
});
```

### `w2w.hidePopup()`

Close the currently open popup.

```javascript
w2w.hidePopup();
```

### `w2w.showFullscreenOverlay(html, time, callback)`

Display an arbitrary HTML overlay for `time` seconds (default `3`). `callback`
fires when the overlay closes.

```javascript
w2w.showFullscreenOverlay(
  '<h1>Welcome!</h1><p>Loading your plan…</p>',
  5,
  function () { console.log('Overlay closed'); }
);

w2w.showFullscreenOverlay("<div class='loading'>Loading...</div>");
```

### `w2w.copyToClipboard(text, callback)`

Copy text to the clipboard. Optional callback runs on success.

```javascript
w2w.copyToClipboard('Hello World!', function () {
  w2w.showToast('Copied!');
});
```

---

## Units (converters)

Utility helpers for weight, height, and BMI. All inputs/outputs are numbers.

### `w2w.lbsToKg(lbs)` / `w2w.kgToLbs(kg)`

```javascript
const kg = w2w.lbsToKg(180);    // 81.64...
const lbs = w2w.kgToLbs(82);    // 180.77...
```

### `w2w.feetInchesToCm(feet, inches)` / `w2w.cmToFeetInches(cm)`

```javascript
const cm = w2w.feetInchesToCm(5, 10);     // 177.8
const { feet, inches } = w2w.cmToFeetInches(178);
```

### `w2w.calculateBMI(weightKg, heightCm)`

```javascript
const bmi = w2w.calculateBMI(82, 178); // ~25.88
```

### `w2w.getBMILevel(bmi)`

Returns a descriptive level (`Underweight`, `Normal`, `Overweight`, `Obese`, …)
for the given BMI number.

```javascript
const level = w2w.getBMILevel(w2w.calculateBMI(82, 178));
w2w.set('bmi_level', level);
```

---

## Globals that pair with `w2w`

- `window.answers` — a live map of `screen_id → user answer`. Read-only.
- `window.user_properties` — the full store (including `exp_*`, `user_location.*`).
- `window.user_id`, `window.quiz_id` — identifiers for API calls.
- `AnalyticsManager` — lower-level analytics bus; `w2w.logEvent` and `w2w.onEvent`
  are thin wrappers. Use `AnalyticsManager.on('Stripe submit error', …)` for
  events the `w2w` wrapper does not expose (see [common-patterns.md](./common-patterns.md)).
