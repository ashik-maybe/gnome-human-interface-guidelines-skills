# Containers

Sources:
- https://developer.gnome.org/hig/patterns/containers/windows.html
- https://developer.gnome.org/hig/patterns/containers/header-bars.html
- https://developer.gnome.org/hig/patterns/containers/popovers.html
- https://developer.gnome.org/hig/patterns/containers/utility-panes.html
- https://developer.gnome.org/hig/patterns/containers/boxed-lists.html
- https://developer.gnome.org/hig/patterns/containers/grid-views.html
- https://developer.gnome.org/hig/patterns/containers/list-column-views.html
- https://developer.gnome.org/hig/patterns/containers/selection-mode.html

## Contents

- [Windows](#windows)
- [Header Bars](#header-bars)
- [Popovers](#popovers)
- [Utility Panes](#utility-panes)
- [Lists at a Glance](#lists-at-a-glance)
- [Boxed Lists](#boxed-lists)
- [Grid Views](#grid-views)
- [List and Column Views](#list-and-column-views)
- [Selection and Edit Modes](#selection-and-edit-modes)

## Windows

Windows are the main containers for app UI.

### Primary Windows

- Host the main app functionality and appear on launch.
- Primary windows are independent: closing one must not close other primary
  windows.
- An app may use a single primary window or allow several at once (common in
  viewers and editors).
- All primary windows must be resizable.
- Default size must fit the content: large documents or video need enough space
  to view and edit without enlarging first; small UIs should open smaller rather
  than leave large blank areas.

### Secondary Windows

- Secondary windows must belong to a primary window; closing the primary closes
  them.
- They hold supplemental controls or information, or options for one content
  item (for example, a document properties window).
- They are typically modal to their parent. Non-modal is acceptable only when
  the secondary window provides equivalent functionality to the primary (for
  example, an email popped out into its own window).
- Never stack secondary windows.
- Secondary windows should not be larger than their parent and should have
  limited, simple content.
- In modern Libadwaita, prefer `AdwDialog`-based dialogs to separate secondary
  windows: `AdwAlertDialog`, `AdwPreferencesDialog`, `AdwAboutDialog`. HIG pages
  that name `AdwPreferencesWindow` or `AdwAboutWindow` refer to the deprecated
  window variants (deprecated in Libadwaita 1.6).

### Window Behavior

- `Ctrl+W` closes the current window or tab.
- `Esc` closes a modal window/dialog.
- When an app restores a view or content item on restart, it must also restore
  the previous window size.
- GTK 4 / Libadwaita: `AdwApplicationWindow` or `GtkApplicationWindow` for the
  primary window; `AdwDialog` / `AdwAlertDialog` / `AdwPreferencesDialog` /
  `AdwAboutDialog` for dialogs.

## Header Bars

A header bar spans the top of the window. It can be dragged, hosts window
management controls, and contains app controls.

### Layout

- Arrange controls at three alignment points: start, center, and end (left,
  center, right in left-to-right locales).
- Typical contents: main actions at the start (*New*, *Add*, *Open*, *Back*), a
  window heading or view switcher in the center, menus at the end.
- Keep only a small number of controls in a header bar. This keeps primary
  functionality clear and lets the bar shrink to narrow widths.
- Update header bar content with the current view or mode; shown controls depend
  on context.
- Always leave some blank space for dragging the window.
- Every control in a primary window header bar must have a tooltip.

### Button Appearance

- Header bar buttons should appear without a visible background or border where
  possible. This is automatic for icon-only buttons, icon-and-label buttons, and
  split buttons.
- Avoid these button types in primary window header bars:
  - Text-label-only buttons.
  - Suggested and destructive action styles.
  - Linked button groups.
  
  They keep their background/border and look inconsistent in a header bar. Add
  an icon to a label-only button (button content), or use spacing instead of
  linked style.
- These restrictions do not apply to action dialogs, which may use label-only
  buttons.

### Grouping

- Group related buttons to show their relationship (for example, back and
  forward).
- Group by adding space between button sets: insert a separator with the
  `spacer` style class (or a `toolbar` style class where appropriate). This is
  preferred over linked buttons, whose background is not removed in a header
  bar.
- A split button (`AdwSplitButton`) is another way to group a main action with
  its dropdown.
- GTK 4 / Libadwaita: `AdwHeaderBar` or `GtkHeaderBar`, with `AdwToolbarView` as
  the window content container; `AdwButtonContent` for icon+label; style classes
  `spacer`, `toolbar`.

## Popovers

A popover is an overlay attached to a button that opens and closes it. It can
hold different elements: lists of items, view options, tool palettes.

- Do not mix too many different control types in one popover. Group controls of
  the same type together.
- Add a heading only when the popover's purpose is ambiguous.
- Do not add *Close* or *Done* buttons; they are usually unnecessary.
- Keep popovers small and simple. Rule of thumb: never cover more than a third
  of the parent window.
- Ensure `Esc` closes an open popover.
- GTK 4: `GtkPopover` (menus use `GtkPopoverMenu`).

## Utility Panes

A utility pane is a vertical panel at the side of a window for additional
controls, locations, or information related to the main view (tools palette,
history, spell-check results, metadata).

- Popovers are an alternative when the content is small.
- Place the pane on the left if it affects the main view (visual/functional
  hierarchy), and on the right if it is subordinate to the main view.
- A pane may be permanent or transient; transient panes are toggled by the user
  or shown while a feature is in use.
- Unlike a sidebar, a utility pane does not intersect the header bar.
- Make it adaptive: when there is not enough width, it overlaps the main view
  instead of squeezing it. Use a flap-style split view.
- If visibility can be toggled, bind `F9` to toggle it.
- Libadwaita: `AdwOverlaySplitView` inside `AdwToolbarView`.

## Lists at a Glance

| Need | Use |
| --- | --- |
| Small, static list mixing controls and information (preferences, recent files) | Boxed list (`GtkListBox` with `.boxed-list`, or `AdwPreferencesGroup`) |
| Very large or dynamic list, or need for columns and sorting | List view / column view (`GtkListView`, `GtkColumnView`) |
| Grid of images or thumbnails | Grid view (`GtkGridView`) |

All three list types can share one data model (`Gio.ListModel`) to offer
alternative views of the same collection.

## Boxed Lists

Boxed lists are common for small lists that mix controls and information: app
preferences, short lists of recent documents, pickers.

### Structure and Rows

- Use for relatively small, static lists. For large or dynamic lists, use list
  views.
- Organize semantically, like menus. Several lists in one view act as sections;
  give each a heading if needed.
- A row may be informational, contain controls, or act as a link to another
  view.
- Rows that open another view get a trailing `go-next-symbolic` arrow.
- A row with controls generally has one control and at most two.
- Clicking the row background must trigger its control.
- Controls are focusable; the row itself is not. This lets keyboard focus move
  directly between controls and neighboring rows.
- Differentiate multiple text elements in a row by size, weight, and color.
- Use symbolic icons in rows to avoid visual overload.
- Give lists a minimum and maximum width to support adaptive scaling.

### Predefined Rows

| Row | Contents | Libadwaita |
| --- | --- | --- |
| Switch row | Title, subtitle, switch | `AdwSwitchRow` (or `AdwActionRow` + `GtkSwitch`) |
| Action row | Title, subtitle, control | `AdwActionRow` |
| Combo row | Title, subtitle, drop-down selection | `AdwComboRow` |
| Entry row | Text entry and editing | `AdwEntryRow` |
| Spin row | Number with plus/minus buttons | `AdwSpinRow` |
| Property row | Property name and value | `AdwActionRow` (read-only) |
| Expander row | Expands to reveal additional rows | `AdwExpanderRow` |
| Button row | Title, start icon, end icon | `AdwButtonRow` |

Predefined rows are the basis for custom rows; prefer them.

### Editable Lists

- Add rows with an add button above the list, or an add button row at the end of
  the list.
- Place a remove button at the end of each row.
- If rows can be reordered:
  - Add drag handles at the start of each row.
  - Replace the remove button with a menu button whose items are *Move Up*,
    *Move Down*, and *Remove*. The move items are required for accessibility.
- Use pill buttons for a single action that needs attention or separation from
  the content above; otherwise use button rows (`AdwButtonRow`) or list rows.
- Button row labels follow button guidance, including ellipses. When the row
  opens a new view, replace the ellipsis with a trailing rightwards arrow.

## Grid Views

Grid views show a grid of images (document thumbnails, background chooser).

- Wherever possible, each item gets a unique thumbnail.
- Order items usefully; most recently added is often best.
- Minimize visual distraction so the content shines. Outline cells only when
  images have irregular shapes or inconsistent appearance.
- Consider offering a list view for the same collection when extra metadata
  (dates, authors) matters.
- Test at the full range of window sizes and resolutions. Give the grid a
  maximum width to avoid uncomfortably long rows.
- GTK 4: `GtkGridView`.

## List and Column Views

List views handle very large or dynamic lists. Column views add columns and
sortable headers.

- Keep rows simple and regular: usually one or two elements.
- Differentiate multiple text elements with font size and weight.
- Use symbolic icons.
- Use a default order that is most useful to users.
- Give list and column views a minimum and maximum width for adaptive scaling.
- Column sorting:
  - Show an up or down arrow in the sorted column header.
  - Natural order (down arrow): alphabetical, smallest number first, earliest
    date first, checked items first.
  - Reverse order (up arrow): reverse alphabetical, largest number first, most
    recent date first, unchecked items first.
  - Clicking an unsorted header sorts it in natural order (down arrow).
  - Clicking a naturally sorted header sorts it in reverse order (up arrow).
- GTK 4: `GtkListView`, `GtkColumnView`.

## Selection and Edit Modes

Both modes act on a collection view (content grid or list, sidebar list) to
modify multiple items. Both are alternative modes that the user activates.

### Selection Mode

- Use only for large collections where managing multiple items at once is a
  common, intensive task.
- Do not add it just because items have different actions. If acting on items
  individually is enough, use a context menu.
- Use only when there are at least three bulk actions. With fewer, keep the
  action visible permanently or use edit mode.

Behavior:

- In normal mode, show a checkbox over each item on hover. Clicking it selects
  the item. Secondary click and touch long-press must also select an item.
- When one or more items are selected, selection mode is active.
- In selection mode:
  - Clicking anywhere on an item toggles its selection.
  - The header bar shows a cancel button and a heading indicating the number of
    selected items.
  - An action bar at the bottom shows the available actions.
- GTK 4 / Libadwaita: `GtkActionBar` for actions; style class `.selection-mode`
  on selection check buttons.

### Edit Mode

- Use for a distinct editing task on an entire collection, separate from the
  primary interaction (for example, editing a playlist while the main task is
  playback).
- Do not use a separate edit mode when editing is the primary interaction; show
  editing controls by default.
- Use only when each item has a small number of actions, typically two or three,
  that fit comfortably over or alongside the item.
- Trigger edit mode with a dedicated edit button; provide a *Done* button to
  leave it.
