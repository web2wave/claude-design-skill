# Theme variables by block

Every block listed below has CSS custom properties scoped to it. Put them on the block under `css_variables`.

If the block is not listed here, it either has no custom variables (inherits globals) or is a minor variant — check `scripts/theme_parsed.json` for completeness.

## How to read

- **variable**: exact CSS var name. Use as `"--foo-bar": "value"`.
- **type**: semantic type from the editor. `color`, `font-size`, `padding`, `border-radius`, `box-shadow`, etc. — any CSS value valid for that property works.
- **default**: the editor's default. Empty means no default; the variable is inherited or uses the browser default.
- **subgroup**: editor UI grouping (Colors, Typography, Spacing, Dimensions, Border & Radius, Shadow, Positioning).

## title

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-title-border-radius` | border-radius | `0` | Border & Radius |
| `--type-title-background` | color | `none` | Colors |
| `--type-title-highlight-span-color` | color | `var(--primary-color)` | Colors |
| `--type-title-text-color` | color | `var(--text-primary)` | Colors |
| `--type-title-text-align` | text-align | `center` | Positioning |
| `--type-title-margin` | margin | `8px 0` | Spacing |
| `--type-title-padding` | padding | `0` | Spacing |
| `--type-title-font-size` | font-size | `20px` | Typography |
| `--type-title-font-weight` | font-weight | `700` | Typography |
| `--type-title-line-height` | line-height | `135%` | Typography |

## sub-title

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-sub-title-text-color` | color | `var(--text-primary)` | Colors |
| `--type-sub-title-text-align` | text-align | `center` | Positioning |
| `--type-sub-title-margin` | margin | `0 0 12px 0` | Spacing |
| `--type-sub-title-font-size` | font-size | `15px` | Typography |
| `--type-sub-title-font-weight` | font-weight | `600` | Typography |
| `--type-sub-title-line-height` | line-height | `1.3` | Typography |

## sub-title-gray

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-sub-title-gray-text-color` | color | `var(--text-secondary)` | Colors |
| `--type-sub-title-gray-text-align` | text-align | `center` | Positioning |
| `--type-sub-title-gray-margin` | margin | `0 0 12px 0` | Spacing |
| `--type-sub-title-gray-font-size` | font-size | `13px` | Typography |
| `--type-sub-title-gray-font-weight` | font-weight | `500` | Typography |
| `--type-sub-title-gray-line-height` | line-height | `1.4` | Typography |

## paragraph

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-paragraph-color` | color | `var(--text-primary, #333)` | Colors |
| `--type-paragraph-text-a-color` | color | `var(--link-color, var(--primary-color, #007bff))` | Colors |
| `--type-paragraph-text-a-hover-color` | color | `var(--link-hover-color, #0056b3)` | Colors |
| `--type-paragraph-text-align` | text-align | `center` | Positioning |
| `--type-paragraph-margin` | margin | `0` | Spacing |
| `--type-paragraph-font-size` | font-size | `16px` | Typography |
| `--type-paragraph-font-weight` | font-weight | `400` | Typography |
| `--type-paragraph-line-height` | line-height | `1.6` | Typography |
| `--type-paragraph-text-strong-font-weight` | font-weight | `700` | Typography |

