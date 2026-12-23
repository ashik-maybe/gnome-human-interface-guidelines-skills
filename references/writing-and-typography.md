# Writing and Typography

Sources:
- https://developer.gnome.org/hig/guidelines/writing-style.html
- https://developer.gnome.org/hig/guidelines/typography.html

## Contents

- [Writing Style](#writing-style)
- [Capitalization](#capitalization)
- [Headings](#headings)
- [Ellipses and Periods](#ellipses-and-periods)
- [Typography](#typography)
- [Unicode Characters](#unicode-characters)

## Writing Style

- Keep interface text short and to the point. Fewer words improve comprehension
  and reduce translation expansion, but do not shorten until the meaning is
  lost. A clear three-word label beats an ambiguous one-word label.
- Use a neutral perspective and tone. Avoid "you" and "my". When something must
  be described as belonging to the user, prefer "your" over "my" (for example,
  *Your Records*).
- Use words and concepts familiar to the people using the app, not terms from
  the underlying system. Domain terms are good; for example, a medical app may
  say "chart".
- When referring to UI parts, use standard GNOME terms such as "pointer" and
  "window".
- Write for translation:
  - Never build a sentence out of text in several controls. It will break in
    other languages.
  - Avoid Latin abbreviations such as "i.e." and "e.g."; they translate poorly
    and can be unintelligible to screen readers. Use "for example" instead.

## Capitalization

Two capitalization styles are used in GNOME interfaces.

| Style | Use for | Capitalize | Examples |
| --- | --- | --- | --- |
| Header capitalization | Headings (header bars, tab titles, view titles) and short control labels that do not form sentences (buttons, switches, menu items, tooltips) | Words of 4+ letters; verbs of any length; nouns of any length; first and last word; each part of hyphenated words | *Create a Document*, *Find and Replace*, *Document Cannot Be Found*, *Self-Test* |
| Sentence capitalization | Labels that form sentences or run on to other text (check boxes, radio buttons, sliders, text entry boxes, field labels, combo box labels) and explanatory/body text (dialogs, notifications) | First word and normally capitalized words such as proper nouns | *The document cannot be found in this location*, *Finding results for London* |

Page-specific rules that differ from this table (for example, text field labels
on the Text Fields page) are noted in `references/controls.md`. Follow the rule
for the control you are writing.

## Headings

- Standard headings are not complete sentences. Omit auxiliary verbs and
  articles: *Three Documents Updated*, not *Three Documents Have Been Updated*.
- Standard headings normally use header capitalization.
- An informal heading may be written as a regular sentence: include auxiliary
  verbs and articles, use sentence capitalization, and keep bold weight. For
  example: **File has changed on disk**, **App is potentially unsafe**. Toasts
  and banners use this informal style.

## Ellipses and Periods

- Use an ellipsis (`…`) at the end of a label only when further input or
  confirmation is required before the action can run: *Save As…*, *Find…*,
  *Delete…*.
- Do not add an ellipsis to labels such as *Properties* or *Preferences*. They
  open windows with more functionality, but the label describes no action that
  needs further input first.
- Text generally should not end with a period, including headings, descriptions,
  and text written as a complete sentence.
- Use periods only when splitting a paragraph into multiple sentences, or in a
  longer multi-paragraph text.

## Typography

- Use the default system font wherever possible. GNOME's default is Adwaita Sans,
  a custom variant of Inter.
- Do not position text over graphical backgrounds or textures; contrast and
  readability suffer, especially for visual impairments.
- Minimize the number of font sizes and weights. Use smaller/lighter text for
  less important information and heavier/darker text for important information.
- Avoid italic or oblique faces.
- Do not capitalize every letter.
- Do not hard-code font styles or sizes; they interfere with accessibility
  features. Use the standard styles below, or express sizes as relative values.

### Standard Text Styles

Available in GTK 4 (not GTK 3). Use these style classes instead of custom CSS.

| GNOME style | CSS class | Use for |
| --- | --- | --- |
| Body | `body` | Default control labels and descriptive UI text |
| Heading | `heading` | UI headings: window titles, headings for groups of controls |
| Caption | `caption` | Small text accompanying body text |
| Caption Heading | `caption-heading` | Heading paired with caption text |
| Title | `large-title` | Largest display headings in greeters and assistants; use only with plenty of whitespace |
| Title 1–4 | `title-1`, `title-2`, `title-3`, `title-4` | Display headings, including placeholder and welcome graphics |

## Unicode Characters

Use proper Unicode characters in UI strings.

| Character | Code point | Use | Avoid |
| --- | --- | --- | --- |
| “ | U+201C | Opening double quotation mark | `"` |
| ” | U+201D | Closing double quotation mark | `"` |
| ’ | U+2019 | Apostrophe | `'` |
| × | U+00D7 | Multiplication sign, e.g. 1024×768 | `x` |
| … | U+2026 | Ellipsis | `...` |
| • | U+2022 | Bullet | `*` |
| – | U+2013 | Ranges, e.g. 1–9 | `-` |
| U+202F | Narrow no-break space | Between number and unit, e.g. 32 GB | normal space |
