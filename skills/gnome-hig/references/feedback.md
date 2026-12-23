# Feedback

Sources:
- https://developer.gnome.org/hig/patterns/feedback/notifications.html
- https://developer.gnome.org/hig/patterns/feedback/toasts.html
- https://developer.gnome.org/hig/patterns/feedback/banners.html
- https://developer.gnome.org/hig/patterns/feedback/progress-bars.html
- https://developer.gnome.org/hig/patterns/feedback/spinners.html
- https://developer.gnome.org/hig/patterns/feedback/dialogs.html
- https://developer.gnome.org/hig/patterns/feedback/placeholders.html
- https://developer.gnome.org/hig/patterns/feedback/tooltips.html

## Contents

- [Choosing Feedback](#choosing-feedback)
- [Notifications](#notifications)
- [Toasts](#toasts)
- [Banners](#banners)
- [Progress Bars](#progress-bars)
- [Spinners](#spinners)
- [Dialogs](#dialogs)
- [Placeholder Pages](#placeholder-pages)
- [Tooltips](#tooltips)

## Choosing Feedback

| Situation | Pattern |
| --- | --- |
| Transient result of an action inside the app; undo after a destructive action | Toast |
| Ongoing state of the current view (offline, read-only, metered network) | Banner |
| Event relevant while the user is in another app | System notification |
| Operation takes more than about 3 seconds and progress cannot be measured | Spinner |
| Operation takes more than about 30 seconds, or progress can be measured | Progress bar |
| Must block the user and demand a response, only after a deliberate action | Dialog |
| View that is empty but normally has content | Placeholder page |
| An icon button needs a name; supplementary info about content | Tooltip |

## Notifications

System notifications inform people about events, including while they use other
apps (download finished, new content, new message).

- Do not distract needlessly. Question whether people really need this
  notification.
- For apps with many events, limit frequency and summarize (for example, a
  periodic summary instead of one notification per message).
- Provide an option to disable or reduce notifications.
- Remove notifications that are no longer valid (a weather warning cancelled, an
  email already read).
- Never rely on notifications alone: the app window must independently show all
  the same information.
- If the information only matters while the app is in use, use a toast instead.

Anatomy and behavior:

| Part | Rule |
| --- | --- |
| App icon | Identifies the sending app |
| Title | Short, concise, header capitalization; understandable from the title alone |
| Body | Optional one-sentence detail, sentence capitalization |
| Default action | Triggered by clicking the notification body; dismisses the notification and shows the relevant part of the app window |
| Actions | Up to three buttons |

- Use action buttons only for functionality that is often required and related
  to the notification content.
- Actions must not replace app controls; the same action must be available in
  the app's windows.
- Do not duplicate the default action (for example, an *Open* button on a new
  email notification).
- GIO: `GNotification`.

## Toasts

A toast is a transient, user-dismissible popup with a label and sometimes a
button, shown inside the app in response to a user action. A common use is an
*Undo* button after a destructive action.

- Use for individual transient events while using the app.
- Do not use for ongoing states (use a banner) or for information that matters
  while the app is not in use (use a notification).
- Keep the title short and simple, in the informal heading style (sentence
  capitalization, as a complete sentence): *File has changed on disk*.
- Include a button only when it is directly relevant and generally useful; most
  often this is *Undo*.
- Position the toast toward the bottom of the parent window, horizontally
  centered. Do not place it over a particular area of the UI.
- Libadwaita: `AdwToast` inside `AdwToastOverlay`.

## Banners

A banner is a strip along the top of a view with a title and an optional button.
It communicates persistent states (app offline, document read-only) or
information about special locations or content items.

- Banners persist: do not hide them automatically.
- Do not use a banner for events, one-time messages, or short-lived states; use
  a notification or toast.
- Banners are deliberately attention-grabbing. Use them only for important
  information.
- Text: one short, factual title in the informal heading style; avoid lengthy
  explanations.
- Examples: *Metered network — automatic updates paused*, *Unlock to change
  settings*, *Working offline*.
- Libadwaita: `AdwBanner`.

## Progress Bars

- A progress bar communicates task progress and is most appropriate for tasks
  taking over 30 seconds (rule of thumb). Shorter tasks usually use a spinner.
- The bar should indicate how much remains. Calculate time remaining accurately
  when possible; otherwise estimate.
- If the estimate overruns, pause at 100% and show text such as *Almost done*.
  If it underestimates, skip ahead as needed.
- If no estimate is possible, use activity mode (indeterminate animation). Avoid
  activity mode wherever possible, especially for long periods.
- Give the bar a text label describing what is complete or remaining:
  *13 of 19 images rotated*, *12.1 of 30 MB downloaded*, *About 3 minutes left*.
- For long tasks, showing the remaining time can be useful. When it is an
  estimate, say "about".
- Multi-stage tasks: prefer one composite calculation and one progress bar. Only
  show stages when they matter to users.
- If some stages can be estimated and others cannot, the bar may enter activity
  mode for a stage. Keep activity periods short and minimize mode changes.
- Multiple subtasks: generally one combined progress bar. Show per-subtask bars
  only when genuinely useful or when a subtask can be paused or stopped.
- For destructive or resource-intensive operations, consider pause and/or cancel
  buttons.
- Display progress inline, with a close visual relationship to the content and
  controls it describes. Progress windows are generally not recommended.
- Thin progress bars are for background tasks where status text matters less:
  smaller, no status text, attached to the bottom of the header bar (Libadwaita
  style class `.osd` / thin progress bar class; see style-class docs).
- GTK 4: `GtkProgressBar`.

## Spinners

- A spinner indicates an operation in progress without showing proportion or
  time remaining.
- Show progress whenever an operation takes more than around 3 seconds. Below
  3 seconds, do not indicate progress.
- If the task is likely to take more than 30 seconds, a progress bar may be
  better.
- Do not flash a spinner for very short periods. If duration varies, consider
  showing it only after a delay.
- Place the spinner close to or inside the UI element it relates to.
- Show only one spinner at a time; avoid many simultaneous spinners.
- Add a label next to the spinner when helpful. For long-running spinners, the
  label can show a percentage, time remaining, or sub-component progress.
- GTK 4: `GtkSpinner`; Libadwaita: `AdwSpinner`.

## Dialogs

Dialogs present options, choices, or information that must be answered to
continue. There are two kinds: alert dialogs and action dialogs.

### General Rules

- Never pop up a dialog unexpectedly. Show one only in immediate response to a
  deliberate user action.
- Always give a dialog a parent window and make it modal to that parent.
- On open, give initial keyboard focus to the control the user is expected to
  operate first.
- Order buttons with cancel first, then the affirmative action. In left-to-right
  locales cancel is on the left.
- `Esc` activates cancel (or closes the only button of a single-button alert).
  `Return` activates the affirmative button only when its action is safe. Never
  bind `Return` to an irreversible, destructive, or otherwise inconvenient
  action. Single-button alerts may bind both `Esc` and `Return` to the same
  button.
- Prefer inline controls or actions to an action dialog; dialogs obscure the
  parent and force a context switch.
- Avoid error dialogs where possible. For simple, non-critical errors, a toast
  is a good alternative.
- Libadwaita: `AdwAlertDialog` (1.5+); `AdwDialog` for custom action dialogs.
  `AdwMessageDialog` is deprecated in Libadwaita 1.6.

### Alert Dialogs

- Present a message or question; appropriate when it is essential that the user
  sees and responds. They are disruptive, so consider alternatives first.
- Between one and three buttons.
- Confirmation dialog: two buttons, one to confirm and one to cancel.
- Destructive actions must have either a confirmation dialog or an offer to
  undo (usually a toast). Undo is typically better: it avoids interruptive
  dialogs and habitual click-through. If undo is not possible, use a
  confirmation dialog.
- Error dialogs: rarely needed; often a single close button.

### Action Dialogs

Examples: Print, Save As.

- Anatomy: header bar, heading describing the action, and two primary buttons:
  one that performs the action and one that cancels.
- Label the affirmative button with a specific imperative verb (*Save*,
  *Print*), never a generic *OK* or *Done*.
- If options must be chosen before the action can run, keep the affirmative
  button insensitive until they are selected.

## Placeholder Pages

A placeholder fills a view that is empty but normally contains content. It has
an image or icon, a heading, and optional descriptive text.

- Two styles:
  - Illustration placeholder: colorful graphic. Primarily for the app's main
    view when the initial empty state is unavoidable. It can guide, set a
    positive tone, and establish a relationship.
  - Symbolic placeholder: simple monochrome icon. For other spaces that are
    empty: folders, albums, search results.
- Use an illustration placeholder only for the initial view of an app, when the
  initial empty state cannot be avoided.
- Every placeholder must include a heading that states the empty state and gives
  guidance: *Empty Folder*.
- Add a description with next-step guidance when helpful: *Use the + button to
  add items*.
- Include controls for relevant actions (add content, start setup). A suggested
  button style is appropriate.
- Illustration onboarding: rich, colorful image; positive, upbeat text; may
  address the user directly.
- Symbolic placeholders stay subtle: default symbolic icon color, neutral text.
- Libadwaita: `AdwStatusPage`.

## Tooltips

- Every control in a primary window header bar must have a tooltip.
- Elsewhere, use tooltips only when genuinely useful: additional info about a
  control (often icon buttons) or about content (full URL, syntax error info).
- Keep tooltip use to a minimum. Do not rely on tooltips for essential
  information; they can appear accidentally and are unavailable on touch.
- Consistency: if one control in a container has a tooltip, all other controls
  in that container should have one too.
- Labels are short and use header capitalization.
- For controls that already have labels, do not repeat the label; add useful
  extra information or rephrase.
- Standard labels:
  - Back icon: *Back*
  - Search icon: *Search*, or *Search Documents* when specific
  - Primary menu: *Main Menu*
  - Secondary menu: *Menu*, or item-specific such as *Document Menu*
  - New tab: *New Tab*
  - Bookmarks: *Bookmarks*
- GTK 4: `GtkTooltip` (usually set through `tooltip-text` / `tooltip-markup`).
