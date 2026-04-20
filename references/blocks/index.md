# Block Index (all categories)

Every block has an implicit `type` field matching the key. All blocks also accept these common properties (auto-appended in the editor):
`show_on_answer`, `answers_alignment`, `visible`, `style`, `class`, `attributes`, `📝 Internal note`.

Blocks whose JS has `css_type` also accept a `css_variables` object for style tokens.

Load the per-category file for full property lists and examples.

## Content
- **title** (Content) — Headline/title text block.
- **paragraph** (Content) — Plain paragraph text block.
- **sub-title** (Content) — Secondary subtitle text.
- **sub-title-gray** (Content) — Muted/gray subtitle text.
- **image** (Content) — Static image from a URL.
- **video** (Content) — Video player with playback controls.
- **audio** (Content) — Audio player with optional time display.
- **button** (Content) — Primary "Next" navigation button.
- **button-link** (Content) — Button that navigates to a URL.
- **html** (Content) — Raw HTML content.
- **js-script** (Content) — Inline JavaScript snippet that runs on screen load.
- **list** (Content) — Bulleted list content.
- **graph** (Content) — Two-line graph with configurable colors/axes.
- **graph-new** (Content) — Beta graph variant with top/down lines.
- **answer-hint** (Content) — Typing hint prompting the user to answer.
- **background-draggable** (Content) — Draggable background element.

## Questions
- **options** (Questions) — Single-choice list with optional icons and columns.
- **options-multiple** (Questions) — Multi-select list of options.
- **options-images** (Questions) — Single-choice with image+label options.
- **options-images-small** (Questions) — Compact single-choice image options.
- **options-multiple-images** (Questions) — Multi-select image options.
- **options-audio** (Questions) — Single-choice options with audio playback.
- **options-evaluation** (Questions) — 1-5 rating scale question.
- **text** (Questions) — Text input (optionally textarea).
- **email** (Questions) — Email input with domain validation.
- **popup-email** (Questions) — Email entry in a modal.
- **password** (Questions) — Password input with optional show-eye.
- **number** (Questions) — Numeric input field.
- **date** (Questions) — Native date input.
- **date-format** (Questions) — Date entered via 3 dropdowns (day/month/year).
- **time-input** (Questions) — Native time input.
- **time-format** (Questions) — Time entered via 2 dropdowns (hour/minute).
- **weight** (Questions) — Weight input with kg/lbs toggle.
- **weight-scroller** (Questions) — Scroll-picker weight input.
- **height** (Questions) — Height input with cm/ft-in toggle.
- **height-scroller** (Questions) — Scroll-picker height input.
- **number-scroller** (Questions) — Scroll-picker number input.
- **country** (Questions) — Country autocomplete select.
- **city** (Questions) — Geo location (city) input.
- **liking** (Questions) — Tinder-style swipe like/dislike.
- **range-slider** (Questions) — Numeric range slider.
- **range-4-variants** (Questions) — 4-variant range slider.
- **text-range-slider** (Questions) — Slider with textual options.
- **sort-select** (Questions) — Sortable select list.
- **signature** (Questions) — Canvas signature capture.
- **file-upload** (Questions) — File upload field.
- **required-checkbox** (Questions) — Standalone required checkbox.
- **spin-wheel** (Questions) — Spin-the-wheel gamified prize selector.
- **scratch-discount** (Questions) — Scratch-card discount reveal.
- **translations** (Questions) — Language switcher.

## Structures
- **container** (Structures) — Layout container grouping child blocks in columns.
- **columns** (Structures) — Columns with nested blocks (hidden in UI).
- **tabs** — (not defined as a standalone block; use `container` with columns).
- **review** (Structures) — Review card with star rating.
- **review-card** (Structures) — Expert review card with image+name.
- **review-fb** (Structures) — Facebook-styled review.
- **twitter-review** (Structures) — Twitter-styled review.
- **slider-results** (Structures) — Image+title+text carousel.
- **faq-question** (Structures) — Expandable FAQ item.
- **customers-joined** (Structures) — "N customers joined" social proof widget.
- **lottie** (Structures) — Lottie animation player.
- **toggle** (Structures) — On/off toggle switch.
- **paywall-selector** (Structures) — Trial price selector for paywalls.
- **subscriptions-list** (Structures) — User's current subscriptions list.
- **update-subscription-button** (Structures) — Button to change subscription plan.
- **download-app-banners** (Structures) — App store / Google Play / QR banner.
- **send-download-link** (Structures) — Email the app download link.
- **redirect-url** (Structures) — Redirect to a URL after a delay.
- **cancel-subscription-button** (Structures) — Button to cancel a subscription.

## Paywall
- **prices-list** (Paywall) — Selectable list of price plans.
- **pay-button** (Paywall) — Primary pay/purchase button.
- **pay-button (button-inline)** (Paywall) — Normal inline button variant (`button-inline`).
- **button-after-pay** (Paywall) — Post-purchase continue button.
- **payment-accordion** (Paywall) — Payment method selector accordion.
- **personalization-block** (Paywall) — Renders selected goals summary.
- **express-checkout** (Paywall) — Stripe Apple/Google/PayPal express wallets.
- **stripe-form** (Paywall) — Stripe Checkout card form.
- **stripe-embedded-form** (Paywall) — Stripe's embedded checkout form.
- **stripe-address-element** (Paywall) — Stripe Address collection element.
- **stripe-payment-request-button** (Paywall) — Stripe Apple Pay payment-request button.
- **google-pay-button** (Paywall) — Stripe Google Pay button.
- **paypal-button** (Paywall) — PayPal smart button.
- **paddle-form** (Paywall) — Paddle checkout form.
- **primer-form** (Paywall) — Primer checkout form.
- **hubx-form** (Paywall) — Hubx checkout form.
- **solidgate-form** (Paywall) — Solidgate checkout form.
- **billerix-form** (Paywall) — Billerix checkout form.
- **one-click-pay-button** (Paywall) — Upsell one-click purchase button.
- **sale-timer** (Paywall) — Promo-code sale timer with prices.
- **timer-sticky** (Paywall) — Sticky-top countdown timer.
- **block-back-time-counter** (Paywall) — Plain countdown timer block.
- **tos-check** (Paywall) — Terms-of-service checkbox.
- **checkout-summary** (Paywall) — Order summary (original/discount/total).
- **safe-checkout-banners** (Paywall) — Payment system logos/banners.
- **powered-stripe** (Paywall) — "Powered by Stripe" badge.
- **payment-terms** (Paywall) — Small legal payment-terms text.
- **before-after-animated** (Paywall) — Before/after reveal with arrow.

## Loaders
- **progress-circle** (Loaders) — Circular progress loader with text.
- **progress-bars** (Loaders) — Multi-step horizontal progress bars.
- **progress-bar-cards** (Loaders) — Card-style progress steps.
- **spinner** (Loaders) — Simple loading spinner.
- **auto-swiper** (Loaders) — Auto-advancing image+text carousel.
- **auto-swiper-reviews** (Loaders) — Auto-advancing user-reviews carousel.
