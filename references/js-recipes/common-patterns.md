# Common JS patterns

Copy-pasteable recipes. Drop into a `js-script` block's `content` (bare JS) or an `html` block's `content` wrapped in `<script>`.

---

## Countdown timer in the header

```html
<script>
(function () {
  const KEY = "timer-end-ms";
  const DURATION_MS = 10 * 60 * 1000;  // 10 minutes
  let end = parseInt(localStorage.getItem(KEY) || "0", 10);
  if (!end || end < Date.now()) {
    end = Date.now() + DURATION_MS;
    localStorage.setItem(KEY, end);
  }

  const el = document.createElement("div");
  el.style.cssText = "position:absolute;top:14px;right:14px;color:#ff3355;font-weight:700;";
  document.querySelector(".quiz__topbar")?.appendChild(el);

  (function tick() {
    const r = Math.max(0, Math.floor((end - Date.now()) / 1000));
    const m = Math.floor(r / 60), s = r % 60;
    el.textContent = m + ":" + String(s).padStart(2, "0");
    if (r > 0) setTimeout(tick, 1000); else localStorage.removeItem(KEY);
  })();
})();
</script>
```

**Gotchas:** localStorage persists across reloads — good for "real" timers, bad if you want a fresh start per visit (clear the key in `on_enter`).

---

## Lottie animation control

```javascript
const $lottie = $('[data-lottie-src]').first();
const anim = $lottie.data('lottie-object');
if (anim) {
  anim.setSpeed(1);
  anim.play();
  anim.addEventListener('complete', () => w2w.moveToNextScreen());
}
```

**Gotchas:** Set `loop: false` in the Lottie block options when listening for `complete`. `$el.data('lottie-object')` works, `$el.attr('data-lottie-object')` does not.

---

## Custom popup

```javascript
w2w.showPopup({
  title: "Leaving so soon?",
  content: "<p>Get 20% off if you stick around.</p>",
  buttons: [
    { text: "Continue", action: () => w2w.hidePopup(), style: "popup-btn-secondary" },
    { text: "Claim 20%", action: [
      () => w2w.setUserProperty("coupon", "STAY20"),
      () => w2w.hidePopup(),
      () => w2w.moveToScreen("paywall-discounted")
    ] }
  ]
});
```

**Gotchas:** `action` can be a function or an array of functions (run in order). Always end with `hidePopup()` or navigation.

---

## External API call → save answer

```javascript
const email = w2w.get("email", "");
if (!email) { w2w.moveToNextScreen(); return; }

fetch("https://api.example.com/enrich", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ email })
})
  .then(r => r.json())
  .then(data => {
    w2w.set("external_user_id", data.id);
    w2w.setUserProperty("segment", data.segment);
    w2w.moveToNextScreen();
  })
  .catch(() => {
    w2w.showToast("Couldn't reach server", "error");
    w2w.moveToNextScreen();  // don't dead-end the user
  });
```

**Gotchas:** CORS must allow the quiz domain. Always call `moveToNextScreen()` even on error — failed fetches should never block the funnel.

---

## Send purchase event with test price

Bind to paywall post-purchase. Pulls price from DOM if test mode overrode it.

```javascript
const priceText = document.querySelector(".prices-list__item--selected .price")?.innerText || "0";
const price = parseFloat(priceText.replace(/[^\d.]/g, "")) || 0;

AnalyticsManager.logEvent("Purchase", {
  value: price,
  currency: "USD",
  product_id: w2w.get("selected_plan", "unknown")
});
```

**Gotchas:** `AnalyticsManager` is injected by Web2Wave, not the same as `w2w.logEvent()`. Use `AnalyticsManager` for pixel/GA/FB Purchase events so they conform to standard event schemas.

---

## Redirect to paywall based on answers

Set in **Quiz Settings → Custom JS function to execute before Quiz finish**:

```javascript
function (answers, callback) {
  const map = {
    "lose-weight":   "/pw/weight-loss",
    "build-muscle":  "/pw/muscle",
    "eat-healthy":   "/pw/nutrition"
  };
  const target = map[answers.goal];
  if (target) { location.href = target; return; }
  callback();  // fall through to default paywall
}
```

