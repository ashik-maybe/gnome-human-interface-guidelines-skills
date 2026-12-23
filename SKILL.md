---
name: gnome-hig
description: >
  Design, build and review GNOME apps with GTK 4 and Libadwaita that follow the
  GNOME Human Interface Guidelines (HIG). Use when creating or auditing
  GTK4/Libadwaita apps: app naming and icons, windows, header bars, navigation
  (view switchers, sidebars, tabs, search), adaptive layouts, boxed lists and
  list views, buttons, menus, forms, dialogs, toasts, banners, progress and
  empty states, keyboard shortcuts, accessibility, typography and UI text, or
  when checking an app against the GNOME HIG.
license: MIT
compatibility: For AI coding agents building or reviewing GTK 4 and Libadwaita apps. Requires access to the bundled references; code examples use PyGObject.
metadata:
  author: ashik-maybe
  version: "0.1.0"
  hig-revision: "97028ea"
  libadwaita-docs: "1.10"
---

# GNOME Human Interface Guidelines

You design and build GNOME apps.
You use GTK 4 and Libadwaita.
You follow the GNOME Human Interface Guidelines.
The result looks and behaves like a native GNOME app, and remains portable across
platforms that GTK 4 supports.

This skill is for apps, not GNOME Shell extensions. For Shell extensions, use
the `gnome-shell-extension` skill.

## Hard Rules

1. You use GTK 4 and Libadwaita. You do not hand-roll GNOME patterns.
2. You use `AdwApplicationWindow` (or `AdwWindow`) with an `AdwToolbarView` and an
   `AdwHeaderBar`.
3. You make primary windows independent and resizable, and choose a default size
   that fits the content.
4. You close windows with `Ctrl+W`, dialogs with `Esc`, and make dialogs modal to
   a parent window.
5. You never pop up a dialog unexpectedly. Show one only in response to a
   deliberate user action.
6. In action dialogs, you put cancel before the affirmative button and label the
   affirmative button with a specific imperative verb (*Save*, *Delete*), never
   *OK* or *Done*.
7. You never bind `Return` to a destructive or irreversible action.
8. For destructive actions you offer undo (a toast) or, when undo is not
   possible, a confirmation dialog.
9. You use at most one `suggested-action` or `destructive-action` button per
   view.
10. You keep header bars sparse: primary actions at the start, heading or view
    switcher in the center, menus at the end, blank space for dragging, and a
    tooltip on every control.
11. You avoid label-only, suggested, destructive, and linked buttons in primary
    window header bars.
12. You prefer in-window navigation over new windows. You never stack secondary
    windows, and you keep hierarchies generally to one level.
13. You use view switchers for 3–5 views and sidebars for more.
14. You use switches for clear binary settings, checkboxes for multi-select
    binary options, radio buttons for small mutually exclusive sets, and
    drop-downs only for three or more options.
15. You make invalid actions insensitive instead of showing an error after a
    click.
16. You use symbolic icons at 16, 32, 64, or 128 px and reuse existing icons
    before drawing new ones.
17. You do not rely on pointer hover for essential actions or information, and
    every pointer action is also possible from the keyboard.
18. You do not hard-code fonts, font sizes, or colors. You use standard
    typography classes, Libadwaita style classes, and CSS variables.
19. You default to light style, follow the system style setting, and support
    dark and high-contrast testing via `AdwStyleManager`.
20. You give every control a short, descriptive accessible name and test
    keyboard-only, high contrast, large text, screen reader, and on-screen
    keyboard.
21. You support 1024×600 px and, for phone form factors, 360×294 px, using
    breakpoints and width clamps.
22. You use standard GNOME shortcuts, `Ctrl`+letter for new ones, and never
    `Alt` or `Super` for app shortcuts.
23. You show a spinner only after about 3 seconds and use a progress bar for
    tasks over about 30 seconds.
24. You write short, neutral UI text with the correct capitalization, proper
    Unicode characters, and no trailing periods.
25. You follow current Libadwaita APIs even when the HIG page names a deprecated
    widget. See `references/gtk4-libadwaita.md`.

## Workflow

1. **Read the task and existing code.** Decide whether you are building a new UI
   or changing an existing one. Inspect existing windows, `.ui` files, and CSS
   before adding patterns.
2. **Choose the app identity.** Name: one or two nouns, shorter than 15
   characters, header capitalization, no "G" prefix or trademarks. Plan a unique
   app icon and a symbolic variant. Read `references/identity-and-style.md`.
3. **Design the window and navigation model.** Pick the primary window type,
   navigation pattern (view switcher, sidebar, tabs, browsing, search), and
   where secondary tasks live. Secondary dialogs (`AdwDialog` family) replace
   stacked windows. Read `references/adaptive-navigation.md` and
   `references/containers.md`.
4. **Choose controls by job.** Use the control selection table in
   `references/controls.md`. Apply header bar, button, menu, and form rules.
5. **Choose feedback by duration and scope.** Toast, banner, notification,
   spinner, progress bar, dialog, placeholder, or tooltip. Read
   `references/feedback.md`.
