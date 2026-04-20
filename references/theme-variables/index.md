# Theme variables quick lookup

Map common styling tasks to the variable(s) to set. Block-scoped variables fall back to globals, so prefer changing globals unless you need a one-off.

## Changing colors

| Intent | Set on |
| --- | --- |
| Brand/accent color everywhere | global `--primary-color` |
| Page background | global `--primary-background` or screen-level `background_color` |
| Card/tile/input surface color | global `--light-background` |
| Body text color | global `--text-primary` |
| Muted/secondary text | global `--text-secondary` |
| Headings color | `--type-title-text-color`, `--type-sub-title-text-color` |
| Border color on inputs/cards | global `--border-color` |
| Progress bar fill | global `--progress` |
| Progress bar track | global `--progress-track` |
| Primary button background | `--type-button-background-color` (or global `--button-background`) |
| Primary button text color | `--type-button-text-color` |
| Disabled button background | `--type-button-disabled-background` |
| Option tile idle background | `--type-options-descr-background` |
| Option tile selected background | `--type-options-label-selected-descr-background` |
| Option tile text color | `--type-options-descr-color` |
| Option checkbox border | `--type-options-multiple-square-border` |

## Typography

| Intent | Set on |
| --- | --- |
| Title font size | `--type-title-font-size` (default 22px) |
| Title weight | `--type-title-font-weight` |
| Title line-height | `--type-title-line-height` |
| Paragraph font size | `--type-paragraph-font-size` |
| Sub-title size/weight | `--type-sub-title-font-size`, `--type-sub-title-font-weight` |
| Button font | `--type-button-font-size`, `--type-button-font-weight` |
| Option text | `--type-options-descr-font-weight`, `--type-options-descr-line-height` |

## Spacing & dimensions

| Intent | Set on |
| --- | --- |
| Title margin | `--type-title-margin` |
| Image width/height | `--type-image-width`, `--type-image-height`, `--type-image-max-width` |
| Image top/bottom margin | `--type-image-margin-top`, `--type-image-margin-bottom` |
| Button min height | `--type-button-height` |
| Button width | `--type-button-width` (else full-width) |
| Option tile min height | `--type-options-descr-min-height` (88px typical) |
| Option tile padding | `--type-options-descr-padding` |
| Container padding | `--type-<block>-container-padding` pattern (varies per block) |

## Border & radius

| Intent | Set on |
| --- | --- |
| Button radius | `--type-button-border-radius` |
| Option tile radius | `--type-options-descr-border-radius` |
| Input radius | `--type-input-form-input-border-radius` |
| Image radius | `--type-image-border-radius` |
| Card radius (review/review-card) | `--type-review-border-radius`, `--type-review-card-border-radius` |

## Shadows

Shadows are named `--type-<block>-box-shadow` (e.g. `--type-review-box-shadow`, `--type-options-descr-box-shadow`).
Design guide says use shadows sparingly — the default theme has none on most blocks.

## Naming convention

- `--type-<block>-*` — block-scoped variable
- `--type-<block>-<sub-element>-*` — styles a specific child inside the block (e.g. `--type-review-title-color` styles just the review title text)
- `--type-<block>-selected-*` / `--type-<block>-label-selected-*` — applies when the user has selected that option
- No `--type-` prefix → global, not scoped to a single block

## When in doubt

1. Find the block in `by-block.md`.
2. Search for the subgroup (Colors, Typography, Spacing, ...) you care about.
3. Set the variable in the block's `css_variables` object.
4. If you need the SAME change across every block, set the global instead.