## button

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-button-border` | border | `none` | Border & Radius |
| `--type-button-border-radius` | border-radius | `4px` | Border & Radius |
| `--type-button-background-color` | color | `var(--button-background, #007bff)` | Colors |
| `--type-button-disabled-background` | color | `var(--button-disabled-background, #ccc)` | Colors |
| `--type-button-disabled-border-color` | color | `var(--button-disabled-border-color, transparent)` | Colors |
| `--type-button-disabled-text-color` | color | `var(--text-secondary, #666)` | Colors |
| `--type-button-text-color` | color | `var(--button-color, #fff)` | Colors |
| `--type-button-height` | height | `auto` | Dimensions |
| `--type-button-width` | width | `auto` | Dimensions |
| `--type-button-position` | position | `fixed` | Positioning |
| `--type-button-text-align` | text-align | `center` | Positioning |
| `--type-button-padding` | padding | `16px 24px` | Spacing |
| `--type-button-font-size` | font-size | `18px` | Typography |
| `--type-button-font-weight` | font-weight | `800` | Typography |
| `--type-button-line-height` | line-height | `1.2` | Typography |

## image

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-image-border-radius` | border-radius | `4px` | Border & Radius |
| `--type-image-height` | height | `auto` | Dimensions |
| `--type-image-max-width` | max-width | `100%` | Dimensions |
| `--type-image-width` | width | `auto` | Dimensions |
| `--type-image-text-align` | text-align | `center` | Positioning |
| `--type-image-margin-bottom` | margin-bottom | `0` | Spacing |
| `--type-image-margin-top` | margin-top | `0` | Spacing |

## list

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-list-item-color` | color | `var(--text-primary, #333)` | Colors |
| `--type-list-text-align` | text-align | `left` | Positioning |
| `--type-list-item-margin-bottom` | margin-bottom | `8px` | Spacing |
| `--type-list-margin-bottom` | margin-bottom | `0` | Spacing |
| `--type-list-margin-top` | margin-top | `0` | Spacing |
| `--type-list-padding-left` | padding-left | `20px` | Spacing |
| `--type-list-item-font-size` | font-size | `16px` | Typography |
| `--type-list-item-line-height` | line-height | `1.6` | Typography |

## answer-hint

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-answer-hint-border` | border | `1px solid transparent` | Border & Radius |
| `--type-answer-hint-border-radius` | border-radius | `15px` | Border & Radius |
| `--type-answer-hint-background` | color | `var(--light-background)` | Colors |
| `--type-answer-hint-strong-text-color` | color | `var(--hi, #000)` | Colors |
| `--type-answer-hint-text-color` | color | `var(--text-primary, #333)` | Colors |
| `--type-answer-hint-margin` | margin | `8px auto` | Dimensions |
| `--type-answer-hint-max-width` | max-width | `280px` | Dimensions |
| `--type-answer-hint-padding` | padding | `10px 16px` | Dimensions |
| `--type-answer-hint-width` | width | `100%` | Dimensions |
| `--type-answer-hint-strong-padding` | padding | `0 0 3px` | Spacing |
| `--type-answer-hint-font-size` | font-size | `12px` | Typography |
| `--type-answer-hint-font-weight` | font-weight | `400` | Typography |
| `--type-answer-hint-line-height` | line-height | `18px` | Typography |
| `--type-answer-hint-strong-font-weight` | font-weight | `700` | Typography |

## options

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-options-descr-border-radius` | border-radius | `8px 8px` | Border & Radius |
| `--type-options-multiple-square-border` | border | `2px solid var(--text-primary)` | Border & Radius |
| `--type-options-multiple-square-border-radius` | border-radius | `4px` | Border & Radius |
| `--type-options-descr-background` | color | `var(--light-background)` | Colors |
| `--type-options-descr-color` | color | `var(--text-primary)` | Colors |
| `--type-options-descr-svg-path-stroke` | color | `var(--primary-color)` | Colors |
| `--type-options-label-selected-descr-background` | color | `var(--active-element)` | Colors |
| `--type-options-label-selected-descr-color` | color | `var(--text-light)` | Colors |
| `--type-options-multiple-label-selected-square-background` | color | `var(--text-light)` | Colors |
| `--type-options-multiple-label-selected-square-border-color` | color | `var(--text-light)` | Colors |
| `--type-options-multiple-label-selected-square-svg-path-stroke` | color | `var(--active-element)` | Colors |
| `--type-options-multiple-square-svg-path-fill` | color | `var(--text-light)` | Colors |
| `--type-options-descr-min-height` | min-height | `51px` | Dimensions |
| `--type-options-descr-svg-height` | height | `14px` | Dimensions |
| `--type-options-descr-svg-width` | width | `9px` | Dimensions |
| `--type-options-multiple-descr-svg-height` | height | `14px` | Dimensions |
| `--type-options-multiple-descr-svg-width` | width | `9px` | Dimensions |
| `--type-options-multiple-square-height` | height | `16px` | Dimensions |
| `--type-options-multiple-square-width` | width | `16px` | Dimensions |
| `--type-options-option-image-img-max-width` | max-width | `64px` | Dimensions |
| `--type-options-descr-svg-right` | right | `12px` | Positioning |
| `--type-options-descr-svg-top` | top | `calc(50% - 6px)` | Positioning |
| `--type-options-multiple-descr-svg-right` | right | `19px` | Positioning |
| `--type-options-multiple-descr-svg-top` | top | `calc(50% - 7px)` | Positioning |
| `--type-options-descr-box-shadow` | box-shadow | `0 8px 16px 0 rgba(75, 52, 37, 0.05)` | Shadow |
| `--type-options-descr-gap` | gap | `12px` | Spacing |
| `--type-options-descr-padding` | padding | `16px` | Spacing |
| `--type-options-descr-span-margin-right` | margin-right | `7px` | Spacing |
| `--type-options-line-not-last-child-margin-bottom` | margin-bottom | `12px` | Spacing |
| `--type-options-descr-font-size` | font-size | `16px` | Typography |
| `--type-options-descr-font-weight` | font-weight | `700` | Typography |
| `--type-options-descr-line-height` | line-height | `1.5` | Typography |
| `--type-options-descr-span-font-size` | font-size | `23px` | Typography |

## options-multiple-images

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-options-multiple-images-checkbox-border` | border | `2px solid var(--border-color)` | Border & Radius |
| `--type-options-multiple-images-checkbox-border-radius` | border-radius | `4px` | Border & Radius |
| `--type-options-multiple-images-item-border` | border | `2px solid var(--border-color)` | Border & Radius |
| `--type-options-multiple-images-item-border-radius` | border-radius | `8px` | Border & Radius |
| `--type-options-multiple-images-checkbox-after-color` | color | `var(--light-background)` | Colors |
| `--type-options-multiple-images-checkbox-background` | color | `rgba(255, 255, 255, 0.9)` | Colors |
| `--type-options-multiple-images-content-background` | color | `var(--light-background)` | Colors |
| `--type-options-multiple-images-item-background` | color | `var(--light-background)` | Colors |
| `--type-options-multiple-images-item-selected-border-color` | color | `var(--active-element)` | Colors |
| `--type-options-multiple-images-item-selected-checkbox-background` | color | `var(--active-element)` | Colors |
| `--type-options-multiple-images-item-selected-checkbox-border-color` | color | `var(--active-element)` | Colors |
| `--type-options-multiple-images-item-selected-label-background` | color | `var(--light-background)` | Colors |
| `--type-options-multiple-images-title-color` | color | `var(--text-primary)` | Colors |
| `--type-options-multiple-images-checkbox-height` | height | `18px` | Dimensions |
| `--type-options-multiple-images-checkbox-width` | width | `18px` | Dimensions |
| `--type-options-multiple-images-content-min-height` | min-height | `40px` | Dimensions |
| `--type-options-multiple-images-checkbox-right` | right | `4px` | Positioning |
| `--type-options-multiple-images-checkbox-top` | top | `4px` | Positioning |
| `--type-options-multiple-images-item-selected-box-shadow` | box-shadow | `0 0 0 3px rgba(155, 177, 104, 0.3)` | Shadow |
| `--type-options-multiple-images-content-gap` | gap | `4px` | Spacing |
| `--type-options-multiple-images-content-padding` | padding | `6px` | Spacing |
| `--type-options-multiple-images-gap` | gap | `6px` | Spacing |
| `--type-options-multiple-images-margin` | margin | `16px 0` | Spacing |
| `--type-options-multiple-images-checkbox-after-font-size` | font-size | `10px` | Typography |
| `--type-options-multiple-images-title-font-size` | font-size | `11px` | Typography |
| `--type-options-multiple-images-title-font-weight` | font-weight | `600` | Typography |
| `--type-options-multiple-images-title-line-height` | line-height | `1.3` | Typography |

## options-images

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-options-images-container-border` | border | `1px solid var(--button-color)` | Border & Radius |
| `--type-options-images-container-border-radius` | border-radius | `12px 12px 0 0` | Border & Radius |
| `--type-options-images-name-border-radius` | border-radius | `0 0 12px 12px` | Border & Radius |
| `--type-options-images-container-background` | color | `var(--light-background)` | Colors |
| `--type-options-images-name-background` | color | `var(--button-background)` | Colors |
| `--type-options-images-name-color` | color | `var(--light-background)` | Colors |
| `--type-options-images-name-svg-path-stroke` | color | `var(--light-background)` | Colors |
| `--type-options-images-container-height` | height | `100px` | Dimensions |
| `--type-options-images-img-height` | height | `120px` | Dimensions |
| `--type-options-images-label-width` | width | `calc(50% - 2px)` | Dimensions |
| `--type-options-images-name-min-height` | min-height | `36px` | Dimensions |
| `--type-options-images-column-gap` | column-gap | `4px` | Spacing |
| `--type-options-images-label-margin-bottom` | margin-bottom | `30px` | Spacing |
| `--type-options-images-margin` | margin | `0` | Spacing |
| `--type-options-images-name-padding` | padding | `4px 6px` | Spacing |
| `--type-options-images-padding-top` | padding-top | `30px` | Spacing |
| `--type-options-images-row-gap` | row-gap | `8px` | Spacing |
| `--type-options-images-name-font-size` | font-size | `12px` | Typography |

## options-images-small

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-options-images-small-inner-border-radius` | border-radius | `32px` | Border & Radius |
| `--type-options-images-small-descr-color` | color | `var(--text-primary)` | Colors |
| `--type-options-images-small-inner-background` | color | `var(--light-background)` | Colors |
| `--type-options-images-small-label-selected-descr-color` | color | `var(--text-light)` | Colors |
| `--type-options-images-small-label-selected-inner-background` | color | `var(--active-element)` | Colors |
| `--type-options-images-small-image-img-max-width` | max-width | `100px` | Dimensions |
| `--type-options-images-small-inner-min-height` | min-height | `147px` | Dimensions |
| `--type-options-images-small-inner-box-shadow` | box-shadow | `0 8px 16px 0 rgba(75, 52, 37, 0.05)` | Shadow |
| `--type-options-images-small-gap` | gap | `16px` | Spacing |
| `--type-options-images-small-image-margin-bottom` | margin-bottom | `22px` | Spacing |
| `--type-options-images-small-inner-padding` | padding | `12px 0px` | Spacing |
| `--type-options-images-small-descr-font-size` | font-size | `16px` | Typography |
| `--type-options-images-small-descr-font-weight` | font-weight | `700` | Typography |
| `--type-options-images-small-descr-letter-spacing` | letter-spacing | `0em` | Typography |

## options-audio

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-options-audio-item-border-radius` | border-radius | `8px 8px` | Border & Radius |
| `--type-options-audio-icon-color` | color | `var(--primary-color)` | Colors |
| `--type-options-audio-icon-selected-color` | color | `var(--text-light)` | Colors |
| `--type-options-audio-item-background` | color | `var(--light-background)` | Colors |
| `--type-options-audio-item-color` | color | `var(--text-primary)` | Colors |
| `--type-options-audio-item-selected-background` | color | `var(--active-element)` | Colors |
| `--type-options-audio-item-selected-color` | color | `var(--text-light)` | Colors |
| `--type-options-audio-progress-background` | color | `rgba(0, 0, 0, 0.06)` | Colors |
| `--type-options-audio-progress-selected-background` | color | `rgba(255, 255, 255, 0.25)` | Colors |
| `--type-options-audio-icon-svg-height` | height | `14px` | Dimensions |
| `--type-options-audio-icon-svg-width` | width | `9px` | Dimensions |
| `--type-options-audio-image-max-width` | max-width | `64px` | Dimensions |
| `--type-options-audio-item-min-height` | min-height | `51px` | Dimensions |
| `--type-options-audio-icon-svg-right` | right | `12px` | Positioning |
| `--type-options-audio-icon-svg-top` | top | `calc(50% - 6px)` | Positioning |
| `--type-options-audio-item-box-shadow` | box-shadow | `0 8px 16px 0 rgba(75, 52, 37, 0.05)` | Shadow |
| `--type-options-audio-inner-gap` | gap | `12px` | Spacing |
| `--type-options-audio-item-padding` | padding | `16px` | Spacing |
| `--type-options-audio-line-not-last-child-margin-bottom` | margin-bottom | `12px` | Spacing |
| `--type-options-audio-name-span-margin-right` | margin-right | `7px` | Spacing |
| `--type-options-audio-name-font-weight` | font-weight | `700` | Typography |
| `--type-options-audio-name-line-height` | line-height | `1.5` | Typography |
| `--type-options-audio-name-span-font-size` | font-size | `23px` | Typography |

## options-evaluation

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-options-evaluation-count-num-border` | border | `2px solid transparent` | Border & Radius |
| `--type-options-evaluation-count-num-border-radius` | border-radius | `50%` | Border & Radius |
| `--type-options-evaluation-list-border-radius` | border-radius | `1234px` | Border & Radius |
| `--type-options-evaluation-bottom-color` | color | `var(--text-secondary)` | Colors |
| `--type-options-evaluation-count-num-background` | color | `#f8f8f8` | Colors |
| `--type-options-evaluation-count-num-color` | color | `var(--text-dark)` | Colors |
| `--type-options-evaluation-count-num-hover-background` | color | `#f0f0f0` | Colors |
| `--type-options-evaluation-count-selected-background` | color | `var(--primary-color)` | Colors |
| `--type-options-evaluation-count-selected-color` | color | `var(--text-light)` | Colors |
| `--type-options-evaluation-list-background-color` | color | `var(--text-light)` | Colors |
| `--type-options-evaluation-value-color` | color | `var(--text-primary)` | Colors |
| `--type-options-evaluation-count-num-height` | height | `48px` | Dimensions |
| `--type-options-evaluation-count-num-width` | width | `48px` | Dimensions |
| `--type-options-evaluation-count-selected-box-shadow` | box-shadow | `0 0 0 4px rgba(254, 129, 75, 0.25)` | Shadow |
| `--type-options-evaluation-bottom-padding` | padding | `0 10px` | Spacing |
| `--type-options-evaluation-list-column-gap` | gap | `0px` | Spacing |
| `--type-options-evaluation-list-margin-bottom` | margin-bottom | `16px` | Spacing |
| `--type-options-evaluation-list-padding` | padding | `6px` | Spacing |
| `--type-options-evaluation-value-margin-bottom` | margin-bottom | `16px` | Spacing |
| `--type-options-evaluation-bottom-font-size` | font-size | `13px` | Typography |
| `--type-options-evaluation-bottom-font-weight` | font-weight | `500` | Typography |
| `--type-options-evaluation-count-num-font-size` | font-size | `18px` | Typography |
| `--type-options-evaluation-count-num-font-weight` | font-weight | `800` | Typography |
| `--type-options-evaluation-count-num-line-height` | line-height | `133%` | Typography |
| `--type-options-evaluation-value-font-size` | font-size | `80px` | Typography |
| `--type-options-evaluation-value-font-weight` | font-weight | `800` | Typography |
| `--type-options-evaluation-value-line-height` | line-height | `100%` | Typography |

## options-vertical

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-options-vertical-label-border` | border | `1px solid var(--border-color)` | Border & Radius |
| `--type-options-vertical-label-border-radius` | border-radius | `8px` | Border & Radius |
| `--type-options-vertical-descr-color` | color | `var(--text-dark)` | Colors |
| `--type-options-vertical-input-checked-body-background` | color | `var(--active-element)` | Colors |
| `--type-options-vertical-input-checked-body-border-color` | color | `var(--active-element)` | Colors |
| `--type-options-vertical-input-checked-body-descr-color` | color | `var(--text-light)` | Colors |
| `--type-options-vertical-label-background` | color | `var(--light-background)` | Colors |
| `--type-options-vertical-label-min-height` | min-height | `80px` | Dimensions |
| `--type-options-vertical-label-box-shadow` | box-shadow | `0 8px 16px 0 rgba(75, 52, 37, 0.05)` | Shadow |
| `--type-options-vertical-gap` | gap | `12px` | Spacing |
| `--type-options-vertical-label-padding` | padding | `20px 16px` | Spacing |
| `--type-options-vertical-margin-bottom` | margin-bottom | `0` | Spacing |
| `--type-options-vertical-margin-top` | margin-top | `0` | Spacing |
| `--type-options-vertical-descr-font-size` | font-size | `18px` | Typography |
| `--type-options-vertical-descr-font-weight` | font-weight | `800` | Typography |
| `--type-options-vertical-descr-line-height` | line-height | `1.2` | Typography |

## input

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-input-form-input-border` | border | `1px solid var(--button-background)` | Border & Radius |
| `--type-input-form-input-border-radius` | border-radius | `1234px` | Border & Radius |
| `--type-input-error-message-color` | color | `#df1b41` | Colors |
| `--type-input-form-input-background` | color | `var(--light-background)` | Colors |
| `--type-input-form-input-color` | color | `var(--text-primary)` | Colors |
| `--type-input-form-input-focus-border-color` | color | `var(--active-element)` | Colors |
| `--type-input-form-input-placeholder-color` | color | `var(--text-secondary)` | Colors |
| `--type-input-form-label-color` | color | `var(--text-primary)` | Colors |
| `--type-input-form-input-background-position` | position | `14px 50%` | Positioning |
| `--type-input-error-message-margin-top` | margin-top | `5px` | Spacing |
| `--type-input-error-message-padding` | padding | `5px 0` | Spacing |
| `--type-input-form-input-padding` | padding | `14px 14px 14px 40px` | Spacing |
| `--type-input-form-input-text-padding` | padding | `14px` | Spacing |
| `--type-input-form-label-margin-bottom` | margin-bottom | `8px` | Spacing |
| `--type-input-background-image` | background-image | `` | Typography |
| `--type-input-error-message-font-size` | font-size | `14px` | Typography |
| `--type-input-form-input-font-size` | font-size | `16px` | Typography |
| `--type-input-form-input-font-weight` | font-weight | `700` | Typography |
| `--type-input-form-input-letter-spacing` | letter-spacing | `0em` | Typography |
| `--type-input-form-label-font-size` | font-size | `12px` | Typography |
| `--type-input-form-label-font-weight` | font-weight | `800` | Typography |

## popup-email

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-popup-email-input-border` | border | `2px solid var(--border-color)` | Border & Radius |
| `--type-popup-email-input-border-radius` | border-radius | `12px` | Border & Radius |
| `--type-popup-email-suggestion-border-bottom` | border-bottom | `1px solid var(--button-color)` | Border & Radius |
| `--type-popup-email-suggestions-border` | border | `1px solid var(--border-color)` | Border & Radius |
| `--type-popup-email-suggestions-border-radius` | border-radius | `8px` | Border & Radius |
| `--type-popup-email-background-color` | color | `rgba(0, 0, 0, 0.5)` | Colors |
| `--type-popup-email-container-background` | color | `var(--primary-background)` | Colors |
| `--type-popup-email-input-background` | color | `var(--light-background)` | Colors |
| `--type-popup-email-input-color` | color | `var(--text-primary)` | Colors |
| `--type-popup-email-input-focus-border-color` | color | `var(--primary-color)` | Colors |
| `--type-popup-email-input-invalid-border-color` | color | `#dc3545` | Colors |
| `--type-popup-email-input-placeholder-color` | color | `var(--text-secondary)` | Colors |
| `--type-popup-email-label-color` | color | `var(--text-primary)` | Colors |
| `--type-popup-email-subtitle-color` | color | `var(--text-secondary)` | Colors |
| `--type-popup-email-suggestion-color` | color | `var(--text-primary)` | Colors |
| `--type-popup-email-suggestions-background` | color | `var(--light-background)` | Colors |
| `--type-popup-email-title-color` | color | `var(--text-primary)` | Colors |
| `--type-popup-email-container-max-height` | max-height | `85vh` | Dimensions |
| `--type-popup-email-container-min-height` | min-height | `55vh` | Dimensions |
| `--type-popup-email-suggestions-max-height` | max-height | `160px` | Dimensions |
| `--type-popup-email-container-box-shadow` | box-shadow | `0 10px 40px rgba(0, 0, 0, 0.3)` | Shadow |
| `--type-popup-email-suggestions-box-shadow` | box-shadow | `0 4px 12px rgba(0, 0, 0, 0.1)` | Shadow |
| `--type-popup-email-container-padding` | padding | `28px 16px 20px` | Spacing |
| `--type-popup-email-header-margin-bottom` | margin-bottom | `24px` | Spacing |
| `--type-popup-email-input-email-padding-left` | padding-left | `48px` | Spacing |
| `--type-popup-email-input-padding` | padding | `14px 16px` | Spacing |
| `--type-popup-email-suggestion-padding` | padding | `12px 16px` | Spacing |
| `--type-popup-email-title-margin-bottom` | margin-bottom | `12px` | Spacing |
| `--type-popup-email-input-email-background-position` | color-position | `16px center` | Typography |
| `--type-popup-email-input-email-background-size` | color-size | `20px 20px` | Typography |
| `--type-popup-email-input-font-size` | font-size | `16px` | Typography |
| `--type-popup-email-label-font-size` | font-size | `14px` | Typography |
| `--type-popup-email-label-font-weight` | font-weight | `600` | Typography |
| `--type-popup-email-subtitle-font-size` | font-size | `14px` | Typography |
| `--type-popup-email-subtitle-line-height` | line-height | `20px` | Typography |
| `--type-popup-email-suggestion-font-size` | font-size | `14px` | Typography |
| `--type-popup-email-title-font-size` | font-size | `20px` | Typography |
| `--type-popup-email-title-font-weight` | font-weight | `700` | Typography |
| `--type-popup-email-title-line-height` | line-height | `28px` | Typography |

## signature

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-signature-canvas-border` | border | `1px solid var(--border-color, #ccc)` | Border & Radius |
| `--type-signature-canvas-border-radius` | border-radius | `4px` | Border & Radius |
| `--type-signature-clear-button-border` | border | `1px solid var(--border-color, #ccc)` | Border & Radius |
| `--type-signature-clear-button-border-radius` | border-radius | `3px` | Border & Radius |
| `--type-signature-canvas-background` | color | `#ffffff` | Colors |
| `--type-signature-clear-button-background` | color | `#f0f0f0` | Colors |
| `--type-signature-clear-button-color` | color | `var(--text-primary)` | Colors |
| `--type-signature-pen-color` | color | `#000000` | Colors |
| `--type-signature-canvas-height` | height | `200px` | Dimensions |
| `--type-signature-canvas-width` | width | `100%` | Dimensions |
| `--type-signature-pen-width` | width | `2px` | Dimensions |
| `--type-signature-clear-button-padding` | padding | `5px 10px` | Spacing |
| `--type-signature-clear-button-font-size` | font-size | `12px` | Typography |

## review

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-review-border-radius` | border-radius | `20px` | Border & Radius |
| `--type-review-image-border-radius` | border-radius | `10px` | Border & Radius |
| `--type-review-background` | color | `var(--light-background)` | Colors |
| `--type-review-content-color` | color | `var(--text-secondary)` | Colors |
| `--type-review-content-span-color` | color | `inherit` | Colors |
| `--type-review-name-color` | color | `var(--text-secondary)` | Colors |
| `--type-review-name-span-color` | color | `inherit` | Colors |
| `--type-review-stars-item-icon-color` | color | `#ffc107` | Colors |
| `--type-review-title-color` | color | `var(--text-primary)` | Colors |
| `--type-review-title-span-color` | color | `inherit` | Colors |
| `--type-review-stars-item-icon-height` | height | `16px` | Dimensions |
| `--type-review-stars-item-icon-width` | width | `16px` | Dimensions |
| `--type-review-align-items` | align-items | `center` | Layout |
| `--type-review-display` | display | `block` | Layout |
| `--type-review-flex-direction` | flex-direction | `column` | Layout |
| `--type-review-justify-content` | justify-content | `flex-start` | Layout |
| `--type-review-stars-align-items` | align-items | `center` | Layout |
| `--type-review-stars-display` | display | `flex` | Layout |
| `--type-review-stars-flex-direction` | flex-direction | `row` | Layout |
| `--type-review-stars-justify-content` | justify-content | `center` | Layout |
| `--type-review-content-text-align` | text-align | `center` | Positioning |
| `--type-review-image-text-align` | text-align | `center` | Positioning |
| `--type-review-name-text-align` | text-align | `center` | Positioning |
| `--type-review-stars-text-align` | text-align | `center` | Positioning |
| `--type-review-text-align` | text-align | `center` | Positioning |
| `--type-review-title-text-align` | text-align | `center` | Positioning |
| `--type-review-content-margin-bottom` | margin-bottom | `16px` | Spacing |
| `--type-review-gap` | gap | `0` | Spacing |
| `--type-review-image-margin-bottom` | margin-bottom | `12px` | Spacing |
| `--type-review-margin-bottom` | margin-bottom | `16px` | Spacing |
| `--type-review-padding` | padding | `6px` | Spacing |
| `--type-review-stars-gap` | gap | `2px` | Spacing |
| `--type-review-stars-margin-bottom` | margin-bottom | `12px` | Spacing |
| `--type-review-title-margin-bottom` | margin-bottom | `8px` | Spacing |
| `--type-review-content-font-size` | font-size | `12px` | Typography |
| `--type-review-content-font-weight` | font-weight | `400` | Typography |
| `--type-review-content-line-height` | line-height | `120%` | Typography |
| `--type-review-content-span-font-size` | font-size | `inherit` | Typography |
| `--type-review-content-span-font-weight` | font-weight | `inherit` | Typography |
| `--type-review-name-font-size` | font-size | `12px` | Typography |
| `--type-review-name-font-weight` | font-weight | `700` | Typography |
| `--type-review-name-line-height` | line-height | `120%` | Typography |
| `--type-review-name-span-font-size` | font-size | `inherit` | Typography |
| `--type-review-name-span-font-weight` | font-weight | `inherit` | Typography |
| `--type-review-title-font-size` | font-size | `10px` | Typography |
| `--type-review-title-font-weight` | font-weight | `700` | Typography |
| `--type-review-title-span-font-size` | font-size | `inherit` | Typography |
| `--type-review-title-span-font-weight` | font-weight | `inherit` | Typography |

## review-card

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-review-card-border` | border | `1px solid var(--border-color, #ddd)` | Border & Radius |
| `--type-review-card-border-radius` | border-radius | `8px` | Border & Radius |
| `--type-review-card-background` | color | `var(--light-background, #fff)` | Colors |
| `--type-review-card-description-color` | color | `var(--text-secondary, #666)` | Colors |
| `--type-review-card-description-span-color` | color | `inherit` | Colors |
| `--type-review-card-title-color` | color | `var(--text-primary, #333)` | Colors |
| `--type-review-card-title-span-color` | color | `inherit` | Colors |
| `--type-review-card-avatar-img-height` | height | `60px` | Dimensions |
| `--type-review-card-avatar-img-width` | width | `60px` | Dimensions |
| `--type-review-card-align-items` | align-items | `center` | Layout |
| `--type-review-card-body-align-items` | align-items | `stretch` | Layout |
| `--type-review-card-body-display` | display | `flex` | Layout |
| `--type-review-card-body-flex-direction` | flex-direction | `column` | Layout |
| `--type-review-card-body-justify-content` | justify-content | `flex-start` | Layout |
| `--type-review-card-display` | display | `flex` | Layout |
| `--type-review-card-flex-direction` | flex-direction | `row` | Layout |
| `--type-review-card-justify-content` | justify-content | `flex-start` | Layout |
| `--type-review-card-avatar-text-align` | text-align | `center` | Positioning |
| `--type-review-card-body-text-align` | text-align | `left` | Positioning |
| `--type-review-card-description-text-align` | text-align | `left` | Positioning |
| `--type-review-card-text-align` | text-align | `center` | Positioning |
| `--type-review-card-title-text-align` | text-align | `left` | Positioning |
| `--type-review-card-box-shadow` | box-shadow | `0 2px 4px rgba(0, 0, 0, 0.1)` | Shadow |
| `--type-review-card-body-gap` | gap | `8px` | Spacing |
| `--type-review-card-gap` | gap | `16px` | Spacing |
| `--type-review-card-padding` | padding | `16px` | Spacing |
| `--type-review-card-description-font-size` | font-size | `14px` | Typography |
| `--type-review-card-description-line-height` | line-height | `1.5` | Typography |
| `--type-review-card-description-span-font-size` | font-size | `inherit` | Typography |
| `--type-review-card-description-span-font-weight` | font-weight | `inherit` | Typography |
| `--type-review-card-title-font-size` | font-size | `18px` | Typography |
| `--type-review-card-title-font-weight` | font-weight | `700` | Typography |
| `--type-review-card-title-span-font-size` | font-size | `inherit` | Typography |
| `--type-review-card-title-span-font-weight` | font-weight | `inherit` | Typography |

## review-fb

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-review-fb-border` | border | `1px solid var(--border-color, #ddd)` | Border & Radius |
| `--type-review-fb-border-radius` | border-radius | `10px` | Border & Radius |
| `--type-review-fb-background` | color | `var(--light-background, white)` | Colors |
| `--type-review-fb-body-color` | color | `var(--text-primary, black)` | Colors |
| `--type-review-fb-body-span-color` | color | `inherit` | Colors |
| `--type-review-fb-data-color` | color | `rgba(30, 30, 30, 0.6)` | Colors |
| `--type-review-fb-data-icon-color` | color | `rgba(30, 30, 30, 0.38)` | Colors |
| `--type-review-fb-data-span-color` | color | `inherit` | Colors |
| `--type-review-fb-dots-icon-color` | color | `#A7A8A8` | Colors |
| `--type-review-fb-name-color` | color | `#333` | Colors |
| `--type-review-fb-name-span-color` | color | `inherit` | Colors |
| `--type-review-fb-recommend-color` | color | `rgba(30, 30, 30, 0.6)` | Colors |
| `--type-review-fb-recommend-span-color` | color | `inherit` | Colors |
| `--type-review-fb-role-color` | color | `#333` | Colors |
| `--type-review-fb-role-span-color` | color | `inherit` | Colors |
| `--type-review-fb-avatar-height` | height | `32px` | Dimensions |
| `--type-review-fb-avatar-width` | width | `32px` | Dimensions |
| `--type-review-fb-align-items` | align-items | `stretch` | Layout |
| `--type-review-fb-bottom-align-items` | align-items | `stretch` | Layout |
| `--type-review-fb-bottom-display` | display | `flex` | Layout |
| `--type-review-fb-bottom-flex-direction` | flex-direction | `column` | Layout |
| `--type-review-fb-bottom-justify-content` | justify-content | `flex-start` | Layout |
| `--type-review-fb-data-align-items` | align-items | `center` | Layout |
| `--type-review-fb-data-display` | display | `flex` | Layout |
| `--type-review-fb-data-flex-direction` | flex-direction | `row` | Layout |
| `--type-review-fb-data-justify-content` | justify-content | `flex-start` | Layout |
| `--type-review-fb-display` | display | `block` | Layout |
| `--type-review-fb-flex-direction` | flex-direction | `column` | Layout |
| `--type-review-fb-head-align-items` | align-items | `flex-start` | Layout |
| `--type-review-fb-head-display` | display | `flex` | Layout |
| `--type-review-fb-head-flex-direction` | flex-direction | `row` | Layout |
| `--type-review-fb-head-justify-content` | justify-content | `flex-start` | Layout |
| `--type-review-fb-inner-align-items` | align-items | `stretch` | Layout |
| `--type-review-fb-inner-display` | display | `block` | Layout |
| `--type-review-fb-inner-flex-direction` | flex-direction | `column` | Layout |
| `--type-review-fb-inner-justify-content` | justify-content | `flex-start` | Layout |
| `--type-review-fb-justify-content` | justify-content | `flex-start` | Layout |
| `--type-review-fb-recommend-align-items` | align-items | `center` | Layout |
| `--type-review-fb-recommend-display` | display | `flex` | Layout |
| `--type-review-fb-recommend-flex-direction` | flex-direction | `row` | Layout |
| `--type-review-fb-recommend-justify-content` | justify-content | `flex-start` | Layout |
| `--type-review-fb-top-align-items` | align-items | `center` | Layout |
| `--type-review-fb-top-display` | display | `flex` | Layout |
| `--type-review-fb-top-flex-direction` | flex-direction | `row` | Layout |
| `--type-review-fb-top-justify-content` | justify-content | `flex-start` | Layout |
| `--type-review-fb-body-p-text-align` | text-align | `inherit` | Positioning |
| `--type-review-fb-body-text-align` | text-align | `left` | Positioning |
| `--type-review-fb-bottom-text-align` | text-align | `left` | Positioning |
| `--type-review-fb-data-text-align` | text-align | `left` | Positioning |
| `--type-review-fb-dots-text-align` | text-align | `center` | Positioning |
| `--type-review-fb-head-text-align` | text-align | `left` | Positioning |
| `--type-review-fb-name-text-align` | text-align | `left` | Positioning |
| `--type-review-fb-recommend-text-align` | text-align | `left` | Positioning |
| `--type-review-fb-review-text-align` | text-align | `inherit` | Positioning |
| `--type-review-fb-role-text-align` | text-align | `left` | Positioning |
| `--type-review-fb-text-align` | text-align | `left` | Positioning |
| `--type-review-fb-top-text-align` | text-align | `left` | Positioning |
| `--type-review-fb-bottom-gap` | gap | `2px` | Spacing |
| `--type-review-fb-data-column-gap` | column-gap | `3px` | Spacing |
| `--type-review-fb-gap` | gap | `0` | Spacing |
| `--type-review-fb-head-column-gap` | column-gap | `6px` | Spacing |
| `--type-review-fb-head-margin-bottom` | margin-bottom | `8px` | Spacing |
| `--type-review-fb-inner-gap` | gap | `0` | Spacing |
| `--type-review-fb-inner-padding` | padding | `8px 12px` | Spacing |
| `--type-review-fb-margin-bottom` | margin-bottom | `12px` | Spacing |
| `--type-review-fb-name-margin-right` | margin-right | `4px` | Spacing |
| `--type-review-fb-padding` | padding | `12px` | Spacing |
| `--type-review-fb-recommend-column-gap` | column-gap | `3px` | Spacing |
| `--type-review-fb-role-margin-bottom` | margin-bottom | `4px` | Spacing |
| `--type-review-fb-top-gap` | gap | `8px` | Spacing |
| `--type-review-fb-top-margin-bottom` | margin-bottom | `4px` | Spacing |
| `--type-review-fb-body-font-family` | font-family | `\` | Typography |
| `--type-review-fb-body-font-size` | font-size | `12px` | Typography |
| `--type-review-fb-body-font-weight` | font-weight | `400` | Typography |
| `--type-review-fb-body-line-height` | line-height | `1.4` | Typography |
| `--type-review-fb-body-span-font-size` | font-size | `inherit` | Typography |
| `--type-review-fb-body-span-font-weight` | font-weight | `inherit` | Typography |
| `--type-review-fb-data-span-font-size` | font-size | `inherit` | Typography |
| `--type-review-fb-data-span-font-weight` | font-weight | `inherit` | Typography |
| `--type-review-fb-name-font-family` | font-family | `\` | Typography |
| `--type-review-fb-name-font-size` | font-size | `11px` | Typography |
| `--type-review-fb-name-font-weight` | font-weight | `600` | Typography |
| `--type-review-fb-name-span-font-size` | font-size | `inherit` | Typography |
| `--type-review-fb-name-span-font-weight` | font-weight | `inherit` | Typography |
| `--type-review-fb-recommend-span-font-size` | font-size | `10px` | Typography |
| `--type-review-fb-recommend-span-font-weight` | font-weight | `inherit` | Typography |
| `--type-review-fb-role-font-family` | font-family | `\` | Typography |
| `--type-review-fb-role-font-size` | font-size | `11px` | Typography |
| `--type-review-fb-role-font-weight` | font-weight | `600` | Typography |
| `--type-review-fb-role-span-font-size` | font-size | `inherit` | Typography |
| `--type-review-fb-role-span-font-weight` | font-weight | `inherit` | Typography |

## twitter-review

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-twitter-review-border` | border | `1px solid #dddddd` | Border & Radius |
| `--type-twitter-review-border-radius` | border-radius | `1rem` | Border & Radius |
| `--type-twitter-review-background-color` | color | `#ffffff` | Colors |
| `--type-twitter-review-content-color` | color | `#000` | Colors |
| `--type-twitter-review-content-span-color` | color | `#1d9bf0` | Colors |
| `--type-twitter-review-count-color` | color | `#9c9c9c` | Colors |
| `--type-twitter-review-avatar-height` | height | `36px` | Dimensions |
| `--type-twitter-review-avatar-width` | width | `36px` | Dimensions |
| `--type-twitter-review-count-div-min-width` | min-width | `60px` | Dimensions |
| `--type-twitter-review-count-svg-height` | height | `12px` | Dimensions |
| `--type-twitter-review-count-svg-width` | width | `12px` | Dimensions |
| `--type-twitter-review-username-svg-width` | width | `8px` | Dimensions |
| `--type-twitter-review-box-shadow` | box-shadow | `rgba(0, 0, 0, 0.07) 0 22px 32px -10px` | Shadow |
| `--type-twitter-review-count-div-gap` | gap | `4px` | Spacing |
| `--type-twitter-review-count-gap` | gap | `12px` | Spacing |
| `--type-twitter-review-gap` | gap | `16px` | Spacing |
| `--type-twitter-review-margin-bottom` | margin-bottom | `16px` | Spacing |
| `--type-twitter-review-padding` | padding | `16px` | Spacing |
| `--type-twitter-review-user-gap` | gap | `12px` | Spacing |
| `--type-twitter-review-username-gap` | gap | `4px` | Spacing |
| `--type-twitter-review-username-margin-top` | margin-top | `4px` | Spacing |
| `--type-twitter-review-content-font-size` | font-size | `14px` | Typography |
| `--type-twitter-review-content-line-height` | line-height | `1.5` | Typography |
| `--type-twitter-review-content-span-font-weight` | font-weight | `500` | Typography |
| `--type-twitter-review-count-font-size` | font-size | `12px` | Typography |
| `--type-twitter-review-line-height` | line-height | `1.4` | Typography |
| `--type-twitter-review-user-font-size` | font-size | `15px` | Typography |
| `--type-twitter-review-user-font-weight` | font-weight | `700` | Typography |
| `--type-twitter-review-username-font-size` | font-size | `12px` | Typography |
| `--type-twitter-review-username-font-weight` | font-weight | `400` | Typography |

## auto-swiper

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-auto-swiper-reviews-evaluation-border-radius` | border-radius | `16px` | Border & Radius |
| `--type-auto-swiper-reviews-evaluation-img-border-radius` | border-radius | `10px` | Border & Radius |
| `--type-auto-swiper-reviews-evaluation-background` | color | `var(--light-background)` | Colors |
| `--type-auto-swiper-reviews-evaluation-descr-color` | color | `var(--text-secondary)` | Colors |
| `--type-auto-swiper-reviews-evaluation-descr-span-color` | color | `inherit` | Colors |
| `--type-auto-swiper-reviews-evaluation-name-color` | color | `var(--text-secondary)` | Colors |
| `--type-auto-swiper-reviews-evaluation-stars-item-svg-color` | color | `#EAB734` | Colors |
| `--type-auto-swiper-reviews-evaluation-title-color` | color | `var(--text-primary)` | Colors |
| `--type-auto-swiper-reviews-evaluation-title-span-color` | color | `inherit` | Colors |
| `--type-auto-swiper-reviews-evaluation-stars-item-svg-height` | height | `12px` | Dimensions |
| `--type-auto-swiper-reviews-evaluation-stars-item-svg-width` | width | `12px` | Dimensions |
| `--type-auto-swiper-reviews-height` | height | `160px` | Dimensions |
| `--type-auto-swiper-reviews-min-width` | min-width | `280px` | Dimensions |
| `--type-auto-swiper-reviews-evaluation-align-items` | align-items | `center` | Layout |
| `--type-auto-swiper-reviews-evaluation-display` | display | `block` | Layout |
| `--type-auto-swiper-reviews-evaluation-flex-direction` | flex-direction | `column` | Layout |
| `--type-auto-swiper-reviews-evaluation-info-align-items` | align-items | `center` | Layout |
| `--type-auto-swiper-reviews-evaluation-info-display` | display | `flex` | Layout |
| `--type-auto-swiper-reviews-evaluation-info-flex-direction` | flex-direction | `column` | Layout |
| `--type-auto-swiper-reviews-evaluation-info-justify-content` | justify-content | `flex-start` | Layout |
| `--type-auto-swiper-reviews-evaluation-justify-content` | justify-content | `flex-start` | Layout |
| `--type-auto-swiper-reviews-evaluation-descr-text-align` | text-align | `center` | Positioning |
| `--type-auto-swiper-reviews-evaluation-img-text-align` | text-align | `center` | Positioning |
| `--type-auto-swiper-reviews-evaluation-info-text-align` | text-align | `center` | Positioning |
| `--type-auto-swiper-reviews-evaluation-name-text-align` | text-align | `center` | Positioning |
| `--type-auto-swiper-reviews-evaluation-stars-justify-content` | text-align | `center` | Positioning |
| `--type-auto-swiper-reviews-evaluation-title-text-align` | text-align | `center` | Positioning |
| `--type-auto-swiper-reviews-evaluation-box-shadow` | box-shadow | `0 2px 8px rgba(0, 0, 0, 0.1)` | Shadow |
| `--type-auto-swiper-reviews-evaluation-descr-margin-bottom` | margin-bottom | `16px` | Spacing |
| `--type-auto-swiper-reviews-evaluation-gap` | gap | `0` | Spacing |
| `--type-auto-swiper-reviews-evaluation-img-margin-bottom` | margin-bottom | `12px` | Spacing |
| `--type-auto-swiper-reviews-evaluation-info-gap` | gap | `8px` | Spacing |
| `--type-auto-swiper-reviews-evaluation-margin-bottom` | margin-bottom | `16px` | Spacing |
| `--type-auto-swiper-reviews-evaluation-padding` | padding | `0 10px` | Spacing |
| `--type-auto-swiper-reviews-evaluation-stars-gap` | gap | `1px` | Spacing |
| `--type-auto-swiper-reviews-evaluation-stars-margin-bottom` | margin-bottom | `8px` | Spacing |
| `--type-auto-swiper-reviews-evaluation-title-margin-bottom` | margin-bottom | `6px` | Spacing |
| `--type-auto-swiper-reviews-evaluation-descr-font-size` | font-size | `12px` | Typography |
| `--type-auto-swiper-reviews-evaluation-descr-font-weight` | font-weight | `400` | Typography |
| `--type-auto-swiper-reviews-evaluation-descr-line-height` | line-height | `120%` | Typography |
| `--type-auto-swiper-reviews-evaluation-descr-span-font-size` | font-size | `inherit` | Typography |
| `--type-auto-swiper-reviews-evaluation-descr-span-font-weight` | font-weight | `inherit` | Typography |
| `--type-auto-swiper-reviews-evaluation-name-font-size` | font-size | `12px` | Typography |
| `--type-auto-swiper-reviews-evaluation-name-font-weight` | font-weight | `700` | Typography |
| `--type-auto-swiper-reviews-evaluation-name-line-height` | line-height | `120%` | Typography |
| `--type-auto-swiper-reviews-evaluation-title-font-size` | font-size | `10px` | Typography |
| `--type-auto-swiper-reviews-evaluation-title-font-weight` | font-weight | `700` | Typography |
| `--type-auto-swiper-reviews-evaluation-title-line-height` | line-height | `1.2` | Typography |
| `--type-auto-swiper-reviews-evaluation-title-span-font-size` | font-size | `inherit` | Typography |
| `--type-auto-swiper-reviews-evaluation-title-span-font-weight` | font-weight | `inherit` | Typography |

## slider-results

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-slider-results-border` | border | `1px solid var(--border-color)` | Border & Radius |
| `--type-slider-results-border-radius` | border-radius | `12px` | Border & Radius |
| `--type-slider-results-background` | color | `var(--light-background)` | Colors |
| `--type-slider-results-subtitle-color` | color | `var(--text-secondary)` | Colors |
| `--type-slider-results-title-color` | color | `var(--text-primary)` | Colors |
| `--type-slider-results-card-image-height` | height | `auto` | Dimensions |
| `--type-slider-results-card-image-width` | width | `auto` | Dimensions |
| `--type-slider-results-margin` | margin | `20px 0` | Spacing |
| `--type-slider-results-padding` | padding | `12px` | Spacing |
| `--type-slider-results-subtitle-margin` | margin | `4px 0 0 0` | Spacing |
| `--type-slider-results-subtitle-font-size` | font-size | `14px` | Typography |
| `--type-slider-results-subtitle-line-height` | line-height | `20px` | Typography |
| `--type-slider-results-title-font-size` | font-size | `20px` | Typography |
| `--type-slider-results-title-font-weight` | font-weight | `700` | Typography |
| `--type-slider-results-title-line-height` | line-height | `28px` | Typography |

## customers-joined

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-customers-joined-badge-border-radius` | border-radius | `8px` | Border & Radius |
| `--type-customers-joined-border` | border | `none` | Border & Radius |
| `--type-customers-joined-border-radius` | border-radius | `12px` | Border & Radius |
| `--type-customers-joined-background` | color | `rgba(255, 255, 255, 0.95)` | Colors |
| `--type-customers-joined-badge-background` | color | `#e9e7e7` | Colors |
| `--type-customers-joined-badge-hover-background` | color | `var(--primary-color)` | Colors |
| `--type-customers-joined-badge-hover-text-color` | color | `var(--text-light)` | Colors |
| `--type-customers-joined-badge-text-color` | color | `var(--text-primary)` | Colors |
| `--type-customers-joined-title-text-color` | color | `var(--text-dark)` | Colors |
| `--type-customers-joined-max-width` | max-width | `400px` | Dimensions |
| `--type-customers-joined-title-text-align` | text-align | `center` | Positioning |
| `--type-customers-joined-box-shadow` | box-shadow | `0 4px 20px rgba(0, 0, 0, 0.1)` | Shadow |
| `--type-customers-joined-badge-padding` | padding | `4px 8px` | Spacing |
| `--type-customers-joined-content-gap` | gap | `10px` | Spacing |
| `--type-customers-joined-margin` | margin | `auto` | Spacing |
| `--type-customers-joined-padding` | padding | `12px` | Spacing |
| `--type-customers-joined-title-margin-bottom` | margin-bottom | `16px` | Spacing |
| `--type-customers-joined-badge-font-size` | font-size | `14px` | Typography |
| `--type-customers-joined-badge-font-weight` | font-weight | `500` | Typography |
| `--type-customers-joined-title-font-size` | font-size | `17px` | Typography |
| `--type-customers-joined-title-font-weight` | font-weight | `700` | Typography |

## progress-bars

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-progress-bars-popup-border-radius` | border-radius | `10px` | Border & Radius |
| `--type-progress-bars-popup-btns-button-border-radius` | border-radius | `12px` | Border & Radius |
| `--type-progress-bars-progress-bar-line-border-radius` | border-radius | `1234px` | Border & Radius |
| `--type-progress-bars-progress-bar-track-border-radius` | border-radius | `1234px` | Border & Radius |
| `--type-progress-bars-popup-background` | color | `#fff` | Colors |
| `--type-progress-bars-popup-bg-background` | color | `rgba(0, 0, 0, 0.4)` | Colors |
| `--type-progress-bars-popup-btns-button-background-color` | color | `var(--primary-color)` | Colors |
| `--type-progress-bars-popup-btns-button-color` | color | `var(--text-light)` | Colors |
| `--type-progress-bars-progress-bar-line-background-color` | color | `var(--progress)` | Colors |
| `--type-progress-bars-progress-bar-percent-color` | color | `var(--text-primary)` | Colors |
| `--type-progress-bars-progress-bar-track-background-color` | color | `var(--progress-track)` | Colors |
| `--type-progress-bars-progress-descr-color` | color | `var(--text-primary)` | Colors |
| `--type-progress-bars-popup-img-width` | width | `120px` | Dimensions |
| `--type-progress-bars-popup-min-width` | min-width | `260px` | Dimensions |
| `--type-progress-bars-progress-bar-line-height` | height | `9px` | Dimensions |
| `--type-progress-bars-item-margin-bottom` | margin-bottom | `15px` | Spacing |
| `--type-progress-bars-popup-btns-button-padding` | padding | `10px 16px` | Spacing |
| `--type-progress-bars-popup-btns-gap` | gap | `8px` | Spacing |
| `--type-progress-bars-popup-btns-margin-top` | margin-top | `15px` | Spacing |
| `--type-progress-bars-popup-padding` | padding | `12px` | Spacing |
| `--type-progress-bars-popup-title-margin-bottom` | margin-bottom | `15px` | Spacing |
| `--type-progress-bars-progress-descr-margin-bottom` | margin-bottom | `5px` | Spacing |
| `--type-progress-bars-popup-btns-button-font-size` | font-size | `12px` | Typography |
| `--type-progress-bars-popup-btns-button-font-weight` | font-weight | `800` | Typography |
| `--type-progress-bars-popup-btns-button-line-height` | line-height | `24px` | Typography |
| `--type-progress-bars-popup-title-font-size` | font-size | `14px` | Typography |
| `--type-progress-bars-popup-title-font-weight` | font-weight | `700` | Typography |
| `--type-progress-bars-progress-bar-percent-font-size` | font-size | `12px` | Typography |
| `--type-progress-bars-progress-bar-percent-font-weight` | font-weight | `600` | Typography |
| `--type-progress-bars-progress-descr-font-size` | font-size | `14px` | Typography |
| `--type-progress-bars-progress-descr-font-weight` | font-weight | `500` | Typography |

## progress-circle

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-progress-circle-popup-border-radius` | border-radius | `10px` | Border & Radius |
| `--type-progress-circle-popup-btns-button-border-radius` | border-radius | `12px` | Border & Radius |
| `--type-progress-circle-number-color` | color | `var(--text-primary)` | Colors |
| `--type-progress-circle-popup-background` | color | `#fff` | Colors |
| `--type-progress-circle-popup-bg-background` | color | `rgba(0, 0, 0, 0.4)` | Colors |
| `--type-progress-circle-popup-btns-button-background-color` | color | `var(--primary-color)` | Colors |
| `--type-progress-circle-popup-btns-button-color` | color | `var(--text-light)` | Colors |
| `--type-progress-circle-popup-btns-button-hover-background-color` | color | `color-mix(in srgb, var(--primary-color) 90%, black)` | Colors |
| `--type-progress-circle-popup-title-color` | color | `var(--text-primary)` | Colors |
| `--type-progress-circle-max-height` | max-height | `100px` | Dimensions |
| `--type-progress-circle-max-width` | max-width | `100px` | Dimensions |
| `--type-progress-circle-popup-img-width` | width | `100px` | Dimensions |
| `--type-progress-circle-popup-min-width` | min-width | `260px` | Dimensions |
| `--type-progress-circle-popup-box-shadow` | box-shadow | `0 10px 30px -2px rgba(27, 33, 58, 0.4)` | Shadow |
| `--type-progress-circle-margin` | margin | `0 auto 24px auto` | Spacing |
| `--type-progress-circle-popup-btns-button-padding` | padding | `8px 16px` | Spacing |
| `--type-progress-circle-popup-btns-gap` | gap | `6px` | Spacing |
| `--type-progress-circle-popup-img-margin-bottom` | margin-bottom | `12px` | Spacing |
| `--type-progress-circle-popup-padding` | padding | `14px` | Spacing |
| `--type-progress-circle-popup-title-margin-bottom` | margin-bottom | `12px` | Spacing |
| `--type-progress-circle-number-font-family` | font-family | `\` | Typography |
| `--type-progress-circle-number-font-size` | font-size | `0.8em` | Typography |
| `--type-progress-circle-number-font-weight` | font-weight | `800` | Typography |
| `--type-progress-circle-popup-btns-button-font-size` | font-size | `11px` | Typography |
| `--type-progress-circle-popup-btns-button-font-weight` | font-weight | `800` | Typography |
| `--type-progress-circle-popup-btns-button-letter-spacing` | letter-spacing | `0.21px` | Typography |
| `--type-progress-circle-popup-btns-button-line-height` | line-height | `24px` | Typography |
| `--type-progress-circle-popup-title-font-size` | font-size | `13px` | Typography |
| `--type-progress-circle-popup-title-font-weight` | font-weight | `700` | Typography |

## spinner

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-spinner-element-border` | border | `3px solid rgba(0, 0, 0, 0.1)` | Border & Radius |
| `--type-spinner-height` | height | `40px` | Dimensions |
| `--type-spinner-width` | width | `40px` | Dimensions |
| `--type-spinner-element-border-top-color` | border-top-color | `var(--primary-color)` | Typography |

## prices-list

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-prices-list-card-border-color` | color | `var(--button-disabled-background)` | Border & Radius |
| `--type-prices-list-card-border-radius` | border-radius | `16px` | Border & Radius |
| `--type-prices-list-card-border-width` | border-width | `0px` | Border & Radius |
| `--type-prices-list-card-selected-border-color` | color | `var(--progress-track)` | Border & Radius |
| `--type-prices-list-card-selected-border-width` | border-width | `0px` | Border & Radius |
| `--type-prices-list-inner-label-border` | border | `1px solid var(--button-background)` | Border & Radius |
| `--type-prices-list-inner-label-border-radius` | border-radius | `4px` | Border & Radius |
| `--type-prices-list-card-background-color` | color | `transparent` | Colors |
| `--type-prices-list-card-color` | color | `var(--button-disabled-background)` | Colors |
| `--type-prices-list-card-selected-background-color` | color | `#f0f0f0` | Colors |
| `--type-prices-list-data-cost-color` | color | `var(--text-secondary)` | Colors |
| `--type-prices-list-data-discount-span-background-color` | color | `#c8c4bb` | Colors |
| `--type-prices-list-data-discount-span-color` | color | `#fff` | Colors |
| `--type-prices-list-inner-bottom-color` | color | `var(--button-disabled-background)` | Colors |
| `--type-prices-list-inner-header-background` | color | `#c8c4bb` | Colors |
| `--type-prices-list-inner-header-color` | color | `#fff` | Colors |
| `--type-prices-list-inner-label-background` | color | `` | Colors |
| `--type-prices-list-inner-label-color` | color | `var(--button-background)` | Colors |
| `--type-prices-list-item-selected-data-color` | color | `var(--text-primary)` | Colors |
| `--type-prices-list-item-selected-data-cost-color` | color | `var(--button-disabled-background)` | Colors |
| `--type-prices-list-item-selected-data-discount-span-background-color` | color | `var(--primary-color)` | Colors |
| `--type-prices-list-item-selected-data-discount-span-color` | color | `var(--light-background)` | Colors |
| `--type-prices-list-item-selected-inner-bottom-color` | color | `var(--text-secondary)` | Colors |
| `--type-prices-list-item-selected-inner-header-background-color` | color | `var(--progress-track)` | Colors |
| `--type-prices-list-item-selected-price-left-color` | color | `var(--text-primary)` | Colors |
| `--type-prices-list-item-selected-price-old-color` | color | `var(--button-disabled-background)` | Colors |
| `--type-prices-list-item-selected-price-right-span-color` | color | `var(--text-primary)` | Colors |
| `--type-prices-list-price-left-color` | color | `var(--button-disabled-background)` | Colors |
| `--type-prices-list-price-old-color` | color | `#c8c4bb` | Colors |
| `--type-prices-list-price-right-span-first-child-color` | color | `var(--button-disabled-background)` | Colors |
| `--type-prices-list-price-right-span-last-child-color` | color | `var(--button-disabled-background)` | Colors |
| `--type-prices-list-card-min-height` | min-height | `85px` | Dimensions |
| `--type-prices-list-data-discount-span-max-height` | max-height | `20px` | Dimensions |
| `--type-prices-list-inner-header-height` | height | `28px` | Dimensions |
| `--type-prices-list-inner-label-right` | right | `12px` | Positioning |
| `--type-prices-list-inner-label-top` | top | `10px` | Positioning |
| `--type-prices-list-card-box-shadow` | box-shadow | `inset 0 0 1px 1px var(--button-disabled-background)` | Shadow |
| `--type-prices-list-card-hover-box-shadow` | box-shadow | `inset 0 0 1px 1px var(--progress-track), 0 4px 8px rgba(75, 52, 37, 0.1)` | Shadow |
| `--type-prices-list-card-selected-box-shadow` | box-shadow | `inset 0 0 1px 1px var(--progress-track)` | Shadow |
| `--type-prices-list-data-discount-span-padding` | padding | `1px 4px !important` | Spacing |
| `--type-prices-list-data-margin-bottom` | margin-bottom | `8px` | Spacing |
| `--type-prices-list-inner-body-padding` | padding | `8px 14px` | Spacing |
| `--type-prices-list-inner-bottom-padding` | padding | `8px 14px` | Spacing |
| `--type-prices-list-inner-header-padding` | padding | `4px` | Spacing |
| `--type-prices-list-inner-label-padding` | padding | `3px 5px` | Spacing |
| `--type-prices-list-item-margin` | margin | `0 0 12px 0` | Spacing |
| `--type-prices-list-price-left-margin-right` | margin-right | `1px` | Spacing |
| `--type-prices-list-price-old-not-last-child-margin-bottom` | margin-bottom | `4px` | Spacing |
| `--type-prices-list-price-old-padding` | padding | `0 4px` | Spacing |
| `--type-prices-list-data-cost-font-size` | font-size | `14px` | Typography |
| `--type-prices-list-data-cost-line-height` | line-height | `19px` | Typography |
| `--type-prices-list-data-discount-span-font-size` | font-size | `13px` | Typography |
| `--type-prices-list-data-discount-span-font-weight` | font-weight | `700` | Typography |
| `--type-prices-list-data-discount-span-line-height` | line-height | `1.2` | Typography |
| `--type-prices-list-data-font-size` | font-size | `16px` | Typography |
| `--type-prices-list-data-font-weight` | font-weight | `700` | Typography |
| `--type-prices-list-data-line-height` | line-height | `20px` | Typography |
| `--type-prices-list-inner-header-font-size` | font-size | `14px` | Typography |
| `--type-prices-list-inner-header-font-weight` | font-weight | `700` | Typography |
| `--type-prices-list-inner-label-font-weight` | font-weight | `700` | Typography |
| `--type-prices-list-margin` |  | `16px 0` | Typography |
| `--type-prices-list-price-left-font-weight` | font-weight | `700` | Typography |
| `--type-prices-list-price-left-span-first-child-font-size` | font-size | `16px` | Typography |
| `--type-prices-list-price-left-span-last-child-font-size` | font-size | `36px` | Typography |
| `--type-prices-list-price-left-span-last-child-line-height` | line-height | `33px` | Typography |
| `--type-prices-list-price-old-font-size` | font-size | `14px` | Typography |
| `--type-prices-list-price-old-line-height` | line-height | `19px` | Typography |
| `--type-prices-list-price-right-span-first-child-font-size` | font-size | `15px` | Typography |
| `--type-prices-list-price-right-span-first-child-font-weight` | font-weight | `700` | Typography |
| `--type-prices-list-price-right-span-first-child-line-height` | line-height | `18px` | Typography |
| `--type-prices-list-price-right-span-last-child-font-size` | font-size | `12px` | Typography |
| `--type-prices-list-price-right-span-last-child-font-weight` | font-weight | `400` | Typography |
| `--type-prices-list-price-right-span-last-child-line-height` | line-height | `15px` | Typography |

## paywall-selector

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-paywall-selector-hint-border-radius` | border-radius | `12px` | Border & Radius |
| `--type-paywall-selector-options-option-border-radius` | border-radius | `8px` | Border & Radius |
| `--type-paywall-selector-hint-background` | color | `var(--light-background)` | Colors |
| `--type-paywall-selector-hint-text-color` | color | `var(--text-primary)` | Colors |
| `--type-paywall-selector-option-selected-after-background` | color | `var(--active-element)` | Colors |
| `--type-paywall-selector-option-selected-after-color` | color | `var(--text-light)` | Colors |
| `--type-paywall-selector-options-input-checked-label-background` | color | `var(--primary-color)` | Colors |
| `--type-paywall-selector-options-input-checked-label-border-color` | color | `var(--primary-color)` | Colors |
| `--type-paywall-selector-options-input-checked-label-color` | color | `var(--text-light)` | Colors |
| `--type-paywall-selector-hint-arrow-height` | height | `25px` | Dimensions |
| `--type-paywall-selector-hint-arrow-img-height` | height | `24px` | Dimensions |
| `--type-paywall-selector-hint-arrow-img-width` | width | `18px` | Dimensions |
| `--type-paywall-selector-hint-arrow-width` | width | `100px` | Dimensions |
| `--type-paywall-selector-hint-text-max-width` | max-width | `250px` | Dimensions |
| `--type-paywall-selector-option-selected-after-height` | height | `20px` | Dimensions |
| `--type-paywall-selector-option-selected-after-width` | width | `20px` | Dimensions |
| `--type-paywall-selector-option-selected-after-right` | right | `8px` | Positioning |
| `--type-paywall-selector-option-selected-after-top` | top | `8px` | Positioning |
| `--type-paywall-selector-options-option-hover-box-shadow` | box-shadow | `0 4px 12px rgba(0, 0, 0, 0.1)` | Shadow |
| `--type-paywall-selector-hint-arrow-margin-top` | margin-top | `-6px` | Spacing |
| `--type-paywall-selector-hint-gap` | gap | `8px` | Spacing |
| `--type-paywall-selector-hint-padding` | padding | `10px` | Spacing |
| `--type-paywall-selector-hint-text-font-size` | font-size | `12px` | Typography |
| `--type-paywall-selector-hint-text-font-weight` | font-weight | `500` | Typography |
| `--type-paywall-selector-hint-text-line-height` | line-height | `1.5` | Typography |
| `--type-paywall-selector-option-selected-after-font-size` | font-size | `12px` | Typography |
| `--type-paywall-selector-option-selected-after-font-weight` | font-weight | `700` | Typography |

## payment-accordion

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-payment-accordion-inner-border-radius` | border-radius | `12px` | Border & Radius |
| `--type-payment-accordion-input-checked-round-border` | border | `2px solid #0583f4` | Border & Radius |
| `--type-payment-accordion-round-border` | border | `2px solid grey` | Border & Radius |
| `--type-payment-accordion-descr-checkmark-stroke` | color | `#0583f4` | Colors |
| `--type-payment-accordion-descr-color` | color | `var(--text-secondary)` | Colors |
| `--type-payment-accordion-descr-down-color` | color | `var(--text-secondary)` | Colors |
| `--type-payment-accordion-inner-background` | color | `var(--light-background)` | Colors |
| `--type-payment-accordion-round-before-background` | color | `#0583f4` | Colors |
| `--type-payment-accordion-title-color` | color | `var(--text-primary)` | Colors |
| `--type-payment-accordion-image-img-max-height` | max-height | `24px` | Dimensions |
| `--type-payment-accordion-round-before-height` | height | `10px` | Dimensions |
| `--type-payment-accordion-round-before-width` | width | `10px` | Dimensions |
| `--type-payment-accordion-round-height` | height | `18px` | Dimensions |
| `--type-payment-accordion-round-width` | width | `18px` | Dimensions |
| `--type-payment-accordion-descr-svg-top` | top | `2px` | Positioning |
| `--type-payment-accordion-input-checked-inner-box-shadow` | box-shadow | `0 8px 16px 0 rgba(75, 52, 37, 0.05)` | Shadow |
| `--type-payment-accordion-descr-main-plan-button-margin-bottom` | margin-bottom | `12px` | Spacing |
| `--type-payment-accordion-descr-quiz-list-padding` | padding | `12px 12px 12px 4px` | Spacing |
| `--type-payment-accordion-gap` | gap | `6px` | Spacing |
| `--type-payment-accordion-inner-padding` | padding | `12px` | Spacing |
| `--type-payment-accordion-round-before-margin` | margin | `2px` | Spacing |
| `--type-payment-accordion-top-gap` | gap | `10px` | Spacing |
| `--type-payment-accordion-descr-down-font-weight` | font-weight | `300` | Typography |
| `--type-payment-accordion-descr-font-size` | font-size | `13px` | Typography |
| `--type-payment-accordion-descr-font-weight` | font-weight | `700` | Typography |
| `--type-payment-accordion-descr-main-plan-button-font-size` | font-size | `14px` | Typography |
| `--type-payment-accordion-title-font-size` | font-size | `13px` | Typography |
| `--type-payment-accordion-title-font-weight` | font-weight | `700` | Typography |

## checkout-summary

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-checkout-summary-background` | color | `var(--light-background, #f8f9fa)` | Colors |
| `--type-checkout-summary-bottom-border-color` | color | `var(--border-color, #e0e0e0)` | Colors |
| `--type-checkout-summary-bottom-text-color` | color | `var(--text-secondary)` | Colors |
| `--type-checkout-summary-info-descr-text-color` | color | `var(--text-primary)` | Colors |
| `--type-checkout-summary-info-price-red-color` | color | `#ed827b` | Colors |
| `--type-checkout-summary-info-price-success-color` | color | `var(--active-element)` | Colors |
| `--type-checkout-summary-info-price-text-color` | color | `var(--text-primary)` | Colors |
| `--type-checkout-summary-info-text-color` | color | `var(--text-secondary)` | Colors |
| `--type-checkout-summary-line-border-color` | color | `var(--border-color, #e0e0e0)` | Colors |
| `--type-checkout-summary-totals-descr-text-color` | color | `var(--text-primary)` | Colors |
| `--type-checkout-summary-totals-discount-text-color` | color | `#ed827b` | Colors |
| `--type-checkout-summary-totals-sum-text-color` | color | `#ed827b` | Colors |
| `--type-checkout-summary-box-shadow` | box-shadow | `0 2px 8px rgba(0, 0, 0, 0.05)` | Shadow |
| `--type-checkout-summary-line-margin` | margin | `10px 0` | Spacing |
| `--type-checkout-summary-margin` | margin | `12px 0` | Spacing |
| `--type-checkout-summary-padding` | padding | `12px` | Spacing |
| `--type-checkout-summary-bottom-font-size` | font-size | `12px` | Typography |
| `--type-checkout-summary-info-descr-font-size` | font-size | `13px` | Typography |
| `--type-checkout-summary-info-descr-font-weight` | font-weight | `500` | Typography |
| `--type-checkout-summary-info-price-font-size` | font-size | `13px` | Typography |
| `--type-checkout-summary-info-price-font-weight` | font-weight | `700` | Typography |
| `--type-checkout-summary-totals-descr-font-family` | font-family | `\` | Typography |
| `--type-checkout-summary-totals-descr-font-size` | font-size | `16px` | Typography |
| `--type-checkout-summary-totals-descr-font-weight` | font-weight | `700` | Typography |
| `--type-checkout-summary-totals-sum-font-family` | font-family | `\` | Typography |
| `--type-checkout-summary-totals-sum-font-size` | font-size | `16px` | Typography |
| `--type-checkout-summary-totals-sum-font-weight` | font-weight | `700` | Typography |

## stripe-form

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-stripe-form-email-border` | border | `1px solid #e6e6e6` | Border & Radius |
| `--type-stripe-form-email-border-radius` | border-radius | `4px` | Border & Radius |
| `--type-stripe-form-payment-element-img-border-radius` | border-radius | `4px` | Border & Radius |
| `--type-stripe-form-submit-button-border-radius` | border-radius | `1000px` | Border & Radius |
| `--type-stripe-form-custom-terms-color` | color | `var(--text-secondary)` | Colors |
| `--type-stripe-form-custom-terms-link-color` | color | `var(--primary-color)` | Colors |
| `--type-stripe-form-email-background-color` | color | `#ffffff` | Colors |
| `--type-stripe-form-email-color` | color | `#262626` | Colors |
| `--type-stripe-form-email-focus-border-color` | color | `#30313d` | Colors |
| `--type-stripe-form-email-invalid-border-color` | color | `#df1b41` | Colors |
| `--type-stripe-form-email-readonly-color` | color | `gray` | Colors |
| `--type-stripe-form-floating-label-color` | color | `#262626` | Colors |
| `--type-stripe-form-payment-message-color` | color | `#df1b41` | Colors |
| `--type-stripe-form-submit-button-background` | color | `var(--button-background)` | Colors |
| `--type-stripe-form-submit-button-color` | color | `var(--text-light)` | Colors |
| `--type-stripe-form-submit-button-loading-background` | color | `var(--button-background) url(\` | Colors |
| `--type-stripe-form-button-spinner-height` | height | `16px` | Dimensions |
| `--type-stripe-form-button-spinner-width` | width | `16px` | Dimensions |
| `--type-stripe-form-submit-button-max-width` | max-width | `327px` | Dimensions |
| `--type-stripe-form-submit-button-min-height` | min-height | `48px` | Dimensions |
| `--type-stripe-form-submit-button-width` | width | `100%` | Dimensions |
| `--type-stripe-form-email-box-shadow` | box-shadow | `0px 1px 1px rgba(0, 0, 0, 0.03), 0px 3px 6px rgba(0, 0, 0, 0.02)` | Shadow |
| `--type-stripe-form-email-focus-box-shadow` | box-shadow | `0 0 0 3px rgba(237, 126, 28, 0.1)` | Shadow |
| `--type-stripe-form-custom-terms-margin-top` | margin-top | `12px` | Spacing |
| `--type-stripe-form-email-container-padding-bottom` | padding-bottom | `8px` | Spacing |
| `--type-stripe-form-email-padding` | padding | `10px 6px` | Spacing |
| `--type-stripe-form-express-checkout-margin` | margin | `20px 0` | Spacing |
| `--type-stripe-form-payment-element-padding-bottom` | padding-bottom | `16px` | Spacing |
| `--type-stripe-form-payment-message-margin-bottom` | margin-bottom | `16px` | Spacing |
| `--type-stripe-form-submit-button-margin` | margin | `0 auto` | Spacing |
| `--type-stripe-form-submit-button-padding` | padding | `14px 18px` | Spacing |
| `--type-stripe-form-custom-terms-font-size` | font-size | `12px` | Typography |
| `--type-stripe-form-custom-terms-line-height` | line-height | `16px` | Typography |
| `--type-stripe-form-custom-terms-link-text-decoration` | text-decoration | `underline` | Typography |
| `--type-stripe-form-custom-terms-text-align` | text-align | `center` | Typography |
| `--type-stripe-form-email-font-size` | font-size | `13px` | Typography |
| `--type-stripe-form-payment-message-font-size` | font-size | `14px` | Typography |
| `--type-stripe-form-payment-message-line-height` | line-height | `18px` | Typography |
| `--type-stripe-form-submit-button-font-size` | font-size | `13px` | Typography |
| `--type-stripe-form-submit-button-font-weight` | font-weight | `700` | Typography |
| `--type-stripe-form-submit-button-loading-background-size` | background-size | `auto 30%` | Typography |

## sale-timer

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-sale-timer-bg-border-radius` | border-radius | `10px` | Border & Radius |
| `--type-sale-timer-blue-border-radius` | border-radius | `10px` | Border & Radius |
| `--type-sale-timer-border-radius` | border-radius | `10px` | Border & Radius |
| `--type-sale-timer-right-black-border-radius` | border-radius | `10px` | Border & Radius |
| `--type-sale-timer-background` | color | `var(--button-background)` | Colors |
| `--type-sale-timer-bg-background` | color | `#fff` | Colors |
| `--type-sale-timer-bg-color` | color | `#000` | Colors |
| `--type-sale-timer-blue-background` | color | `var(--progress-track)` | Colors |
| `--type-sale-timer-blue-color` | color | `#fff` | Colors |
| `--type-sale-timer-color` | color | `#fff` | Colors |
| `--type-sale-timer-right-black-background` | color | `var(--light-background)` | Colors |
| `--type-sale-timer-right-black-color` | color | `var(--text-primary)` | Colors |
| `--type-sale-timer-bg-min-height` | min-height | `80px` | Dimensions |
| `--type-sale-timer-blue-max-width` | max-width | `96px` | Dimensions |
| `--type-sale-timer-right-black-height` | height | `88px` | Dimensions |
| `--type-sale-timer-blue-top` | top | `-8px` | Positioning |
| `--type-sale-timer-bg-padding-bottom` | padding-bottom | `15px` | Spacing |
| `--type-sale-timer-blue-account-margin-top` | margin-top | `8px` | Spacing |
| `--type-sale-timer-blue-margin` | margin | `-10px auto 0` | Spacing |
| `--type-sale-timer-blue-old-margin-top` | margin-top | `10px` | Spacing |
| `--type-sale-timer-blue-padding` | padding | `5px` | Spacing |
| `--type-sale-timer-gap` | gap | `15px` | Spacing |
| `--type-sale-timer-margin` | margin | `25px 0` | Spacing |
| `--type-sale-timer-padding` | padding | `12px` | Spacing |
| `--type-sale-timer-right-black-margin` | margin | `0 4px` | Spacing |
| `--type-sale-timer-right-black-padding-top` | padding-top | `25px` | Spacing |
| `--type-sale-timer-right-black-span-margin-bottom` | margin-bottom | `10px` | Spacing |
| `--type-sale-timer-right-text-margin-bottom` | margin-bottom | `12px` | Spacing |
| `--type-sale-timer-text-margin-bottom` | margin-bottom | `12px` | Spacing |
| `--type-sale-timer-bg-font-size` | font-size | `13px` | Typography |
| `--type-sale-timer-blue-account-font-size` | font-size | `16px` | Typography |
| `--type-sale-timer-blue-account-font-weight` | font-weight | `700` | Typography |
| `--type-sale-timer-blue-font-size` | font-size | `10px` | Typography |
| `--type-sale-timer-blue-percent-font-size` | font-size | `12px` | Typography |
| `--type-sale-timer-right-black-font-size` | font-size | `12px` | Typography |
| `--type-sale-timer-right-black-span-font-weight` | font-weight | `700` | Typography |
| `--type-sale-timer-right-text-font-size` | font-size | `12px` | Typography |
| `--type-sale-timer-right-text-line-height` | line-height | `16px` | Typography |
| `--type-sale-timer-text-font-size` | font-size | `12px` | Typography |
| `--type-sale-timer-text-line-height` | line-height | `16px` | Typography |

## timer-sticky

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-timer-sticky-button-border-radius` | border-radius | `8px` | Border & Radius |
| `--type-timer-sticky-content-border-radius` | border-radius | `16px` | Border & Radius |
| `--type-timer-sticky-button-background` | color | `var(--button-background)` | Colors |
| `--type-timer-sticky-button-color` | color | `var(--text-light)` | Colors |
| `--type-timer-sticky-content-background-color` | color | `var(--light-background)` | Colors |
| `--type-timer-sticky-counter-color` | color | `var(--text-primary)` | Colors |
| `--type-timer-sticky-descr-color` | color | `var(--text-secondary)` | Colors |
| `--type-timer-sticky-button-min-height` | min-height | `36px` | Dimensions |
| `--type-timer-sticky-content-max-width` | max-width | `508px` | Dimensions |
| `--type-timer-sticky-content-min-height` | min-height | `56px` | Dimensions |
| `--type-timer-sticky-top` | top | `8px` | Positioning |
| `--type-timer-sticky-z-index` | z-index | `99` | Positioning |
| `--type-timer-sticky-content-box-shadow` | box-shadow | `0 4px 12px rgba(0, 0, 0, 0.1)` | Shadow |
| `--type-timer-sticky-button-margin-top` | margin-top | `4px` | Spacing |
| `--type-timer-sticky-button-padding` | padding | `6px 12px` | Spacing |
| `--type-timer-sticky-content-gap` | gap | `4px` | Spacing |
| `--type-timer-sticky-content-padding` | padding | `8px 10px` | Spacing |
| `--type-timer-sticky-inner-gap` | gap | `4px` | Spacing |
| `--type-timer-sticky-margin-bottom` | margin-bottom | `48px` | Spacing |
| `--type-timer-sticky-button-font-size` | font-size | `12px` | Typography |
| `--type-timer-sticky-button-font-weight` | font-weight | `700` | Typography |
| `--type-timer-sticky-counter-font-family` | font-family | `'Courier New', monospace` | Typography |
| `--type-timer-sticky-counter-font-size` | font-size | `16px` | Typography |
| `--type-timer-sticky-counter-font-weight` | font-weight | `700` | Typography |
| `--type-timer-sticky-counter-line-height` | line-height | `140%` | Typography |
| `--type-timer-sticky-descr-font-size` | font-size | `12px` | Typography |
| `--type-timer-sticky-descr-font-weight` | font-weight | `400` | Typography |
| `--type-timer-sticky-descr-line-height` | line-height | `135%` | Typography |

## toggle

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--toggle-slider-border-radius` | border-radius | `999px` | Border & Radius |
| `--toggle-slider-knob-border-radius` | border-radius | `50%` | Border & Radius |
| `--toggle-wrapper-border` | border | `2px solid #a199c7` | Border & Radius |
| `--toggle-wrapper-border-radius` | border-radius | `14px` | Border & Radius |
| `--toggle-label-color` | color | `inherit` | Colors |
| `--toggle-slider-background` | color | `#e5e7eb` | Colors |
| `--toggle-slider-checked-background` | color | `#4f46e5` | Colors |
| `--toggle-slider-knob-background` | color | `#ffffff` | Colors |
| `--toggle-wrapper-background` | color | `#fbfaff` | Colors |
| `--toggle-wrapper-hover-border-color` | color | `#655d8c` | Colors |
| `--type-toggle-container-background` | color | `transparent` | Container |
| `--type-toggle-container-border` | border | `none` | Container |
| `--type-toggle-container-border-radius` | border-radius | `0` | Container |
| `--type-toggle-container-margin` | margin | `16px 0` | Container |
| `--type-toggle-container-padding` | padding | `0` | Container |
| `--toggle-slider-height` | height | `24px` | Dimensions |
| `--toggle-slider-knob-height` | height | `20px` | Dimensions |
| `--toggle-slider-knob-translate-x` | width | `20px` | Dimensions |
| `--toggle-slider-knob-width` | width | `20px` | Dimensions |
| `--toggle-slider-width` | width | `44px` | Dimensions |
| `--toggle-wrapper-max-width` | width | `480px` | Dimensions |
| `--toggle-slider-knob-box-shadow` | box-shadow | `0 1px 3px rgba(0,0,0,0.15)` | Effects |
| `--toggle-slider-knob-left` | margin-left | `2px` | Spacing |
| `--toggle-slider-knob-top` | margin-top | `2px` | Spacing |
| `--toggle-wrapper-padding` | padding | `9px 14px` | Spacing |
| `--toggle-label-font-family` | font-family | `'SF Pro Display', sans-serif` | Typography |
| `--toggle-label-font-weight` | font-weight | `500` | Typography |
| `--toggle-wrapper-font-family` | font-family | `'SF Pro Display', sans-serif` | Typography |
| `--toggle-wrapper-font-size` | font-size | `14px` | Typography |
| `--toggle-wrapper-font-weight` | font-weight | `500` | Typography |

## personalization-block

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-personalization-block-item-b-color` | color | `var(--text-primary)` | Colors |
| `--type-personalization-block-text-color` | color | `var(--text-secondary)` | Colors |
| `--type-personalization-block-item-img-height` | height | `18px` | Dimensions |
| `--type-personalization-block-item-img-width` | width | `18px` | Dimensions |
| `--type-personalization-block-item-b-margin-top` | margin-top | `2px` | Spacing |
| `--type-personalization-block-item-gap` | gap | `8px` | Spacing |
| `--type-personalization-block-item-margin-bottom` | margin-bottom | `6px` | Spacing |
| `--type-personalization-block-item-padding-bottom` | padding-bottom | `6px` | Spacing |
| `--type-personalization-block-margin` | margin | `16px 0` | Spacing |
| `--type-personalization-block-padding` | padding | `12px 0` | Spacing |
| `--type-personalization-block-item-b-font-size` | font-size | `13px` | Typography |
| `--type-personalization-block-item-b-font-weight` | font-weight | `700` | Typography |
| `--type-personalization-block-item-font-size` | font-size | `13px` | Typography |
| `--type-personalization-block-text-font-size` | font-size | `12px` | Typography |
| `--type-personalization-block-text-font-weight` | font-weight | `500` | Typography |
| `--type-personalization-block-text-line-height` | line-height | `1.3` | Typography |

## payment-terms

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-payment-terms-border` | border | `1px solid var(--border-color)` | Border & Radius |
| `--type-payment-terms-border-radius` | border-radius | `8px` | Border & Radius |
| `--type-payment-terms-a-color` | color | `var(--primary-color)` | Colors |
| `--type-payment-terms-background` | color | `var(--light-background)` | Colors |
| `--type-payment-terms-color` | color | `var(--text-primary)` | Colors |
| `--type-payment-terms-em-color` | color | `var(--text-secondary)` | Colors |
| `--type-payment-terms-strong-color` | color | `var(--text-dark)` | Colors |
| `--type-payment-terms-margin` | margin | `10px 0` | Spacing |
| `--type-payment-terms-p-margin` | margin | `0 0 8px 0` | Spacing |
| `--type-payment-terms-padding` | padding | `10px 12px` | Spacing |
| `--type-payment-terms-font-size` | font-size | `12px` | Typography |
| `--type-payment-terms-line-height` | line-height | `1.6` | Typography |
| `--type-payment-terms-p-font-size` | font-size | `12px` | Typography |
| `--type-payment-terms-p-line-height` | line-height | `1.5` | Typography |
| `--type-payment-terms-strong-font-weight` | font-weight | `700` | Typography |

## video

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-video-player-border-radius` | border-radius | `8px` | Border & Radius |
| `--type-video-player-max-height` | max-height | `500px` | Dimensions |
| `--type-video-player-width` | width | `100%` | Dimensions |
| `--type-video-margin` | margin | `16px 0` | Spacing |

## audio

| variable | type | default | subgroup |
| --- | --- | --- | --- |
| `--type-audio-button-border-radius` | border-radius | `999px` | Border & Radius |
| `--type-audio-track-border-radius` | border-radius | `12px` | Border & Radius |
| `--type-audio-button-bg` | color | `#fff` | Colors |
| `--type-audio-button-color` | color | `#333` | Colors |
| `--type-audio-icon-circle-bg` | color | `#6200ee` | Colors |
| `--type-audio-icon-color` | color | `#fff` | Colors |
| `--type-audio-progress-bg` | text | `linear-gradient(90deg, #f7363e 0%, #9c27b0 100%)` | Colors |
| `--type-audio-scrubber-bg` | color | `#fff` | Colors |
| `--type-audio-time-color` | color | `#666` | Colors |
| `--type-audio-track-bg` | text | `linear-gradient(90deg, #e0e4e8 0%, #c5cad0 100%)` | Colors |
| `--type-audio-button-height` | height | `auto` | Dimensions |
| `--type-audio-button-width` | width | `auto` | Dimensions |
| `--type-audio-icon-circle-height` | height | `36px` | Dimensions |
| `--type-audio-icon-circle-width` | width | `36px` | Dimensions |
| `--type-audio-scrubber-height` | height | `16px` | Dimensions |
| `--type-audio-scrubber-width` | width | `16px` | Dimensions |
| `--type-audio-timeline-max-width` | max-width | `400px` | Dimensions |
| `--type-audio-track-height` | height | `8px` | Dimensions |
| `--type-audio-button-justify-content` | justify-content | `center` | Layout |
| `--type-audio-button-box-shadow` | box-shadow | `0 2px 8px rgba(0, 0, 0, 0.1)` | Shadow |
| `--type-audio-button-gap` | gap | `10px` | Spacing |
| `--type-audio-button-margin-bottom` | margin-bottom | `12px` | Spacing |
| `--type-audio-button-padding` | padding | `10px 18px` | Spacing |
| `--type-audio-button-font-size` | font-size | `15px` | Typography |
| `--type-audio-button-font-weight` | font-weight | `500` | Typography |
| `--type-audio-button-line-height` | line-height | `1.2` | Typography |
| `--type-audio-time-font-size` | font-size | `12px` | Typography |
| `--type-audio-time-font-weight` | font-weight | `400` | Typography |
| `--type-audio-time-line-height` | line-height | `1.2` | Typography |

## Other blocks (summary)

These blocks have theme variables but aren't documented in full here — grep `scripts/theme_parsed.json` by block name if you need them.

| block | variable count |
| --- | ---: |
| `range-slider` | 32 |
| `dimension-input` | 29 |
| `tos-check` | 27 |
| `select-autocomplete` | 26 |
| `block-back-time-counter` | 23 |
| `spin-wheel` | 21 |
| `send-download-link` | 19 |
| `weight-scroller` | 19 |
| `height-scroller` | 19 |
| `safe-checkout-banners` | 18 |
| `number-scroller` | 16 |
| `scratch-discount` | 13 |
| `powered-stripe` | 10 |
| `liking` | 9 |
| `stripe-address-element` | 7 |
| `container` | 2 |
| `paddle-form` | 1 |
| `subscriptions-list` | 1 |