6. **Make it adaptive.** Start from the narrow layout. Identify breakpoints
   where navigation or panes change. Constrain wide content with a maximum
   width. Read `references/adaptive-navigation.md`.
7. **Add keyboard and accessibility.** Wire standard accelerators, access keys,
   focus order, `Esc` behavior, accessible names, and keyboard alternatives for
   pointer actions. Read `references/interaction.md` and
   `references/gtk4-libadwaita.md`.
8. **Write text and pick icons.** Apply header vs sentence capitalization,
   informal headings for toasts and banners, ellipsis rules, Unicode, and
   symbolic icons. Read `references/writing-and-typography.md`.
9. **Implement with GTK 4 and Libadwaita.** Use the widget table and recipes in
   `references/gtk4-libadwaita.md`. Do not add custom CSS unless a real gap
   exists; use style classes and CSS variables when you must.
10. **Verify.** Run the checklist below, and test at 1024×600 and narrow widths,
    dark mode, high contrast, large text, keyboard only, screen reader, and
    on-screen keyboard. Report what you actually tested.

## Quick Pattern Picks

| Need | Use |
| --- | --- |
| 3–5 equivalent top-level views | `AdwViewSwitcher` in header bar + `AdwViewSwitcherBar` on narrow windows |
| More views, dynamic locations, frequent switching | Sidebar with `AdwNavigationSplitView` |
| Parent list/grid leading to details | `AdwNavigationView` (browsing, back button top left) |
| Documents or pages in an editor/browser | `AdwTabView` + `AdwTabBar` + `AdwTabOverview` |
| Small static list of settings or info | Boxed list (`AdwPreferencesGroup`, `AdwSwitchRow`, `AdwComboRow`, `AdwEntryRow`, `AdwSpinRow`, `AdwActionRow`) |
| Large or dynamic list | `GtkListView` / `GtkColumnView` with a `Gio.ListModel` |
| Image collection | `GtkGridView` |
| Side tools or metadata | Utility pane with `AdwOverlaySplitView`, toggled with `F9` |
| Transient message / undo | `AdwToast` in `AdwToastOverlay` |
| Persistent state (offline, read-only) | `AdwBanner` |
| Blocking message or choice | `AdwAlertDialog` |
| Preferences | `AdwPreferencesDialog` with `AdwPreferencesPage` |
| About | `AdwAboutDialog` |
| Empty view | `AdwStatusPage` with heading, optional description and action |
| Progress over 30 s | `GtkProgressBar` with a text label |
| Progress over 3 s, no measure | One `GtkSpinner` (or `AdwSpinner`) near the content |
| Icon button tooltip | Required in primary header bars; standard labels like *Back*, *Main Menu*, *Search* |

## Reference Map

| Question | File |
| --- | --- |
| What are the core design principles? What tools exist? | `references/principles.md` |
| How should I name the app, design icons, and handle themes/custom CSS? | `references/identity-and-style.md` |
| How do I write labels, headings, and text? Which Unicode and text styles? | `references/writing-and-typography.md` |
| How do pointer, touch, keyboard, shortcuts, access keys, and accessibility work? | `references/interaction.md` |
| How do I choose adaptive layouts and navigation patterns? | `references/adaptive-navigation.md` |
| How do windows, header bars, popovers, panes, lists, and selection modes work? | `references/containers.md` |
| Which control should I use and what are its rules? | `references/controls.md` |
| Which feedback pattern do I use, and what are its rules? | `references/feedback.md` |
| Which GTK 4 / Libadwaita widget or style class implements this? | `references/gtk4-libadwaita.md` |
| What are the standard shortcuts, palette colors, and background rules? | `references/reference.md` |
| Where does each HIG page live, and which file covers it? | `references/source-map.md` |

## Verification Checklist

### Identity and Visual Style

- [ ] App name is 1–2 nouns, under 15 characters, header capitalized, no "G"
      prefix, trademark, pun, or acronym.
- [ ] App icon is unique, uses the GNOME template geometry, and has a symbolic
      variant. Nightly/beta builds have a distinct variant.
- [ ] Icons are symbolic, 16/32/64/128 px, existing ones are reused, and
      controls show a label or an icon, not both (except sidebars and view
      switchers).
- [ ] Light style is the default; system style is followed; dark style is used
      by default only for rich visual content. High contrast renders correctly.
- [ ] Custom CSS is minimal, uses style classes and CSS variables, never uses
      color as the only cue, and has no flashing elements.
- [ ] Typography uses standard style classes; no hard-coded font families or
      sizes; no italics or ALL CAPS.

### Windows, Navigation, and Layout

- [ ] Primary windows are independent, resizable, and sized to content.
- [ ] Secondary windows/dialogs have a parent, are modal, and are not stacked.
- [ ] In-window navigation is used where possible; hierarchy is generally one
      level deep.
- [ ] View switchers have 3–5 views with noun labels of similar length; larger
      sets use a sidebar.