**Gotchas:** Call `callback()` if you DON'T navigate; omit it if you DO. Forgetting to call it on the fall-through branch will stall the quiz.

---

## Custom font

**Custom CSS tab** (not JS):

```css
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;600;700&display=swap');

body, .quiz {
  font-family: "Manrope", -apple-system, sans-serif;
}
```

For self-hosted fonts, upload to **Files** first, then:

```css
@font-face {
  font-family: "Brand";
  src: url("/projects/<slug>/Brand-Regular.woff2") format("woff2");
  font-weight: 400;
  font-display: swap;
}
```

**Gotchas:** Use `font-display: swap` to avoid invisible text during font load. Only preload the 1–2 weights you actually use.

---

## Callback before quiz ends (send answers to external API)

**Quiz Settings → Custom JS function to execute before Quiz finish**:

```javascript
function (answers, callback) {
  fetch("https://api.mycrm.com/leads", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "Authorization": "Bearer " + QUIZ_CRM_TOKEN  // set via env/build
    },
    body: JSON.stringify({ source: "quiz-v1", answers })
  })
    .then(r => r.json())
    .then(data => {
      if (data.user_id) AnalyticsManager.setUserProperty("crm_id", data.user_id);
    })
    .finally(() => callback());  // ALWAYS call, even on error
}
```

**Gotchas:** Use `.finally()` to guarantee `callback()` runs. Forgetting blocks the paywall from loading.

---

## Hints on user answers

```javascript
// Put in a js-script block AFTER the options-multiple block
w2w.onSet("allergies", (value) => {
  if (value.includes("nuts")) {
    w2w.showToast("We'll exclude nuts from your plan", "success", 4);
  }
});
```

**Gotchas:** `onSet` fires whenever the answer changes, including when the user flips selections. Debounce or check previous value if you show toasts for every flip.

---

## Move Next button above keyboard (iOS)

```html
<script>
(function () {
  const $btn = $(".quiz__next-button");
  function reposition() {
    const active = document.activeElement;
    if (active && /INPUT|TEXTAREA/.test(active.tagName)) {
      $btn.css({ position: "fixed", bottom: "20px", left: 0, right: 0, zIndex: 9999 });
    } else {
      $btn.css({ position: "", bottom: "", left: "", right: "", zIndex: "" });
    }
  }
  document.addEventListener("focusin", reposition);
  document.addEventListener("focusout", reposition);
})();
</script>
```

**Gotchas:** iOS Safari virtual keyboard doesn't resize `window`; this workaround uses focus events instead of viewport math.

---

## Payment terms block (auto-generated)

The `payment-terms` block generates legally-compliant subscription terms from the selected price in `prices-list`. Normally no JS needed. If you must customize:

```javascript
// Override the rendered text
w2w.onEvent("Price Selected", (ev) => {
  const terms = `By tapping pay, you'll be charged $${ev.price} every ${ev.interval}. Cancel anytime in settings.`;
  document.querySelector(".payment-terms").textContent = terms;
});
```

**Gotchas:** The default block is localized into 40+ languages; your custom override loses that.

---

## Handle Stripe submit errors

```javascript
w2w.onEvent("Stripe Submit Error", (ev) => {
  w2w.showToast(`Payment failed: ${ev.message}`, "error", 8);
  w2w.logEvent("Payment Retry Shown", { reason: ev.code });
});
```

**Gotchas:** Event names are capitalized and spaced. Attach the listener early (first screen) so it's ready when the paywall loads.

---

## Link cloaking (force a specific quiz ID)

Append `?force_quiz_id=<id>` to any quiz URL to override which quiz renders. Cookies persist the choice for 120 minutes. Useful for ad compliance (show one flow to reviewers, another to users).

No JS needed — it's built into the runtime.

**Gotchas:** Clear cookies on `force_quiz_id=0` if you need to un-force during testing.

---

## Utility: read all answers into one object

```javascript
const all = {};
document.querySelectorAll("[data-screen-id]").forEach(el => {
  const id = el.getAttribute("data-screen-id");
  all[id] = w2w.get(id, null);
});
console.log(all);
```

Useful during debugging to see everything the user has answered so far.
