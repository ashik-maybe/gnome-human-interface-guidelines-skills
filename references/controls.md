# Controls

Sources:
- https://developer.gnome.org/hig/patterns/controls/buttons.html
- https://developer.gnome.org/hig/patterns/controls/menus.html
- https://developer.gnome.org/hig/patterns/controls/switches.html
- https://developer.gnome.org/hig/patterns/controls/text-fields.html
- https://developer.gnome.org/hig/patterns/controls/checkboxes.html
- https://developer.gnome.org/hig/patterns/controls/radio-buttons.html
- https://developer.gnome.org/hig/patterns/controls/drop-downs.html
- https://developer.gnome.org/hig/patterns/controls/sliders.html
- https://developer.gnome.org/hig/patterns/controls/spin-buttons.html
- https://developer.gnome.org/hig/patterns/controls/overlaid.html

## Contents

- [Choosing a Control](#choosing-a-control)
- [Buttons](#buttons)
- [Menus](#menus)
- [Switches](#switches)
- [Text Fields](#text-fields)
- [Checkboxes](#checkboxes)
- [Radio Buttons](#radio-buttons)
- [Drop-Down Lists](#drop-down-lists)
- [Sliders](#sliders)
- [Spin Buttons](#spin-buttons)
- [Overlaid Controls](#overlaid-controls)

## Choosing a Control

| Need | Control |
| --- | --- |
| Binary feature/setting with clear on/off | Switch (`GtkSwitch`, `AdwSwitchRow`); preferred over checkbox |
| Binary option where a switch label cannot express both states | Two radio buttons |
| One choice from a small set, each option needs a label | Radio buttons (`GtkCheckButton` group) |
| One choice from a long set, or tight space | Drop-down (`GtkDropDown`, `AdwComboRow`); never fewer than 3 items |
| One choice from 2 options | Radio buttons or linked toggle buttons; not a drop-down |
| Exact numeric value matters | Spin button (`GtkSpinButton`, `AdwSpinRow`) |
| Fixed range, relative adjustment, live feedback | Slider (`GtkScale`) |
| Command or action | Button (`GtkButton`) |
| App-wide or view commands | Menu (`GtkMenuButton` + `GtkPopoverMenu`) |
| Fewer controls over content while idle | Overlaid controls (`GtkOverlay` + `.osd`) |

## Buttons

- Follow the header bar button rules for buttons in header bars.
- Outside header bars, a button contains either an icon or a label, not both.
- Use at most one or two different button widths in a window. Adjacent buttons
  must have the same width.
- Never assign actions to double-clicking or right-clicking a button.
- Make invalid buttons insensitive instead of showing an error when clicked.
- Labels are short imperative verbs in header capitalization: *Save*, *Update*.
  Consider how the label grows in translation.

### Toggle Buttons

- Toggle buttons switch between set (pushed in) and unset (popped out).
- Use for modes or settings with an obvious binary nature, generally when space
  is limited (an alternative to switches).
- Linked toggle buttons select one of several options when options are not
  binary and have short labels. They are mainly for tight spaces such as list
  rows or header bars. When space allows, prefer radio buttons.

### Button Styles

- `suggested-action`: highlights the affirmative action or next step.
- `destructive-action`: warns about potentially damaging consequences.
- At most one button using either style per view.
- `pill`: a rounded text button in open space that is a primary action for the
  view; also useful on `AdwStatusPage`.
- `circular`: for a group of small buttons placed close together; less common.
- GTK 4 / Libadwaita: `GtkButton`, `GtkToggleButton`, `AdwButtonContent`,
  `AdwSplitButton`; style classes `suggested-action`, `destructive-action`,
  `pill`, `circular`, `flat`.

## Menus

GNOME apps use primary, secondary, and context menus.

### Menu Items

- Label commands with verbs and settings with adjectives, in header
  capitalization.
- Items may include checkboxes or radio buttons.
- A single item may toggle its label between two obvious opposite actions (for
  example, *Play* / *Pause*). Do not use this technique for settings; use check
  boxes or radio buttons.
- Give every menu item an access key. Reusing an access key in different menus
  is fine; never duplicate one within the same menu.

### Size and Structure

- Menus contain 3–12 items; submenus contain 3–6 items.
- Order by importance, task order, or expected frequency.
- The top and bottom items are easiest to notice and target; reserve them for
  important or interesting functionality.
- Group similar items. Put single-item groups at the top or bottom, or group
  them with other single items.
- Never mix action, checkbox, and radio items in one group.
- Never nest submenus.

### Primary Menus

- Most apps have a primary menu for standard app-wide features.
- Button icon: `open-menu-symbolic`. Tooltip and accessible label: *Main Menu*.
- Position: at the end of the header bar (right in Western locales).
- If the window uses hierarchical navigation, show the primary menu only on the
  top-level view; use a secondary menu on other views if needed.
- If the window has a sidebar, place the primary menu above the sidebar list.
- Put these standard items in a group at the end, when the app supports them:
  - *Preferences*
  - *Keyboard Shortcuts*
  - *Help*
  - *About App* (with the app name, for example *About Photos*). Every primary
    menu must include this.
- Do not include *Close* or *Quit* in the primary menu.

### Secondary Menus

- Live in the header bar and contain actions and settings for the current view
  or content item (document, contact, conversation, photo).
- Typically used with hierarchical navigation and sidebars.
- Optional; only add one when there are enough actions or options.
- Do not repeat primary menu items such as *Preferences* and *About*.
- GTK 4: `GtkMenuButton`, `GtkPopoverMenu`.

## Switches

- Use for features, settings, or hardware with clear on/off logic.
- Switches are generally preferred to check boxes: larger target, fits modern
  layouts, more action-oriented.
- Use only for genuinely binary options. If the label cannot communicate both
  states, use radio buttons instead.
- Label switches with nouns in header capitalization: *Automatic Location*,
  *Notifications*. Give the label an access key.
- The active/inactive background can differ from the physical switch position to
  show a feature is switched on but not yet online (for example, while
  connecting).
- If a feature is disabled or unavailable, make the switch insensitive.
- GTK 4: `GtkSwitch`; Libadwaita: `AdwSwitchRow`.

## Text Fields

Text fields accept single-line text.

- Use for text input such as search or messaging. For forms and preferences, an
  entry row (`AdwEntryRow`) is often preferable.
- Every text field needs a placeholder or a label. Placeholders are often
  preferred for cleaner layouts, but use a label when the field's purpose is
  unclear while it contains text.
- The Text Fields page specifies header capitalization for text field labels and
  an access key on the label. (The general writing-style table lists field
  labels under sentence capitalization; follow the Text Fields page for this
  control.)
- Placeholders may be phrased like labels, or as an instruction ending in an
  ellipsis when the field performs an action: *Search for a city…*, *Write a
  message…*.
- Size the field to the expected content to give a visual cue about input
  length.
- For a property or setting, apply changes on `Return` or when the field loses
  focus.
- Buttons and icons may be embedded in a field for feedback (spinner) or common
  actions (clear). Use symbolic style.
- Validation:
  - Prefer positive feedback when the content is valid over negative feedback
    while it is invalid; this avoids distracting people mid-edit.
  - Prefer real-time feedback as the field is edited over waiting for focus
    loss.
- Passwords: use the dedicated password entry (`GtkPasswordEntry`), which hides
  text and offers a reveal button. Use it for any sensitive text.
- Suggestions: offer completions as the user types where helpful (for example,
  previous locations in an address field).
- Tags/tokens: for fields such as an email *To* field, show each item as a
  removable tag. Entry tags currently need a custom implementation; see the GTK
  4 demo's *Tagged Entry*.
- GTK 4: `GtkEntry`, `GtkTextView`, `GtkPasswordEntry`; Libadwaita:
  `AdwEntryRow`, `AdwPasswordEntryRow`.

## Checkboxes

- Checkboxes control binary options or properties. Switches are generally
  preferred, but a checkbox can be more suitable in some layouts.
- Labels use sentence capitalization: *Use custom font*.
- The label must make the effect of both checked and unchecked states clear:
  *Show icons in menus*.
- Avoid negative labels: *Play alert sound* is better than *Disable alert
  sound*.
- If both states cannot be described clearly, use two radio buttons instead so
  each state can have a label.
- Clicking a checkbox must not change the values of other controls. It may
  change their sensitivity or visibility.
- If toggling a checkbox changes the sensitivity of other controls, place the
  checkbox immediately above the controls it affects.
- Mixed state for multi-item selections:
  - Show the mixed state when the property is set for some selected items and
    unset for others.
  - First click: check and apply the setting to all selected items.
  - Second click: uncheck and unset it for all selected items.
  - Third click: return to mixed and restore each item's original value.
- GTK 4: `GtkCheckButton`.

## Radio Buttons

- Radio buttons select one option from a set. Each option gets its own label,
  which makes them better than switches when options need explanation.
- Best for small sets where all options can be shown. For long sets, use a
  drop-down.
- One option must always be selected, except for a mixed property across
  multiple selected items.
- Labels use sentence capitalization: *Single click to open*.
- GTK 4: `GtkCheckButton` in a group.

## Drop-Down Lists

- Select one item from a mutually exclusive set.
- Use when the option list is long, the hidden options are obvious from the
  label and current selection (for example, *Month* with *January* selected), or
  space is tight such as in a header bar.
- Otherwise radio buttons may be better because they show all options.
- Never use a drop-down with fewer than three items. For two options, use radio
  or toggle buttons.
- Label the control and its items with sentence capitalization.
- Give the label an access key to focus the drop-down.
- Give every item an access key. Access keys must be unique within the enclosing
  window or dialog, not just the menu.
- GTK 4: `GtkDropDown`; Libadwaita: `AdwComboRow`.

## Sliders

- Select a value from a fixed, ordered range: seeking media, volume, image
  adjustments.
- Use when the range is fixed and ordered, relative adjustment matters more than
  an absolute value, real-time rate control is useful, or there are many
  possible values.
- If the range has no fixed minimum or maximum, use a spin button instead.
- Provide real-time feedback as the slider moves.
- Follow placement conventions (for example, a video seek bar at the bottom of
  the window); in that position it needs no label. Otherwise identify it with a
  text label or icon.
- Mark significant values with text or tick marks when helpful (left, center,
  right on an audio balance control).
- When exact values are sometimes needed, link the slider to a text field or
  spin button.
- GTK 4: `GtkScale`.

## Spin Buttons

- A text field for a range of values with buttons to increase or decrease by a
  fixed amount.
- Use only when the exact numeric value is meaningful or useful; otherwise use a
  slider.
- Label with sentence capitalization and an access key that focuses the spin
  button.
- Right-justify the numeric content unless the locale convention requires
  otherwise, so values align in columns.
- Link a spin button with a slider only when approximate and exact control are
  both useful, immediate feedback is possible, and real-time rate control
  matters.
- GTK 4: `GtkSpinButton`; Libadwaita: `AdwSpinRow`.

## Overlaid Controls

- Semi-transparent controls placed over window content, shown when needed so
  fewer controls are visible while idle. Classic example: video player controls.
- Do not overlay controls when they obscure content needed to judge effects (for
  example, image editing).
- Follow established conventions: left/right browse buttons in image viewers;
  player controls at the bottom edge for video.
- Show controls when the pointer moves over the content or when a touch device
  taps it.
- Controls may be attached to the content/window edge or float freely.
- GTK 4 / Libadwaita: `GtkOverlay`; style class `.osd` (combine with `.toolbar`
  for floating toolbars).
