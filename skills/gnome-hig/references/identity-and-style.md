# Identity, Icons and Styling

Sources:
- https://developer.gnome.org/hig/guidelines/app-naming.html
- https://developer.gnome.org/hig/guidelines/app-icons.html
- https://developer.gnome.org/hig/guidelines/ui-icons.html
- https://developer.gnome.org/hig/guidelines/ui-styling.html

## Contents

- [App Naming](#app-naming)
- [App Icons](#app-icons)
- [UI Icons](#ui-icons)
- [UI Styling](#ui-styling)

## App Naming

A good app name:

- Consists of one or two simple nouns.
- Is related to the app's domain (for example, *Celluloid* for a video app).
- Is short: less than 15 characters.
- Is easy to pronounce.
- Pairs naturally with a good app icon, often a physical object.
- Uses header capitalization (for example, *Icon Preview*, not *Icon preview*).

Avoid:

- Trademarks or the names of other projects (for example, *GNOME Instant
  Video*).
- A "G" prefix (for example, *GMusic*).
- Overly complicated names or acronyms.
- Puns and inside jokes.
- Non-standard punctuation or whitespace (for example, *SuperWriter*).
- Made-up words or word combinations.

Process: brainstorm domain words with a thesaurus, shortlist from about 20 names
to about 5, check that the name is not already taken on app platforms or hosting
sites, then choose for uniqueness, sound, and fit with the app's character.

## App Icons

### Identity and Metaphor

- Every app icon should be unique. Reusing an existing icon for an app identity
  is strongly discouraged.
- Use a simple, recognizable metaphor with a clear relationship to the app name,
  function, or domain. Good sources: a physical object related to the app, an
  older analog version of the task, or a symbol from the domain.
- Avoid mascots or characters, and avoid logos that depend on a specific visual
  style.

### Geometry

- Draw within a 128×128 px area, but do not fill the whole area.
- Follow the app icon template for visual weight and baseline alignment; aim for
  similar visual weight to other app icons.
- Avoid extreme aspect ratios (very narrow or very wide).
- Align the bottom of the icon to the standard baseline in the template.
- App icons are viewed at 64×64 px and can be scaled down to 32×32 px. Avoid
  detail that disappears at small sizes.
- Follow the template's 2 px grid to avoid excess detail.

### Perspective, Material and Light

- The style is simple but not flat: combine a "top" and a "front" so the icon has
  a bottom profile. Shade the front profile darker than the top surface.
- In most cases the profile is subtle: not taller than 2 detail units (4 nominal
  pixels). Exceptions are possible.
- Use skeuomorphic materials (wood, metal, glass) only when the metaphor requires
  them; otherwise use simple colors and textures from the standard GNOME
  palette.
- Use flat colors on straight surfaces. Reserve gradients for curved surfaces.
- Avoid shadows when possible. If a shadow is needed for contrast between
  elements, light comes straight down from above. Never draw a shadow outside
  the main silhouette; the system generates those programmatically.

### Variants

- Provide a symbolic app icon: a monochrome version using the same metaphor,
  used at small sizes and in special contexts. It may live in the same SVG as
  the full icon; App Icon Preview exports both.
- If you ship a nightly or beta build, make a distinct variant of the app icon
  so it is recognizable. App Icon Preview can generate one automatically.

## UI Icons

### Symbolic Style

- GNOME UI icons use the symbolic style: simple, monochrome, designed for small
  sizes.
- Draw symbolics as 16×16 px SVGs. Use them at 32×32, 64×64, and 128×128 px
  only; avoid other sizes to prevent fuzzy rendering.
- Symbolics can be recolored programmatically. Full-color icons are primarily
  for app icons; use full-color UI icons only at large sizes where the icon is
  the focus of attention (for example, file and folder icons in a file manager).

### Reuse Before Creating

- Use GTK's built-in symbolic icon set and the Icon Dev Kit / Icon Library
  before drawing a new icon.
- Reuse existing icons wherever possible.

### Label or Icon, Not Both

- As a general rule, identify a control with either a label or an icon, not
  both. Combining them causes visual overload. Exceptions: sidebars and view
  switchers, where icon plus label is appropriate.
- Icon-only buttons are often preferable to text labels only when the icon is
  widely recognized. The set of commonly recognized icons is small: search,
  menu, forward, back, share. Domain-specific symbols may be recognized by
  specialist users.
- If in doubt, use a text label.
- Some icons only work as part of a set or pair. For example, "stop" (a square)
  needs the other media controls, and "remove" (a minus) needs "add".

### Creating Symbolic Icons

- Start with Symbolic Preview to generate the SVG template and preview contexts.
- Use a 16×16 px nominal size including margin for shape uniqueness and
  consistent visual weight.
- Use no perspective; simple orthogonal view.
- Use 2 px strokes for main features; avoid 1 px strokes where possible.
- Design monochrome, then let the toolkit recolor it.
- Communicate one property per icon; focus on what is distinct (rotate, tag,
  align).
- Align shapes to the pixel grid.
- If the metaphor uses negative space, verify it works with colors inverted.

## UI Styling

### Light and Dark Styles

- Most apps should default to the standard light style.
- A dark default is acceptable, primarily for apps that display rich visual
  content such as images or video.
- If the app defaults to light, it is encouraged to follow the system-wide style
  setting so users can choose dark.
- Per-app style preferences are primarily useful for text editors or apps used
  for long periods.
- When offering a per-app style preference, provide three options: light, dark,
  and follow system preference.
- Use `AdwStyleManager` for style APIs.

### High Contrast

- High contrast mode is an accessibility feature and must render correctly in
  every app.
- Test with the system high-contrast setting and with GTK Inspector.

### Built-in and Custom Styles

- Prefer Libadwaita's built-in style options and style classes (for example,
  suggested and destructive button styles).
- Keep custom styling to a minimum: it adds maintenance cost, bugs, and risks
  breaking accessibility and internationalization.
- When custom styling is necessary, use existing style classes and CSS
  variables wherever possible; they adapt to light, dark, and high-contrast
  styles automatically.
- Do not use classes or variables outside their intended purpose.

### Accessibility of Custom UI

- Never use color as the only way to distinguish information. Add at least one
  other cue: shape, position, or text.
- Avoid flashing or blinking elements; they can trigger visually induced
  seizures.
- Test custom UI thoroughly with the accessibility checks in
  `references/interaction.md`.