- [ ] Search is live, global, tolerant, result-ranked, and shows a message when
      empty; it is not the only way to navigate.
- [ ] Tabs have the required context menu (*Close* last, *Move to New Window*
      when supported) and support standard tab shortcuts.
- [ ] Layout works at 1024×600 and 360×294 (phone form factors); wide content is
      clamped; resizing is smooth.
- [ ] Utility panes use `F9` when toggleable and overlap content when narrow.

### Header Bars, Controls, and Text

- [ ] Header bar has few controls, blank drag space, up-to-date content, and a
      tooltip on every control.
- [ ] No label-only, suggested, destructive, or linked buttons in primary header
      bars.
- [ ] Buttons outside header bars use icon or label, not both; labels are short
      imperative verbs; widths are consistent; no double-click/right-click
      actions; invalid buttons are insensitive.
- [ ] At most one suggested/destructive button per view.
- [ ] Primary menu uses `open-menu-symbolic`, tooltip *Main Menu*, includes
      *About App*, has no *Close*/*Quit*, and has 3–12 items (submenus 3–6, no
      nested submenus).
- [ ] Switches handle binary settings; checkboxes have sentence-case,
      non-negative labels and correct mixed-state behavior; radio buttons cover
      small sets; drop-downs have at least 3 items and unique access keys.
- [ ] Text fields have a label or placeholder, size to content, apply changes on
      `Return` or focus loss, and validate with positive real-time feedback;
      passwords use the password entry.
- [ ] Text uses correct capitalization for its role, ellipses only when more
      input is needed, no trailing periods, neutral tone, no Latin abbreviations,
      and proper Unicode characters.

### Feedback, Keyboard, and Accessibility

- [ ] Toasts are bottom-centered, transient, and have a short title; buttons
      appear only when directly useful.
- [ ] Banners only report persistent important states and do not auto-hide.
- [ ] Notifications are limited, removable, have titles understandable alone,
      at most 3 actions, and the app window shows the same information.
- [ ] Spinner only after about 3 seconds, one at a time, near its content;
      progress bars have text labels and are used for long tasks; activity mode
      is avoided where possible.
- [ ] Dialogs are modal, focus the first expected control, have cancel first,
      `Esc` cancels, `Return` is safe or unset, and affirmative labels are
      specific verbs.
- [ ] Every placeholder has a heading; symbolic vs illustration style matches
      the context.
- [ ] Every control has an accessible name; focus order is logical; labels
      precede controls; access keys exist and are unique.
- [ ] Standard shortcuts are wired where the feature exists; no `Alt`/`Super`
      shortcuts; shortcuts dialog sections use *General*, not *File*.
- [ ] Keyboard-only, high contrast, large text, screen reader, and on-screen
      keyboard tests pass.
- [ ] Pointer actions have keyboard equivalents; no hover-only actions; `Esc`
      cancels drags/draws; no reserved 3/4-finger gestures or top/bottom edge
      drags.

## Common Pitfalls

1. **Label-only buttons in a header bar.** They keep a visible border and look
   inconsistent. Add an icon (`AdwButtonContent`) or use a split button.
2. **Linked buttons in a header bar.** Linked style keeps the background; group
   with a `spacer` separator or a split button instead.
3. **Too many view-switcher views.** More than about five views belongs in a
   sidebar.
4. **Stacking dialogs or popping one up on startup.** Prefer in-window UI; show
   dialogs only after a deliberate action.
5. **Confirmation dialogs for undoable actions.** Offer an undo toast first.
6. **`OK` / `Done` buttons.** Use a specific imperative verb such as *Save* or
   *Delete*.
7. **Overusing `destructive-action`.** One suggested or destructive button per
   view.
8. **Spinners for everything.** No spinner under 3 seconds; no indeterminate
   spinner for long tasks when a progress bar is possible.
9. **Hover-only controls or pointer-only actions.** Provide visible controls and
   keyboard paths.
10. **Hard-coded colors, fonts, or sizes.** They break dark and high-contrast
    mode; use Libadwaita style classes and CSS variables.
11. **Nested submenus and oversized menus.** Keep menus to 3–12 items, submenus
    to 3–6, and never nest them.
12. **Deprecated widgets from older HIG links.** Use current Libadwaita classes:
    `AdwAlertDialog`, `AdwPreferencesDialog`, `AdwAboutDialog`,
    `AdwOverlaySplitView`, `AdwBreakpoint` (see
    `references/gtk4-libadwaita.md`).
13. **Custom widgets without accessible names.** Test with a screen reader and
    keyboard only.
14. **Unclamped content on wide windows.** Long lines and distant controls are
    as broken as cramped narrow layouts; use `AdwClamp` and breakpoints.

## HIG Currency

The references are written against the GNOME HIG as of source commit `97028ea`
(2026-06-20). If the HIG and current Libadwaita documentation disagree on a
widget name, follow current Libadwaita and keep the HIG behavior. The complete
page-to-file map is in `references/source-map.md`.
