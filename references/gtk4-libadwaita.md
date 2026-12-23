# GTK 4 and Libadwaita Implementation

Sources:
- https://developer.gnome.org/hig/index.html
- https://gnome.pages.gitlab.gnome.org/libadwaita/doc/1-latest/
- https://docs.gtk.org/gtk4/

This file translates HIG patterns into current GTK 4 and Libadwaita APIs. The
HIG defines behavior; this file chooses the modern widget. Checked against
Libadwaita 1.10 and GTK 4.25 documentation. Code uses Python (PyGObject); widget,
property, and method names map directly to C, GJS, Vala, and Rust bindings.

## Contents

- [Version and Deprecation Map](#version-and-deprecation-map)
- [Application Skeleton](#application-skeleton)
- [Windows and Header Bars](#windows-and-header-bars)
- [Navigation and Adaptive Layouts](#navigation-and-adaptive-layouts)
- [Lists and Collections](#lists-and-collections)
- [Controls](#controls)
- [Feedback](#feedback)
- [Styling and Theming](#styling-and-theming)
- [Keyboard Shortcuts and Accessibility](#keyboard-shortcuts-and-accessibility)
- [Cross-Platform Notes](#cross-platform-notes)

## Version and Deprecation Map

The HIG links some widgets that Libadwaita has since deprecated. Keep the HIG
behavior, use the current widget.

| HIG page names | Status | Use instead |
| --- | --- | --- |
| `AdwAboutWindow` | Deprecated 1.6 | `AdwAboutDialog` (1.5+) |
| `AdwPreferencesWindow` | Deprecated 1.6 | `AdwPreferencesDialog` (1.5+) |
| `AdwMessageDialog` | Deprecated 1.6 | `AdwAlertDialog` (1.5+) |
| `AdwViewSwitcherTitle` | Deprecated 1.4 | `AdwViewSwitcher` (policy `wide`) in `AdwHeaderBar` + `AdwViewSwitcherBar` with `AdwBreakpoint` |
| `AdwFlap` | Deprecated 1.4 | `AdwOverlaySplitView` (utility pane) or `AdwNavigationSplitView` (sidebar) |
| `AdwLeaflet` | Deprecated 1.4 | `AdwNavigationSplitView` / `AdwNavigationView` |
| `AdwSqueezer` | Deprecated 1.4 | `AdwBreakpoint` / `AdwMultiLayoutView` |
| `GtkMessageDialog`, `GtkDialog` | Deprecated 4.10 | `AdwAlertDialog`, `AdwDialog` |
| `GtkComboBox`, `GtkComboBoxText` | Deprecated 4.10 | `GtkDropDown`, `AdwComboRow` |
| `GtkFileChooserDialog`, `GtkFileChooserNative` | Deprecated 4.10 | `GtkFileDialog` |
| `GtkColorChooserDialog`, `GtkFontChooserDialog` | Deprecated 4.10 | `GtkColorDialog`, `GtkFontDialog` |

Useful newer widgets: `AdwToolbarView` (1.4), `AdwBreakpoint` (1.4), `AdwDialog`
(1.5), `AdwSpinner` (1.6), `AdwButtonRow` (1.6), `AdwToggleGroup` (1.7),
`AdwShortcutsDialog` (1.8), `AdwSidebar` (1.9).

## Application Skeleton

```python
import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Adw, Gio, Gtk


class Window(Adw.ApplicationWindow):
    def __init__(self, app):
        super().__init__(
            application=app,
            title="Example",
            default_width=900,
            default_height=600,
        )
        header = Adw.HeaderBar()

        menu = Gio.Menu()
        menu.append("Keyboard Shortcuts", "win.shortcuts")
        menu.append("About Example", "app.about")
        menu_button = Gtk.MenuButton(
            icon_name="open-menu-symbolic",
            menu_model=menu,
            primary=True,
            tooltip_text="Main Menu",
        )
        menu_button.update_property(
            [Gtk.AccessibleProperty.LABEL], ["Main Menu"]
        )
        header.pack_end(menu_button)

        clamps = Adw.Clamp(maximum_size=600, child=Gtk.Label(label="Content"))
        self.toast_overlay = Adw.ToastOverlay(child=clamps)

        toolbar = Adw.ToolbarView()
        toolbar.add_top_bar(header)
        toolbar.set_content(self.toast_overlay)
        self.set_content(toolbar)


class App(Adw.Application):
    def __init__(self):
        super().__init__(application_id="org.example.Example")
        self.connect("activate", self.on_activate)

    def on_activate(self, app):
        self.set_accels_for_action("app.quit", ["<Primary>q"])
        self.set_accels_for_action("win.close", ["<Primary>w"])
        Window(app).present()


app = App()
app.run(None)
```

Rules that the skeleton encodes:

- `AdwApplicationWindow` content is an `AdwToolbarView` with an `AdwHeaderBar`
  as a top bar. Do not use `GtkWindow:titlebar` with `AdwWindow` /
  `AdwApplicationWindow`.
- The primary window is resizable and opens at a size suited to its content.
- Every header bar control has a tooltip and an accessible name.
- Use `<Primary>` for shortcuts; GTK maps it to Ctrl on GNOME/Linux/Windows and
  Cmd on macOS.

## Windows and Header Bars

| Need | API |
| --- | --- |
| Primary window | `AdwApplicationWindow` |
| Content with top/bottom bars | `AdwToolbarView` (`add_top_bar`, `add_bottom_bar`, `set_content`) |
| Header bar | `AdwHeaderBar` (`pack_start`, `pack_end`, `set_title_widget`) |
| Leading icon+label button in header | `AdwButtonContent(icon_name=..., label=...)` |
| Split action + dropdown | `AdwSplitButton` |
| Invisible spacing between button groups | `Gtk.Separator` with style class `spacer` |
| Toolbar-styled box | style class `toolbar` |
| Dialog | `AdwDialog` / `AdwAlertDialog` (1.5+) |

- Header bar buttons are automatically flat for icon-only, icon+label, and
  split buttons. Avoid label-only buttons, `suggested-action`,
  `destructive-action`, and linked groups in primary header bars.
- Leave blank space in the header bar for dragging.
- Close a window with `Ctrl+W`, a modal with `Esc`.

## Navigation and Adaptive Layouts

| Pattern | API |
| --- | --- |
| View switcher (3–5 views) | `AdwViewSwitcher` + `AdwViewStack`; `AdwViewSwitcherBar` at bottom when narrow |
| View switcher page | `AdwViewStack.add_titled(child, name, title)` or `add_titled_with_icon(child, name, title, icon_name)` |
| Breakpoint | `AdwBreakpoint` (condition such as `max-width: 550sp`) in an `AdwWindow` / `AdwBreakpointBin` |
| Browsing (parent → detail, back) | `AdwNavigationView` with `AdwNavigationPage` (`push`, `pop`) |
| Sidebar + content | `AdwNavigationSplitView` with two `AdwNavigationPage` children (`sidebar`, `content`) |
| Utility pane (overlaps content when narrow) | `AdwOverlaySplitView` inside `AdwToolbarView`; bind `show-sidebar`; toggle with `F9` |
| Tabs | `AdwTabView` + `AdwTabBar` + `AdwTabOverview` |
| Search | `GtkSearchBar` + `GtkSearchEntry`; toggle with `Ctrl+F` and type-to-search |
| Max content width | `AdwClamp` / `AdwClampScrollable` |
| Sidebar list (newer) | `AdwSidebar` (1.9+) |
| Multiple layouts | `AdwMultiLayoutView` / `AdwBreakpoint` |

Adaptive view switcher in a GtkBuilder `.ui` file (Libadwaita docs pattern):

```xml
<object class="AdwWindow">
  <child>
    <object class="AdwBreakpoint">
      <condition>max-width: 550sp</condition>
      <setter object="switcher_bar" property="reveal">True</setter>
      <setter object="header_bar" property="title-widget"/>
    </object>
  </child>
  <property name="content">
    <object class="AdwToolbarView">
      <child type="top">
        <object class="AdwHeaderBar" id="header_bar">
          <property name="title-widget">
            <object class="AdwViewSwitcher">
              <property name="stack">stack</property>
              <property name="policy">wide</property>
            </object>
          </property>
        </object>
      </child>
      <property name="content">
        <object class="AdwViewStack" id="stack"/>
      </property>
      <child type="bottom">
        <object class="AdwViewSwitcherBar" id="switcher_bar">
          <property name="stack">stack</property>
        </object>
      </child>
    </object>
  </property>
</object>
```

Tune the breakpoint threshold to the number and length of view labels.

## Lists and Collections

### Boxed Lists and Preferences Rows

```python
group = Adw.PreferencesGroup(title="General")
group.add(
    Adw.SwitchRow(
        title="Notifications",
        subtitle="Show a notification when a task finishes",
    )
)
group.add(
    Adw.ComboRow(
        title="Theme",
        model=Gtk.StringList.new(["Follow System", "Light", "Dark"]),
    )
)
group.add(
    Adw.SpinRow(
        title="Autosave Interval",
        adjustment=Gtk.Adjustment(
            value=5, lower=1, upper=60, step_increment=1, page_increment=5
        ),
    )
)
```

- Put `AdwPreferencesGroup` objects inside an `AdwPreferencesPage`, or inside a
  `GtkListBox` with style class `boxed-list` and `selection-mode` set to `none`.
- For a single action row inside a list, `AdwActionRow` with `add_suffix(...)`
  and `add_prefix(...)`. Rows that open another view end with a
  `go-next-symbolic` image.
- Editable reorderable row: drag handle at the start; a menu button at the end
  with *Move Up*, *Move Down*, *Remove*.

### Large and Image Collections

- Use `GtkListView` for large or dynamic lists, `GtkColumnView` with
  `GtkColumnViewColumn` (sortable) for columns, and `GtkGridView` for image
  grids.
- Back them with a `Gio.ListModel` (for example `Gio.ListStore`) plus a
  `Gtk.SignalListItemFactory`; one model can feed list, column, and grid views.
- Keep row templates simple: one or two elements, symbolic icons, typography
  hierarchy via label style classes.
- Selection mode: `.selection-mode` on check buttons, header bar with cancel
  button and selected count, `GtkActionBar` at the bottom for bulk actions.

## Controls

| Control | API |
| --- | --- |
| Button | `GtkButton`; styles `suggested-action`, `destructive-action`, `pill`, `circular`, `flat` |
| Icon+label in header bar | `AdwButtonContent(icon_name=..., label=...)` |
| Toggle / linked toggles | `GtkToggleButton` + `GtkToggleGroup` (1.7+) or CSS class `linked` outside header bars |
| Menu button | `GtkMenuButton(icon_name="open-menu-symbolic", primary=True, menu_model=...)` with `Gio.Menu` |
| Menu item with checkbox/radio | `Gio.MenuItem` with icon/stateful action, or `GtkPopoverMenu` |
| Switch | `GtkSwitch` / `AdwSwitchRow` |
| Checkbox / radio | `GtkCheckButton` (group radio buttons with `set_group`) |
| Drop-down | `GtkDropDown` (1.0+) / `AdwComboRow`; at least 3 items |
| Text field | `GtkEntry` / `AdwEntryRow`; password `GtkPasswordEntry` / `AdwPasswordEntryRow` |
| Slider | `GtkScale` linked to `GtkSpinButton` or `GtkEntry` when exact values matter |
| Spin button | `GtkSpinButton` / `AdwSpinRow` |
| Overlaid controls | `GtkOverlay`; style class `.osd` (add `.toolbar` for floating toolbars) |

Check button groups: `GtkCheckButton` is used for both checkboxes and radio
buttons; assign `group` / `set_group` for exclusive options.

## Feedback

### Toast with Undo

```python
toast = Adw.Toast(title="‘Notes’ moved to Trash")
toast.set_button_label("Undo")
toast.set_action_name("win.undo-delete")
toast.set_priority(Adw.ToastPriority.HIGH)
self.toast_overlay.add_toast(toast)
```

Install the toast action on the window with `Gtk.Widget.install_action` or a
`Gio.SimpleAction`, and keep the item recoverable until the toast is dismissed.

### Alert Dialog

```python
dialog = Adw.AlertDialog(
    heading="Delete “Notes”?",
    body="This action cannot be undone.",
)
dialog.add_response("cancel", "Cancel")
dialog.add_response("delete", "Delete")
dialog.set_response_appearance(
    "delete", Adw.ResponseAppearance.DESTRUCTIVE
)
dialog.set_default_response("cancel")
dialog.set_close_response("cancel")
dialog.connect("response", self.on_delete_response)
dialog.present(self)
```

- Add responses in visual order with cancel first; in left-to-right locales it
  appears on the left.
- `set_default_response` only when the default action is safe. For destructive
  dialogs, make cancel the default, or leave the default unset.
- `set_close_response("cancel")` makes `Esc` and the close button cancel.
- Use an `AdwToast` with *Undo* instead when deletion can be undone.

### Banner

```python
banner = Adw.Banner(
    title="Working Offline",
    button_label="Retry",
    revealed=True,
)
banner.connect("button-clicked", self.on_retry_clicked)
```

Banners are hidden by default; set `revealed=True` while the persistent state
applies. Do not hide them on a timer.

### Status Page, Spinner, Progress Bar

```python
status = Adw.StatusPage(
    title="No Results",
    description="Try a different search",
    icon_name="system-search-symbolic",
)
status.set_child(Gtk.Button(label="Clear Search", halign=Gtk.Align.CENTER))

spinner = Gtk.Spinner(spinning=True)

progress = Gtk.ProgressBar(show_text=True, fraction=0.4, text="About 3 minutes left")
```

- Show a spinner only after about 3 seconds; prefer a progress bar for tasks
  over 30 seconds.
- Use only one spinner at a time, near the content it describes.
- Style progress as a thin bar with `.osd` when used for background work.

## Styling and Theming

```python
style_manager = Adw.StyleManager.get_default()
# Default: light, honoring the system's dark preference.
style_manager.set_color_scheme(Adw.ColorScheme.PREFER_LIGHT)
```

- `Adw.ColorScheme` values: `DEFAULT` / `PREFER_LIGHT` (default, respects the
  system dark preference), `PREFER_DARK`, `FORCE_LIGHT`, `FORCE_DARK`.
- For a three-option preference (light / dark / follow system), update
  `color_scheme` from the stored choice.
- Standard typography classes: `title-1` … `title-4`, `large-title`, `heading`,
  `body`, `caption`, `caption-heading`.
- Use Libadwaita CSS variables and style classes instead of hard-coded colors,
  font families, or absolute font sizes. Test light, dark, and high contrast.

## Keyboard Shortcuts and Accessibility

```python
app.set_accels_for_action("win.save", ["<Primary>s"])
app.set_accels_for_action("win.close", ["<Primary>w"])
```

- Give every labelled control an access key: in Python, an underscore in a
  label (`_Save`, `_Cancel`) creates the mnemonic; test for duplicate access
  keys in each window and dialog.
- For custom widgets or icon-only buttons, set an accessible label:

```python
button.update_property(
    [Gtk.AccessibleProperty.LABEL], ["Open Main Menu"]
)
```

- Label regular controls with `label`, `tooltip_text`, and, when there is no
  visible label, an accessible name. Give text entries a placeholder or label.
- Standard shortcuts to wire when the feature exists: `Ctrl+W`, `Ctrl+Q`,
  `F1`, `F9`, `F10`, `Ctrl+?`, `Ctrl+,`, `Ctrl+N/O/S/P`, `Ctrl+Z`,
  `Shift+Ctrl+Z`, `Ctrl+F`, `Ctrl++/-/0`, `Alt+←/→/↑`, `Ctrl+L`.
- Show shortcuts with `AdwShortcutsDialog` + `AdwShortcutsSection` +
  `AdwShortcutsItem` (1.8+), or `GtkShortcutsWindow` on older Libadwaita. Use
  section titles such as "General", never "File" for general shortcuts.
- Let `Esc` cancel drags/draws and close popovers and dialogs: in GTK, `Esc`
  cancels most in-progress gestures through `Gtk.Gesture`'s cancel behavior and
  closes transient widgets; verify custom operations handle it.

## Cross-Platform Notes

GTK 4 and Libadwaita run on Linux, macOS, and Windows. Keep the distinct GNOME
design while avoiding Linux-only assumptions:

- Use `<Primary>` accelerators (maps to Cmd on macOS), GLib/GIO APIs, and
  `AdwApplicationWindow` rather than GNOME-shell or dconf-specific code.
- Keep Flatpak, portals, and other Linux desktop integrations optional; the app
  must still start and work when they are unavailable.
- Ship or depend on the Adwaita icon theme and fonts, and test that symbolic
  icons resolve on non-GNOME systems.
- Do not hard-code `~/.config` paths, `/proc`, or D-Bus session services in
  core features.
- The HIG's keyboard conventions are GNOME desktop conventions. Where the host
  platform offers standard shortcuts (for example Cmd on macOS), follow the
  toolkit mapping and keep GNOME shortcuts for GNOME.
