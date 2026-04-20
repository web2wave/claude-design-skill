"""Generate by-block.md and index.md from theme_parsed.json."""
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path('/Users/igorlyubimov/web2wave/soloquiz/skills/web2wave-quiz/references/theme-variables')
DATA = Path('/Users/igorlyubimov/web2wave/soloquiz/skills/web2wave-quiz/scripts/theme_parsed.json')

data = json.loads(DATA.read_text())
by_block = data['by_block']

# Priority blocks shown in full
PRIORITY = [
    'title', 'sub-title', 'sub-title-gray', 'paragraph', 'button', 'image', 'list', 'answer-hint',
    'options', 'options-multiple-images', 'options-images', 'options-images-small', 'options-audio',
    'options-evaluation', 'options-vertical', 'input', 'popup-email', 'signature',
    'review', 'review-card', 'review-fb', 'twitter-review',
    'auto-swiper', 'slider-results', 'customers-joined', 'faq-question',
    'progress-bars', 'progress-circle', 'spinner',
    'prices-list', 'pay-button' if 'pay-button' in by_block else 'paywall-selector',
    'payment-accordion', 'checkout-summary', 'stripe-form', 'sale-timer', 'timer-sticky',
    'toggle', 'personalization-block', 'payment-terms',
    'video', 'audio',
]
PRIORITY = [b for b in PRIORITY if b in by_block]

out = ['# Theme variables by block\n']
out.append('Every block listed below has CSS custom properties scoped to it. Put them on the block under `css_variables`.')
out.append('')
out.append('If the block is not listed here, it either has no custom variables (inherits globals) or is a minor variant — check `scripts/theme_parsed.json` for completeness.')
out.append('')
out.append('## How to read')
out.append('')
out.append('- **variable**: exact CSS var name. Use as `"--foo-bar": "value"`.')
out.append('- **type**: semantic type from the editor. `color`, `font-size`, `padding`, `border-radius`, `box-shadow`, etc. — any CSS value valid for that property works.')
out.append('- **default**: the editor\'s default. Empty means no default; the variable is inherited or uses the browser default.')
out.append('- **subgroup**: editor UI grouping (Colors, Typography, Spacing, Dimensions, Border & Radius, Shadow, Positioning).')
out.append('')

def render_block(name, entries):
    lines = []
    lines.append(f'## {name}')
    lines.append('')
    lines.append('| variable | type | default | subgroup |')
    lines.append('| --- | --- | --- | --- |')
    # sort by subgroup then name
    entries_sorted = sorted(entries, key=lambda e: (e[1].get('subgroup', 'zzz'), e[0]))
    for v, fields in entries_sorted:
        t = fields.get('type', '')
        default = fields.get('default_value', '').replace('|', '\\|')
        sg = fields.get('subgroup', '')
        lines.append(f'| `{v}` | {t} | `{default}` | {sg} |')
    lines.append('')
    return lines

for name in PRIORITY:
    entries = by_block[name]
    out.extend(render_block(name, entries))

# Remaining blocks as a summary table
remaining = [(b, len(vs)) for b, vs in by_block.items() if b not in PRIORITY]
remaining.sort(key=lambda x: -x[1])
if remaining:
    out.append('## Other blocks (summary)')
    out.append('')
    out.append('These blocks have theme variables but aren\'t documented in full here — grep `scripts/theme_parsed.json` by block name if you need them.')
    out.append('')
    out.append('| block | variable count |')
    out.append('| --- | ---: |')
    for b, n in remaining:
        out.append(f'| `{b}` | {n} |')
    out.append('')

(Path(ROOT) / 'by-block.md').write_text('\n'.join(out))

