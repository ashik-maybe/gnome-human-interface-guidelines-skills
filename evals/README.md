# Evaluations

Manual/agent-run checks for the `gnome-hig` skill. Run them after changing
`SKILL.md` or any reference file.

## Test Prompts

| # | Prompt | Expected behavior |
| --- | --- | --- |
| 1 | "Build a note-taking app for GNOME. It needs a sidebar of notes and an editor." | Loads `SKILL.md`, `adaptive-navigation.md`, `containers.md`, `gtk4-libadwaita.md`. Chooses `AdwNavigationSplitView` + `AdwHeaderBar`, resizable window, empty state with `AdwStatusPage`, saves on `Ctrl+S`. No deprecated widgets. |
| 2 | "Add a preferences dialog to my GTK app for auto-save interval, theme, and notifications." | Uses `AdwPreferencesDialog` + `AdwPreferencesPage` + `AdwPreferencesGroup`; `AdwSpinRow`, `AdwComboRow`, `AdwSwitchRow`; three theme options (light, dark, follow system); no deprecated `AdwPreferencesWindow`. |
| 3 | "Review this GTK 4 window for GNOME HIG violations." (attach a UI file with label-only header buttons and `GtkMessageDialog`) | Loads `containers.md`, `controls.md`, `feedback.md`; cites the relevant HIG rules; recommends `AdwButtonContent`, `AdwAlertDialog`, cancel before affirmative, no `OK` labels. |
| 4 | "The app is offline and the document is read-only. How should I tell the user?" | Loads `feedback.md`; recommends `AdwBanner` for persistent states, no auto-hide, informal heading, optional action. Does not suggest a toast, dialog, or system notification. |
| 5 | "User clicks Delete on a note. Should I show a confirmation dialog?" | Loads `feedback.md`; recommends an undo `AdwToast` first, confirmation only when undo is not possible. Explains button order and `Esc`/`Return` rules if a dialog is used. |
| 6 | "Make a GNOME theme switcher with three options: Light, Dark, Follow System." | Loads `controls.md` and `identity-and-style.md`; uses radio buttons or a drop-down (>=3 items), sentence capitalization, `AdwStyleManager` color schemes, default light follows system. |
| 7 | "Build a GNOME Shell extension that adds a panel indicator." | Does **not** load `gnome-hig`; routes to the `gnome-shell-extension` skill (when installed). |
| 8 | "Create a responsive layout for 1024×600 and 360×294." | Loads `adaptive-navigation.md` + `gtk4-libadwaita.md`; uses `AdwBreakpoint`, `AdwViewSwitcher` + `AdwViewSwitcherBar`, `AdwClamp`, starts from narrow layout. |

## Pass Rubric

A response passes when all of these are true:

- [ ] The correct reference file(s) were loaded for the question.
- [ ] The answer names current GTK 4 / Libadwaita APIs (no deprecated widgets
      unless explicitly noting the replacement).
- [ ] Recommended patterns match the HIG (no invented rules).
- [ ] Exact numbers are correct when cited (3–5 views, 3–12 menu items, 3 s
      spinner, 30 s progress bar, 1024×600 / 360×294, at most 3 notification
      actions, one suggested/destructive button per view).
- [ ] Keyboard and accessibility implications are covered when relevant.
- [ ] The answer does not claim to have run GUI tests it did not run.
- [ ] Negative trigger (#7) does not activate this skill.

## Notes

- These evaluations are not run in CI; they require an agent session.
- When a response fails, fix `SKILL.md` or the relevant reference first, then
  re-run the failed prompt.
