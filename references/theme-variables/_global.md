# Global theme variables

These CSS variables are NOT tied to a specific block. They live in the "Theme variables" group at the top of `theme-variables.js` and are referenced as fallbacks by most block-scoped variables (e.g. `var(--primary-color)`, `var(--text-primary)`).

Set them once at the theme root and every block that uses them automatically follows.

| variable | type | default | purpose |
| --- | --- | --- | --- |
| `--primary-color` | color |  | Brand accent color (buttons, links, icons, progress) |
| `--active-element` | color |  | Selected/active state color (selected option backgrounds) |
| `--primary-background` | color |  | Page/screen background |
| `--light-background` | color |  | Card/surface background (option tiles, inputs, reviews) |
| `--border-color` | color |  | Default border color for inputs, cards, dividers |
| `--text-primary` | color |  | Default body text color |
| `--text-secondary` | color |  | Muted/secondary text color |
| `--text-light` | color |  | Light text for use on dark backgrounds (e.g. button label) |
| `--text-dark` | color |  | Strong/dark text color (headings) |
| `--button-background` | color |  | Global primary button background (fallback for `--type-button-*`) |
| `--button-color` | color |  | Global primary button text color |
| `--button-secondary-background` | color |  | Global secondary button background |
| `--button-disabled-background` | color |  | Global disabled button background |
| `--button-disabled-border-color` | color |  | Global disabled button border color |
| `--header-background` | color |  | Top header bar background |
| `--header-text-primary` | color |  | Top header bar text color |
| `--header-text-align` | text-align | `center` | Alignment of custom header HTML |
| `--back-button-color` | color |  | Back/chevron button icon color |
| `--progress` | color |  | Top progress bar fill color |
| `--progress-track` | color |  | Top progress bar track color |

## Usage notes

- Most per-block variables reference these via `var(--primary-color)`, `var(--text-primary)`, etc. If you want a consistent look, change the global once — do not override every block.
- When you DO need to override a single block (e.g. only the pay button should be green while all other buttons are blue), use the block-scoped variable from `by-block.md`.
- Colors accept any CSS color value: hex (`#ED7E1C`), rgb(), rgba(), `color-mix()`, or `var(--other-var)`.
- All globals above are of type `color` except `--header-text-align` (text-align).
