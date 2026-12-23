# Design Principles

Sources:
- https://developer.gnome.org/hig/principles.html
- https://developer.gnome.org/hig/resources.html
- https://developer.gnome.org/hig/index.html

The HIG is the primary design documentation for the GNOME platform. It targets
GTK 4 and Libadwaita. Treat these four principles as tie-breakers whenever a
specific pattern does not answer a design question.

## 1. Design for People

- Design for people first. Seek to be as inclusive as possible: different
  physical abilities, cultures, and device form factors all matter.
- Software should require little specialist knowledge or technical ability.
- Do not assume a mouse, a large screen, or precise pointer control.

## 2. Simplicity

- The best apps do one thing and do it well. Apply this to each view and each
  element, as well as to the app as a whole.
- Resist the pull to build one app for all people in all situations. Focus on
  one situation and one type of experience.
- Do not overwhelm people with too many elements at once. Use progressive
  disclosure and navigation structures to provide a guided experience.
- Keep frequently used actions close at hand and less important actions further
  away.

## 3. Reduce User Effort

- If something can be done automatically, do it automatically.
- Minimize the number of steps required to perform a task.
- Reduce the amount of information people must remember. Tabs, recently used
  lists, and automatic suggestions are effective tools for this.
- Keep text short and to the point.

## 4. Be Considerate

- Try to anticipate and prevent mistakes.
- Allow destructive actions to be undone instead of asking for confirmation.
- Respect people's time and attention. Do not interrupt or distract them
  unnecessarily.

## Design Review Questions

Use these when a pattern gives no clear answer:

1. Does this work with keyboard only, touch only, and low pointer precision?
2. Does this view have one clear focus, or are two tasks competing?
3. Can the user undo a mistake instead of being interrupted by a dialog?
4. Is a frequent action buried behind a less frequent one?
5. Does the layout still work at 1024×600 and, for phone form factors,
   360×294?

## Tools and Resources

| Resource | Use it for | Link |
| --- | --- | --- |
| GNOME color palette | Colors for app icons and illustrations | https://developer.gnome.org/hig/reference/palette.html |
| GNOME HIG palette (GPL/GIMP) | Import into Inkscape or GIMP | https://gitlab.gnome.org/Teams/Design/HIG-app-icons/raw/master/GNOME%20HIG.gpl?inline=false |
| Icon Library | Browse and search icon sets | https://flathub.org/apps/details/org.gnome.design.IconLibrary |
| Typography | Standard font styles and CSS classes | https://flathub.org/apps/details/org.gnome.design.Typography |
| App Icon Preview | Create and preview app icons | https://flathub.org/apps/details/org.gnome.design.AppIconPreview |
| Symbolic Preview | Create symbolic UI icons | https://flathub.org/apps/details/org.gnome.design.SymbolicPreview |
| Color Palette | Read and copy palette colors | https://flathub.org/apps/details/org.gnome.design.Palette |
| Adwaita Demo | See widgets and patterns live | https://nightly.gnome.org/repo/appstream/org.gnome.Adwaita1.Demo.flatpakref |
| GTK Inspector | Debug widgets, CSS, high contrast | https://docs.gtk.org/gtk4/running.html#interactive-debugging |
| App icon template | Follow GNOME icon geometry | https://gitlab.gnome.org/Teams/Design/HIG-app-icons/-/blob/master/template.svg |
| App mockup template | Mock up GNOME apps | https://gitlab.gnome.org/Teams/Design/mockup-resources |
| GNOME Design team | Public design work | https://gitlab.gnome.org/Teams/Design |

Reused GNOME design work can be out of date or not follow the latest
recommendations. Verify against the current HIG before copying it.

## Implementation Rule

The HIG defines intent and behavior. When HIG names a widget that Libadwaita has
since replaced, follow the current Libadwaita API and keep the HIG behavior. See
`references/gtk4-libadwaita.md`.
