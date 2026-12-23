# Adaptive Layout and Navigation

Sources:
- https://developer.gnome.org/hig/guidelines/adaptive.html
- https://developer.gnome.org/hig/guidelines/navigation.html
- https://developer.gnome.org/hig/patterns/nav/browsing.html
- https://developer.gnome.org/hig/patterns/nav/view-switchers.html
- https://developer.gnome.org/hig/patterns/nav/tabs.html
- https://developer.gnome.org/hig/patterns/nav/sidebars.html
- https://developer.gnome.org/hig/patterns/nav/search.html

## Contents

- [Adaptive Design](#adaptive-design)
- [Choosing a Navigation Structure](#choosing-a-navigation-structure)
- [Browsing](#browsing)
- [View Switchers](#view-switchers)
- [Tabs](#tabs)
- [Sidebars](#sidebars)
- [Search](#search)

## Adaptive Design

An adaptive app adjusts to different window sizes, from phone or split-screen
width up to a large desktop, while keeping the same functionality.

- Follow GNOME app structure and progressive disclosure. Windows divided into
  many small panes are hard to make adaptive.
- Design from the most constrained size and input first, then work up.
- Prefer established patterns and widgets such as view switchers; they are
  already designed to adapt.
- Prefer list patterns for content; they scale well from very narrow to very
  wide.
- Every container must feel right at every window width without manual
  resizing. Sidebars must never become excessively wide or narrow.
- Use breakpoints to change layout when space changes (for example, a utility
  pane becomes a bottom panel, or controls move into a narrow-only toolbar).
- Resizing must be smooth and glitch-free. Widgets must not jump or disappear
  without animation.
- Hardware capabilities are dynamic: a large screen may have touch, and a small
  screen may have a physical keyboard.

### Size Targets

| Target | Requirement |
| --- | --- |
| Smallest desktop display | 1024×600 px; every app must support it |
| Phone form factor | Scale down to 360×294 px |

### Large Windows

Large windows make related controls distant, lines too long, and grids hard to
read. Constrain content with a maximum width: a visible container such as a
list, or an invisible restraining frame.

In Libadwaita, `AdwClamp` / `AdwClampScrollable` constrain content width, and
`AdwBreakpoint` / `AdwBreakpointBin` switch layouts at a width threshold.

## Choosing a Navigation Structure

- Showing multiple views inside the existing window is generally preferable to
  opening new windows, especially for content central to the app.
- Use secondary windows only when they fit the content and follow convention
  (preferences, about). Never stack secondary windows.
- Keep each view focused on one subject. Do not pack in too much.
- Avoid deeply nested hierarchies: generally only one level of depth.
- Do not invent non-standard combinations of navigation patterns.
- Support the standard navigation keyboard shortcuts (`Alt+←/→/↑`, `Alt+Home`,
  `Ctrl+L`, `PageUp`/`PageDown`, `Ctrl+Home`/`End`).

| Situation | Pattern |
| --- | --- |
| Small number of equivalent top-level views (rule of thumb: 3–5) | View switcher |
| Too many views for a view switcher, dynamic locations, frequent switching | Sidebar |
| Mutable set of documents, pages, or images in an editor or browser | Tabs |
| Parent list or grid leading to detail views | Browsing (hierarchical) |
| Large number of textual items to locate | Search (in addition to, never instead of, navigation) |
| Complex app | Flat top-level navigation plus hierarchical navigation below it |

## Browsing

Browsing changes what a view shows. Users open views by activating content items
or links and return with a back button.

- In left-to-right locales, place the back button at the top left. This position
  is important for recognition.
- Update the header bar for the current view: heading, controls, and whether a
  primary or secondary menu is shown.
- Support the standard navigation shortcuts.
- Libadwaita: `AdwNavigationView` and `AdwNavigationPage`.

## View Switchers

- Use for switching between a small number of predefined views.
- Rule of thumb: 3–5 views. With more views, use a sidebar.
- Label views with nouns, in header capitalization (*Albums*, *Updates*). Do
  not use verbs. Keep labels similar in length.
- In preferences, do not create views whose controls affect controls in another
  view; users will not discover the dependency.
- A view switcher button may indicate activity in its view (for example, new
  content).
- When the window is too narrow for the switcher in the header bar, the switcher
  moves to the bottom edge of the window.
- Libadwaita: `AdwViewSwitcher` in the header bar plus `AdwViewSwitcherBar` at
  the bottom, revealed by an `AdwBreakpoint` (see
  `references/gtk4-libadwaita.md`).

## Tabs

Tabs hold a mutable set of content items such as pages, documents, or images.
They are primarily for editors and browsers.

- A tab may have an icon and a label; use both only when necessary.
- Keep tab labels short, with the most useful part first, so the label stays
  useful when ellipsized.
- Show the tab bar always if tabs are integral to the app, or hide it until there
  is more than one tab.
- Give every tab a context menu. Include *Move to New Window* if supported, and
  make *Close* the last item. Optional items when relevant: *Duplicate*,
  *Pin*/*Unpin*, *Mute*, *Reload*.
- Do not use directional words such as "left" and "right" in tab context menus;
  they are wrong in right-to-left locales.
- Support the standard tab shortcuts where possible:

| Shortcut | Action |
| --- | --- |
| `Ctrl+T` | Create a new tab |
| `Ctrl+W` | Close the current tab |
| `Ctrl+Page Up` | Switch to the next tab |
| `Ctrl+PageDown` | Switch to the previous tab |
| `Ctrl+Home` / `Ctrl+End` | Switch to the first/last tab |
| `Ctrl+Tab` | Switch tabs |
| `Alt+1`–`Alt+9` | Switch to one of the first nine tabs |

- Features when appropriate: attention indicator, pin/unpin, clickable indicator
  icons such as audio output with mute.
- Libadwaita: `AdwTabView`, `AdwTabBar`, `AdwTabOverview`.

## Sidebars

A sidebar is a vertical panel listing locations. Clicking a location navigates
to it. It is similar to a utility pane but has a different role.

- Use when there are more views than a view switcher fits.
- Use for dynamic locations (for example, conversations) and for contexts where
  people switch back and forth frequently.
- Avoid for rich or immersive content; the sidebar distracts from the content.
- Order locations by usefulness. Large dynamic lists often put recently updated
  items first.
- Place header bar controls that affect the sidebar list above the list.
- Rows may have several lines of text and images, but keep the important
  information visible and the look clean.
- Libadwaita: `AdwNavigationSplitView` with `AdwNavigationPage` children.
  `AdwSidebar` is available in newer Libadwaita for sidebar content.

## Search

Search filters content to locate items. It is not find, which moves to and
highlights a match inside content.

- Provide search when there are more content items than can be shown easily and
  the items have a textual component.
- Never rely on search alone. Think about how people find items without it.
- Standard pattern: a search bar slides down from under the header bar. In
  primary windows it stays hidden until activated.
- Three ways to activate search:
  1. Typing, even when the search field is not focused ("type to search").
  2. `Ctrl+F`.
  3. A search button in the header bar that toggles the search bar.
- If search is especially important, the search entry may be permanently visible
  elsewhere.
- Results must update live as the query is typed, return quickly, and appear
  incrementally.
- If nothing matches, show feedback in the content view; a simple *No results*
  label is usually enough.
- Search must be global across all views, not just the current one.
- Be tolerant of mistakes: approximate or fuzzy matching, and suggestions for
  similar or related items.
- Accept a broad range of terms (for example, a city can match by country or
  region as well as name).
- Rank the most relevant results first.
- GTK 4: `GtkSearchBar` and `GtkSearchEntry`.