# === index.md — quick lookup of styling intent -> variables ===
idx = [
    '# Theme variables quick lookup',
    '',
    'Map common styling tasks to the variable(s) to set. Block-scoped variables fall back to globals, so prefer changing globals unless you need a one-off.',
    '',
    '## Changing colors',
    '',
    '| Intent | Set on |',
    '| --- | --- |',
    '| Brand/accent color everywhere | global `--primary-color` |',
    '| Page background | global `--primary-background` or screen-level `background_color` |',
    '| Card/tile/input surface color | global `--light-background` |',
    '| Body text color | global `--text-primary` |',
    '| Muted/secondary text | global `--text-secondary` |',
    '| Headings color | `--type-title-text-color`, `--type-sub-title-text-color` |',
    '| Border color on inputs/cards | global `--border-color` |',
    '| Progress bar fill | global `--progress` |',
    '| Progress bar track | global `--progress-track` |',
    '| Primary button background | `--type-button-background-color` (or global `--button-background`) |',
    '| Primary button text color | `--type-button-text-color` |',
    '| Disabled button background | `--type-button-disabled-background` |',
    '| Option tile idle background | `--type-options-descr-background` |',
    '| Option tile selected background | `--type-options-label-selected-descr-background` |',
    '| Option tile text color | `--type-options-descr-color` |',
    '| Option checkbox border | `--type-options-multiple-square-border` |',
    '',
    '## Typography',
    '',
    '| Intent | Set on |',
    '| --- | --- |',
    '| Title font size | `--type-title-font-size` (default 22px) |',
    '| Title weight | `--type-title-font-weight` |',
    '| Title line-height | `--type-title-line-height` |',
    '| Paragraph font size | `--type-paragraph-font-size` |',
    '| Sub-title size/weight | `--type-sub-title-font-size`, `--type-sub-title-font-weight` |',
    '| Button font | `--type-button-font-size`, `--type-button-font-weight` |',
    '| Option text | `--type-options-descr-font-weight`, `--type-options-descr-line-height` |',
    '',
    '## Spacing & dimensions',
    '',
    '| Intent | Set on |',
    '| --- | --- |',
    '| Title margin | `--type-title-margin` |',
    '| Image width/height | `--type-image-width`, `--type-image-height`, `--type-image-max-width` |',
    '| Image top/bottom margin | `--type-image-margin-top`, `--type-image-margin-bottom` |',
    '| Button min height | `--type-button-height` |',
    '| Button width | `--type-button-width` (else full-width) |',
    '| Option tile min height | `--type-options-descr-min-height` (88px typical) |',
    '| Option tile padding | `--type-options-descr-padding` |',
    '| Container padding | `--type-<block>-container-padding` pattern (varies per block) |',
    '',
    '## Border & radius',
    '',
    '| Intent | Set on |',
    '| --- | --- |',
    '| Button radius | `--type-button-border-radius` |',
    '| Option tile radius | `--type-options-descr-border-radius` |',
    '| Input radius | `--type-input-form-input-border-radius` |',
    '| Image radius | `--type-image-border-radius` |',
    '| Card radius (review/review-card) | `--type-review-border-radius`, `--type-review-card-border-radius` |',
    '',
    '## Shadows',
    '',
    'Shadows are named `--type-<block>-box-shadow` (e.g. `--type-review-box-shadow`, `--type-options-descr-box-shadow`).',
    'Design guide says use shadows sparingly — the default theme has none on most blocks.',
    '',
    '## Naming convention',
    '',
    '- `--type-<block>-*` — block-scoped variable',
    '- `--type-<block>-<sub-element>-*` — styles a specific child inside the block (e.g. `--type-review-title-color` styles just the review title text)',
    '- `--type-<block>-selected-*` / `--type-<block>-label-selected-*` — applies when the user has selected that option',
    '- No `--type-` prefix → global, not scoped to a single block',
    '',
    '## When in doubt',
    '',
    '1. Find the block in `by-block.md`.',
    '2. Search for the subgroup (Colors, Typography, Spacing, ...) you care about.',
    '3. Set the variable in the block\'s `css_variables` object.',
    '4. If you need the SAME change across every block, set the global instead.',
    '',
]
(Path(ROOT) / 'index.md').write_text('\n'.join(idx))

print('wrote by-block.md and index.md')
print('  priority blocks:', len(PRIORITY))
print('  summary blocks:', len(remaining))
