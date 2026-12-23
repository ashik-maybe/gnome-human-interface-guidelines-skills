# Reference Tables

Sources:
- https://developer.gnome.org/hig/reference/keyboard.html
- https://developer.gnome.org/hig/reference/palette.html
- https://developer.gnome.org/hig/reference/backgrounds.html

## Contents

- [Standard Keyboard Shortcuts](#standard-keyboard-shortcuts)
- [Legacy System Reserved Shortcuts](#legacy-system-reserved-shortcuts)
- [Shortcuts Dialog Sections](#shortcuts-dialog-sections)
- [Color Palette](#color-palette)
- [Backgrounds](#backgrounds)

## Standard Keyboard Shortcuts

Use these shortcuts whenever the app supports the corresponding function.

### Basic

| Action | Shortcut | Description |
| --- | --- | --- |
| Close | `Ctrl+W` | Closes the current tab or window |
| Quit | `Ctrl+Q` | Closes the app, including all its windows |
| Help | `F1` | Opens the help app on the page for the app |
| Side Pane | `F9` | Toggles utility pane visibility |
| Menu | `F10` | Opens the primary or secondary menu |
| Keyboard Shortcuts | `Ctrl+?` | Opens the keyboard shortcuts dialog |
| Preferences | `Ctrl+,` | Opens the preferences window |

### Content and Files

| Action | Shortcut | Description |
| --- | --- | --- |
| New | `Ctrl+N` | Creates a new content item, sometimes in a new window or tab |
| Open | `Ctrl+O` | Opens an existing content item, often with the open file dialog |
| Save | `Ctrl+S` | Saves the current content item; may show the save as dialog |
| Save As | `Shift+Ctrl+S` | Saves with a new filename; raises the save as dialog |
| Print | `Ctrl+P` | Prints the current content item and opens the print dialog |
| Print Preview | `Shift+Ctrl+P` | Shows a print preview |
| Send | `Ctrl+M` | Sends or shares the current content item |
| Properties | `Alt+Return` | Shows properties for the current content item |

### Editing

| Action | Shortcut | Description |
| --- | --- | --- |
| Undo | `Ctrl+Z` | Reverts the last action |
| Redo | `Shift+Ctrl+Z` | Repeats a reverted action |
| Cut | `Ctrl+X` | Moves the selection to the clipboard |
| Copy | `Ctrl+C` | Copies the selection to the clipboard |
| Paste | `Ctrl+V` | Inserts clipboard contents |
| Paste Special | `Shift+Ctrl+V` | Inserts a non-default version of the clipboard content |
| Duplicate | `Ctrl+U` | Creates a duplicate of the selected object |
| Select All | `Ctrl+A` | Selects all content in the focused control or view |
| Deselect All | `Shift+Ctrl+A` | Deselects all content in the focused control or view |
| Find | `Ctrl+F` | Shows and focuses a find/search UI |
| Find Next | `Ctrl+G` | Selects the next find/search result |
| Find Previous | `Shift+Ctrl+G` | Selects the previous find/search result |
| Replace | `Ctrl+H` | Shows and focuses a find and replace UI |

**Source conflict:** the HIG also lists `Ctrl+U` for *Underline* under
Formatting. Do not bind both *Duplicate* and *Underline* to `Ctrl+U` in the
same app; scope them to their contexts (for example, *Underline* only in rich
text editing).

### View Options

| Action | Shortcut | Description |
| --- | --- | --- |
| Zoom In | `Ctrl++` | Enlarges content in the view |
| Zoom Out | `Ctrl+-` | Reduces content in the view |
| Normal Size | `Ctrl+0` | Resets zoom to default |
| Reload | `Ctrl+R` | Reloads the current view or content item |

### Formatting

| Action | Shortcut | Description |
| --- | --- | --- |
| Bold | `Ctrl+B` | Toggles bold for the current text selection |
| Italic | `Ctrl+I` | Toggles italic for the current text selection |
| Underline | `Ctrl+U` | Toggles underline for the current text selection |

### Bookmarking

| Action | Shortcut | Description |
| --- | --- | --- |
| Add Bookmark | `Ctrl+D` | Adds a bookmark for the current location |
| Edit Bookmarks | `Ctrl+Alt+D` | Opens the bookmark list |

### Navigation

| Action | Shortcut | Description |
| --- | --- | --- |
| Back | `Alt+←` | Navigates to the previous location |
| Forward | `Alt+→` | Navigates to the next location in history |
| Up | `Alt+↑` | Navigates to the parent location |
| Home | `Alt+Home` | Navigates to the starting location |
| Enter Location | `Ctrl+L` | Lets the user specify an address or URI |
| Previous Page | `PageUp` | Navigates to the previous page |
| Next Page | `PageDown` | Navigates to the next page |
| First Page | `Ctrl+Home` | Navigates to the first page |
| Last Page | `Ctrl+End` | Navigates to the last page |

### Tab Shortcuts

| Action | Shortcut |
| --- | --- |
| New tab | `Ctrl+T` |
| Close tab | `Ctrl+W` |
| Next tab | `Ctrl+Page Up` |
| Previous tab | `Ctrl+PageDown` |
| First / last tab | `Ctrl+Home` / `Ctrl+End` |
| Switch tabs | `Ctrl+Tab` |
| Switch to tab 1–9 | `Alt+1`–`Alt+9` |

### General Rules

- Use `Ctrl` plus a letter for non-standard shortcuts.
- Use `Shift+Ctrl` plus a letter to reverse or extend a shortcut.
- Never use `Alt` (conflicts with access keys) or `Super` (reserved by GNOME).
- Avoid awkward reaches.
- Do not assign shortcuts to every action; cover common actions only.

## Legacy System Reserved Shortcuts

Avoid these; GNOME uses them for system functions.

| Keys | Function |
| --- | --- |
| `Alt+Tab`, `Shift+Alt+Tab` | Switch to the next/previous window |
| `Alt+Tab+\``, `Shift+Alt+Tab+\`` | Switch to the next/previous window of the focused app |
| `Alt+F4` | Close the focused window |
| `Alt+F6`, `Shift+Alt+F6` | Switch to the next/previous window of the focused app |
| `Alt+F7` | Move the focused window |
| `Alt+F8` | Resize the focused window |
| `Alt+F5` | Unmaximize the focused window |
| `Ctrl+Alt+Tab`, `Shift+Ctrl+Alt+Tab` | Switch between system areas |
| `Alt+Space` | Open the window menu |
| `Ctrl+Alt+Delete` | System power off |

## Shortcuts Dialog Sections

- Categorize shortcuts into sections.
- Follow menu-bar conventions for section titles, except that general shortcuts
  go in *General* instead of *File*.
- If a section gets too long, subdivide it with unnamed sections.

## Color Palette

The GNOME color palette is intended for app icons and illustrations. It is not
a semantic UI color system; use Libadwaita style classes and CSS variables for
interface colors.

| Name | Hex | RGB |
| --- | --- | --- |
| Blue 1 | `#99c1f1` | 153, 193, 241 |
| Blue 2 | `#62a0ea` | 98, 160, 234 |
| Blue 3 | `#3584e4` | 53, 132, 228 |
| Blue 4 | `#1c71d8` | 28, 113, 216 |
| Blue 5 | `#1a5fb4` | 26, 95, 180 |
| Green 1 | `#8ff0a4` | 143, 240, 164 |
| Green 2 | `#57e389` | 87, 227, 137 |
| Green 3 | `#33d17a` | 51, 209, 122 |
| Green 4 | `#2ec27e` | 46, 194, 126 |
| Green 5 | `#26a269` | 38, 162, 105 |
| Yellow 1 | `#f9f06b` | 249, 240, 107 |
| Yellow 2 | `#f8e45c` | 248, 228, 92 |
| Yellow 3 | `#f6d32d` | 246, 211, 45 |
| Yellow 4 | `#f5c211` | 245, 194, 17 |
| Yellow 5 | `#e5a50a` | 229, 165, 10 |
| Orange 1 | `#ffbe6f` | 255, 190, 111 |
| Orange 2 | `#ffa348` | 255, 163, 72 |
| Orange 3 | `#ff7800` | 255, 120, 0 |
| Orange 4 | `#e66100` | 230, 97, 0 |
| Orange 5 | `#c64600` | 198, 70, 0 |
| Red 1 | `#f66151` | 246, 97, 81 |
| Red 2 | `#ed333b` | 237, 51, 59 |
| Red 3 | `#e01b24` | 224, 27, 36 |
| Red 4 | `#c01c28` | 192, 28, 40 |
| Red 5 | `#a51d2d` | 165, 29, 45 |
| Purple 1 | `#dc8add` | 220, 138, 221 |
| Purple 2 | `#c061cb` | 192, 97, 203 |
| Purple 3 | `#9141ac` | 145, 65, 172 |
| Purple 4 | `#813d9c` | 129, 61, 156 |
| Purple 5 | `#613583` | 97, 53, 131 |
| Brown 1 | `#cdab8f` | 205, 171, 143 |
| Brown 2 | `#b5835a` | 181, 131, 90 |
| Brown 3 | `#986a44` | 152, 106, 68 |
| Brown 4 | `#865e3c` | 134, 94, 60 |
| Brown 5 | `#63452c` | 99, 69, 44 |
| Light 1 | `#ffffff` | 255, 255, 255 |
| Light 2 | `#f6f5f4` | 246, 245, 244 |
| Light 3 | `#deddda` | 222, 221, 218 |
| Light 4 | `#c0bfbc` | 192, 191, 188 |
| Light 5 | `#9a9996` | 154, 153, 150 |
| Dark 1 | `#77767b` | 119, 118, 123 |
| Dark 2 | `#5e5c64` | 94, 92, 100 |
| Dark 3 | `#3d3846` | 61, 56, 70 |
| Dark 4 | `#241f31` | 36, 31, 49 |
| Dark 5 | `#000000` | 0, 0, 0 |

The palette is also available in GIMP/Inkscape format:
https://gitlab.gnome.org/Teams/Design/HIG-app-icons/raw/master/GNOME%20HIG.gpl?inline=false

## Backgrounds

These rules apply to GNOME desktop backgrounds (wallpapers), not app UI.

- Recommended source image size: 4096×4096 px, to cover high-resolution,
  ultrawide, and portrait displays.
- GNOME scales and crops with the "zoom" method: aspect ratio is preserved, as
  much of the image as possible is shown, and edges that do not fit are cut
  off. Only the center is guaranteed to be visible on every display.
- System UI such as the top bar is overlaid on the background.
- Designs should avoid awkward crops; test at landscape and portrait aspect
  ratios (for example 32:9, 16:9, 4:3) and at a range of resolutions.
- The lock screen shows a blurred version of the background with time, date,
  and login UI overlaid. Designs should look good blurred, without appearing
  muddy, overly diffuse, or unbalanced, and should not clash with lock screen
  elements.
- Since GNOME 42, backgrounds can ship light and dark variants. Provide both
  where possible, treat them as a matched pair, and avoid artificial-looking
  photo processing.
- Backgrounds that support dark mode link both light and dark files in their
  XML definitions (see `adwaita.xml.in` in GNOME upstream as an example).
