# Interaction, Keyboard and Accessibility

Sources:
- https://developer.gnome.org/hig/guidelines/pointer-touch.html
- https://developer.gnome.org/hig/guidelines/keyboard.html
- https://developer.gnome.org/hig/guidelines/accessibility.html
- https://developer.gnome.org/hig/patterns/feedback/tooltips.html

## Contents

- [Pointer and Touch](#pointer-and-touch)
- [Secondary Actions](#secondary-actions)
- [Scrolling, Panning and Zooming](#scrolling-panning-and-zooming)
- [Keyboard Shortcuts](#keyboard-shortcuts)
- [Access Keys](#access-keys)
- [Keyboard Navigation](#keyboard-navigation)
- [Accessibility](#accessibility)
- [Testing Matrix](#testing-matrix)

## Pointer and Touch

- Make the UI easy to use with every pointing device: mouse, touchpad, touch,
  graphics tablet, trackball, trackpoint, joystick.
- Design for low pointer precision and a range of physical abilities.
- Make click targets large enough to hit comfortably.
- Do not rely on controls that exist only on some pointing devices.
- Avoid actions that are physically hard, such as double-clicking or chording
  (pressing several buttons at once).
- Do not name input devices or buttons in UI text. Do not tell users to "move
  the mouse".
- Never rely on pointer hover to reveal actions or essential information.
- Every action possible with a pointing device must also be possible with a
  keyboard.
- Do not use the middle mouse button in app designs.

## Secondary Actions

The secondary action typically opens a context menu for the item under the
pointer.

- Use it only to show additional actions for the pointed-at item.
- Do not use it for alternative actions such as delete or remove.
- Show a context menu only when there is a relevant set of items to expose.
- Make secondary actions reachable from the keyboard.

## Scrolling, Panning and Zooming

Views that scroll (for example, documents and web pages):

| Operation | Mouse | Touchpad | Touchscreen |
| --- | --- | --- | --- |
| Scroll | Scroll wheel | Two-finger drag | Single-finger drag |
| Zoom | Ctrl+scroll wheel | Pinch | Pinch |

Views that pan (for example, image viewers and maps):

| Operation | Mouse | Touchpad | Touchscreen |
| --- | --- | --- | --- |
| Pan | Click+drag | Click+drag or tap then drag | Single-finger drag |
| Zoom | Scroll wheel | Two-finger drag or pinch | Pinch |

Additional rules:

- Pressing *Esc* while a pointer operation is in progress (drag-and-drop,
  drawing, resizing) must cancel it.
- Three- and four-finger gestures are reserved by GNOME on both touchpad and
  touchscreen. Avoid them.
- Drags from the top and bottom screen edges are reserved. Avoid them.
- Two-finger gestures and drags from the left and right screen edges are
  available to apps.

## Keyboard Shortcuts

- Every action must be possible from the keyboard. Test the app using only a
  keyboard.
- Use the standard GNOME shortcuts (see `references/reference.md`) whenever the
  app supports that function.
- Assign shortcuts to the most commonly used actions, but do not assign
  shortcuts to everything.
- For non-standard shortcuts:
  - Prefer `Ctrl` plus a letter.
  - Use `Shift+Ctrl` plus a letter to reverse or extend another shortcut
    (`Ctrl+Z` undo, `Shift+Ctrl+Z` redo).
  - Choose mnemonics that are easy to remember.
  - Never use `Alt` for shortcuts; it conflicts with access keys.
  - Never use `Super`; GNOME reserves it for system shortcuts.
  - Avoid the legacy system-reserved shortcuts listed in
    `references/reference.md`.
  - Avoid awkward reaches; prefer one-handed shortcuts for frequent actions.
- In GTK, shortcuts are *accelerators*. Prefer `<Primary>` in accelerator
  definitions so the toolkit maps it to the platform modifier. The HIG documents
  the GNOME desktop conventions, which use Ctrl.
- In the keyboard shortcuts dialog, group shortcuts into sections. Section titles
  follow menu-bar conventions, except that general shortcuts go in "General"
  instead of "File". Split a long section with unnamed subsections.

## Access Keys

Access keys (GTK: *mnemonics*) let people hold `Alt` plus a key to operate a
labelled control. The access key is shown as an underlined letter while `Alt`
is held.

- Give every labelled control an access key where possible.
- Prefer the first letter of the label, the first letter of another word, or a
  better association (for example, "x" in *Extra Large*).
- Avoid thin letters such as lowercase `i` and `l`, and descenders such as `g`
  and `y`, unless unavoidable.
- If not every control can get one, prioritize the most frequently used controls.
  If the first letter is taken, use an easy-to-remember consonant; use vowels
  only after consonants.
- Remember that access keys are translated with their labels, so conflicts can
  appear in other languages.

## Keyboard Navigation

- Every part of the UI must be reachable and operable with the keyboard, mainly
  with `Tab`.
- Focus order follows the widget tree and is usually logical by default. Test it
  and fix it when it is not.
- When possible, play the alert sound when `Tab` cannot move focus (for example,
  at the first character of a text field when pressing Left, or when trying
  multi-select in a single-selection dialog).
- A control's label must come immediately before its control in focus order, so
  the label's access key focuses or activates the control.
- Where possible, arrow keys must move through the UI directionally.
- Custom widgets must support the standard navigation keys.

| Keys | Function |
| --- | --- |
| `Tab` | Move focus to the next control |
| `Shift+Tab` | Move focus to the previous control |
| `Ctrl+Tab` | Move focus to the next control when `Tab` has another function (primarily text entries) |
| `Shift+Ctrl+Tab` | Move focus to the previous control when `Tab` has another function |
| `Return` | Activate the focused control or content item |
| `Space` | Toggle the state of a control |
| `F10` | Open the primary or secondary menu |
| `Menu` / `Shift+F10` | Open the context menu for the focused location |
| `Esc` | Close the current transient container: menu, popover, or dialog |

## Accessibility

Accessibility is part of every guideline, not a separate pass.

- Every interface element needs a short, descriptive accessible name; this is
  what screen readers announce.
- GTK provides default accessible descriptions for many widgets. Override or add
  names when the default is missing or less helpful than an app-specific
  description.
- Do not use color as the only cue; do not add flashing or blinking elements.
- Custom widgets must expose the correct accessible role, name, and state.

## Testing Matrix

Run all five checks before calling the UI done.

| Check | How | Pass condition |
| --- | --- | --- |
| High contrast | Enable in system accessibility settings or GTK Inspector | All parts of the UI render correctly |
| Large text | Enable in accessibility settings | Layout stays intact and every label is readable |
| Keyboard only | Unplug or ignore the pointer; use `Tab`, arrows, `Enter`, `Space`, `Esc` | Every element is reachable and operable; focus order is logical |
| Screen reader | Enable the screen reader | Every element is announced with an accurate name; the app remains usable with the display off |
| On-screen keyboard | Use the OSK for all text input | Every text field can be filled and submitted |

Also test `Esc` cancelling a drag or drawing operation.
