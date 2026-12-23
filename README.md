# GNOME Skills

[![verify](https://github.com/ashik-maybe/gnome-human-interface-guidelines-skills/actions/workflows/verify.yml/badge.svg)](https://github.com/ashik-maybe/gnome-human-interface-guidelines-skills/actions/workflows/verify.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](#license-and-credits)

A modular collection of [Agent Skills](https://agentskills.io) for GNOME
development:

- **`gnome-hig`** — design, build, and review GNOME apps with GTK 4 and
  Libadwaita following the GNOME Human Interface Guidelines (HIG).
- **`gnome-shell-extension`** — build, test, and review GNOME Shell 45+
  extensions with GJS, including preferences UI, GSettings, translations, and
  EGO review requirements.

Distributed from GitHub only. The skills install into a project's
`.agents/skills/` directory; nothing is installed globally and there are no
repository scripts, packages, or executables.

## Table of Contents

- [Why this collection](#why-this-collection)
- [Skills at a glance](#skills-at-a-glance)
- [Install](#install)
  - [Install the whole pack](#install-the-whole-pack)
  - [Install one skill](#install-one-skill)
  - [Update or uninstall](#update-or-uninstall)
  - [Develop with symlinks](#develop-with-symlinks)
  - [Verify an install](#verify-an-install)
- [`gnome-hig`](#gnome-hig)
- [`gnome-shell-extension`](#gnome-shell-extension)
- [Using both skills together](#using-both-skills-together)
- [How agents use these skills](#how-agents-use-these-skills)
- [Example prompts](#example-prompts)
- [Compatibility and requirements](#compatibility-and-requirements)
- [Repository design principles](#repository-design-principles)
- [Repository layout](#repository-layout)
- [Evaluations](#evaluations)
- [Verification and CI](#verification-and-ci)
- [Contributing](#contributing)
- [Scope and non-goals](#scope-and-non-goals)
- [License and credits](#license-and-credits)

## Why this collection

GNOME development spans two related but distinct worlds:

1. **GTK 4 / Libadwaita apps** follow the GNOME HIG: app identity, windows,
   navigation, adaptive layouts, controls, feedback patterns, keyboard
   shortcuts, accessibility, typography, and color.
2. **GNOME Shell extensions** are GJS programs loaded into the GNOME Shell
   process, with strict lifecycle, module, process-isolation, and GSettings
   rules. Their preferences UI is a separate GTK 4 / Libadwaita process.

AI coding agents are good at writing code and poor at knowing which GNOME
pattern applies, which API is current, and which older widget the HIG still
links to. These skills give agents the decisions, rules, reference tables, and
current APIs before they start, without shipping application templates or
runtime code.

## Skills at a glance

| Skill | Use it for | Target | Entry point |
| --- | --- | --- | --- |
| `gnome-hig` | Designing, building, or auditing GTK 4 / Libadwaita app UI against the GNOME HIG | GTK 4, Libadwaita 1.10, HIG snapshot `97028ea` (2026-06-20) | `skills/gnome-hig/SKILL.md` |
| `gnome-shell-extension` | Creating, porting, debugging, or reviewing GNOME Shell extensions and their preferences | GNOME Shell 45 and later, GJS ES modules | `skills/gnome-shell-extension/SKILL.md` |

Both skills are independent. Install one or both. Each `SKILL.md` includes a
trigger-rich `description` so an agent can choose the right skill from its
metadata, and a reference map so it loads only the reference files a task needs.

## Install

Skills are plain Markdown directories. No install script is shipped; install by
copying a skill directory into your project's `.agents/skills/` directory.
Prerequisites: `git` and a POSIX shell with `mktemp`, `mkdir`, and `cp`.

Run the commands below **from the root of your working project**. Nothing is
written outside the project except a temporary clone that is removed
afterward.

### Install the whole pack

This single command installs both skills into `.agents/skills/`:

```sh
tmp=$(mktemp -d) && git clone --depth 1 https://github.com/ashik-maybe/gnome-human-interface-guidelines-skills.git "$tmp/repo" && mkdir -p .agents/skills && cp -R "$tmp/repo/skills/." .agents/skills/ && rm -rf "$tmp"
```

What it does:

1. Creates a temporary directory and shallow-clones this repository into it.
2. Creates `.agents/skills/` in your project.
3. Copies every skill directory (`gnome-hig/` and `gnome-shell-extension/`)
   together with its `SKILL.md` and `references/`.
4. Removes the temporary clone.

Afterward, your project contains:

```text
.agents/
└── skills/
    ├── gnome-hig/
    │   ├── SKILL.md
    │   └── references/*.md
    └── gnome-shell-extension/
        ├── SKILL.md
        └── references/*.md
```

### Install one skill

Install only `gnome-hig`:

```sh
tmp=$(mktemp -d) && git clone --depth 1 https://github.com/ashik-maybe/gnome-human-interface-guidelines-skills.git "$tmp/repo" && mkdir -p .agents/skills && cp -R "$tmp/repo/skills/gnome-hig" .agents/skills/ && rm -rf "$tmp"
```

Install only `gnome-shell-extension`:

```sh
tmp=$(mktemp -d) && git clone --depth 1 https://github.com/ashik-maybe/gnome-human-interface-guidelines-skills.git "$tmp/repo" && mkdir -p .agents/skills && cp -R "$tmp/repo/skills/gnome-shell-extension" .agents/skills/ && rm -rf "$tmp"
```

The extension skill's templates and scaffold script are part of
`references/templates.md`, so there are no extra directories to copy.

### Update or uninstall

Re-running the whole-pack install overwrites matching files but does not remove
files that were deleted upstream. For a clean update:

```sh
rm -rf .agents/skills/gnome-hig .agents/skills/gnome-shell-extension
```

Then run the install command again. To pin a specific revision, clone the
repository, `git checkout` the desired commit, and copy from that clone.

Uninstall by deleting the skill directories you installed:

```sh
rm -rf .agents/skills/gnome-hig .agents/skills/gnome-shell-extension
```

To avoid committing installed skills, add `.agents/skills/` to your project's
`.gitignore`. If your team shares agent setup in the repository, commit
`.agents/skills/` instead.

### Develop with symlinks

When iterating on the skills locally, clone once and symlink the directories so
edits are picked up immediately:

```sh
mkdir -p .agents/skills
ln -s /path/to/gnome-human-interface-guidelines-skills/skills/gnome-hig .agents/skills/gnome-hig
ln -s /path/to/gnome-human-interface-guidelines-skills/skills/gnome-shell-extension .agents/skills/gnome-shell-extension
```

### Verify an install

Each skill directory must contain `SKILL.md` whose frontmatter `name` matches
the directory name, and a `references/` directory with Markdown files:

```sh
find .agents/skills -maxdepth 2 -name SKILL.md -print
head -n 8 .agents/skills/gnome-hig/SKILL.md
```

## `gnome-hig`

Designs, builds, and reviews GNOME apps with **GTK 4** and **Libadwaita**.
Code examples use **Python (PyGObject)**; widget names, properties, and rules
map directly to C, GJS, Vala, and Rust bindings.

The skill is written against GNOME HIG source commit
`97028eac37922e787cad5796215f7e986451883a` (2026-06-20) and checks API names
against **Libadwaita 1.10** and **GTK 4.25**. Where a HIG page links a deprecated
widget, the skill uses the current Libadwaita class and notes the replacement
(`AdwAlertDialog`, `AdwPreferencesDialog`, `AdwAboutDialog`,
`AdwOverlaySplitView`, `AdwBreakpoint`, and others).

### What it covers

- App naming, app icons, symbolic UI icons, and styling/theming rules
- Design principles and design review questions
- Typography, capitalization, headings, UI text, ellipses, and Unicode
- Pointer, touch, keyboard shortcuts, access keys, focus, and accessibility
- Standard shortcuts, reserved shortcuts, the GNOME color palette, and
  background rules
- Windows, header bars, popovers, utility panes, lists, grids, and selection
- Adaptive layout, navigation structures, view switchers, tabs, sidebars, and
  search
- Buttons, menus, switches, checkboxes, radio buttons, drop-downs, sliders,
  spin buttons, and text fields
- Toasts, banners, notifications, dialogs, progress bars, spinners,
  placeholder pages, and tooltips
- GTK 4 / Libadwaita implementation recipes, application skeleton, and
  deprecation mapping

### Reference files

| File | Covers |
| --- | --- |
| `references/principles.md` | Core design principles, design review questions, tools/resources |
| `references/identity-and-style.md` | App naming, app icons, UI icons, UI styling and CSS rules |
| `references/writing-and-typography.md` | Writing style, capitalization, headings, ellipses, periods, Unicode, typography |
| `references/interaction.md` | Pointer/touch, secondary actions, scrolling/zooming, shortcuts, access keys, keyboard navigation, accessibility, test matrix |
| `references/adaptive-navigation.md` | Adaptive design, navigation structures, browsing, view switchers, tabs, sidebars, search |
| `references/containers.md` | Windows, header bars, popovers, utility panes, boxed lists, grid views, list/column views, selection and edit modes |
| `references/controls.md` | Control selection and rules for buttons, menus, switches, text fields, checkboxes, radio buttons, drop-downs, sliders, spin buttons, overlaid controls |
| `references/feedback.md` | Feedback selection and rules for notifications, toasts, banners, progress, spinners, dialogs, placeholders, tooltips |
| `references/gtk4-libadwaita.md` | Version/deprecation map, app skeleton, windows, navigation, lists, controls, feedback, theming, shortcuts, accessibility, cross-platform notes |
| `references/reference.md` | Standard and legacy shortcuts, shortcuts dialog sections, color palette, backgrounds |
| `references/source-map.md` | Every HIG page mapped to the reference file that covers it, plus upstream/API links |

The skill entry point includes 25 hard rules, a 10-step workflow, a quick
pattern-pick table, the full reference map, a verification checklist, common
pitfalls, and HIG currency notes. It is 277 lines.

## `gnome-shell-extension`

Builds GNOME Shell extensions with **GJS** for **GNOME Shell 45 and later**,
including preferences UI in GTK 4 / Libadwaita.

The skill emphasizes the rules that break extensions and EGO reviews: create
nothing before `enable()`, tear everything down in synchronous `disable()`, use
ES module imports, never import `Gtk`/`Gdk`/`Adw` in the Shell process or
`St`/`Clutter`/`Meta`/`Shell` in `prefs.js`, declare the GSettings schema in
`metadata.json`, use gettext for user-visible strings, add accessible roles,
labels, and states to custom widgets, and keep the entry point small.

### What it covers

- Required and optional extension files, install paths, metadata fields, and
  lifecycle rules
- ES module import forms, resource paths, exports, and module splitting
- GSettings schemas, compilation, metadata declaration, reading settings, and
  preferences windows
- GJS fundamentals: async programming, main-loop sources, GObject, memory,
  style, and Gio
- UI patterns: panel indicators, popup menus, quick settings, notifications,
  dialogs, search providers, session modes, and St widgets
- Accessibility roles, labels, states, custom widget patterns, and testing
- Translation domain setup, gettext functions, POT generation, compilation,
  and marking strings
- Debugging with logs, environment variables, Looking Glass, GJS console,
  reload, and GDB
- Version targeting and porting notes, including GNOME 45 and GNOME 51 changes
- EGO review rules and legal/AI-generated-code requirements
- Copy-ready templates and a scaffold script preserved as Markdown

### Reference files

| File | Covers |
| --- | --- |
| `references/extension-anatomy.md` | Install paths, required/optional files, metadata fields, lifecycle, extension class, ExtensionBase API, process isolation, InjectionManager |
| `references/imports-and-modules.md` | Import forms, resource paths, exports, module split |
| `references/gjs-fundamentals.md` | Async programming, main-loop sources, GObject, memory, style, Gio |
| `references/preferences-and-settings.md` | GSettings schema, compilation, metadata declaration, reading settings, preferences window, testing |
| `references/translations.md` | Gettext domain, `_()`/`ngettext()`, POT generation, compilation, marking strings |
| `references/ui-patterns.md` | Panel indicator, popup menu, quick settings, notifications, dialogs, search provider, session modes, St widgets |
| `references/accessibility.md` | Accessibility roles, labels, states, custom widget pattern, testing |
| `references/debugging.md` | Test environment, logs, logging, environment variables, Looking Glass, GJS console, reload, GDB |
| `references/porting-and-version-targeting.md` | Declaring support, feature/version detection, GNOME 45 and GNOME 51 changes, porting guides |
| `references/review-and-best-practices.md` | Lifecycle rules, process isolation, deprecated modules, code quality, cleanup order, UI, metadata, GSettings, legal and AI rules |
| `references/templates.md` | Copy-ready `metadata.json`, `extension.js`, `prefs.js`, `stylesheet.css`, GSettings schema XML, POT template, and the scaffold script |
| `references/source-map.md` | Links to gjs.guide development, topics, upgrading, guidelines, GJS guides, and API references |

The skill entry point includes 12 hard rules, an 11-step workflow, the reference
map, template instructions, a 23-item pre-submission checklist, and common
pitfalls. It is 118 lines.

## Using both skills together

The skills are designed to compose:

- **Extension preferences UI:** load `gnome-shell-extension` for
  `ExtensionPreferences`, `getSettings()`, schema compilation, and lifecycle
  rules; load `gnome-hig` for GTK 4 / Libadwaita window structure, rows,
  dialogs, text, spacing, keyboard behavior, and accessibility.
- **App with a companion extension:** use `gnome-hig` for the main GTK 4 /
  Libadwaita app and `gnome-shell-extension` for the Shell-side integration.
- **Negative routing:** building or auditing a GTK app should load only
  `gnome-hig`; building a Shell extension should load `gnome-shell-extension`.
  Both `SKILL.md` files state this boundary explicitly so agents do not load the
  wrong skill or apply app HIG rules to Shell process code.

Install both when a project spans both worlds, or install only the skill you
need.

## How agents use these skills

These skills follow the Agent Skills pattern of **progressive disclosure**:

1. The agent sees each skill's `name` and `description` in YAML frontmatter and
   chooses whether a skill applies to the request.
2. If it applies, the agent reads `SKILL.md` for hard rules, workflow, pattern
   picks, reference map, checklists, and pitfalls.
3. The agent opens only the `references/*.md` files named in the map for the
   specific task. References are one level deep from `SKILL.md`.
4. The agent performs the work with its normal tools and reports what it
   actually ran or tested.

The repository contains no MCP server, plugin, binary, installer, or runtime
dependency. Every file is Markdown (plus `LICENSE`, `.gitignore`, and the CI
workflow), so skills are readable, diffable, and auditable before an agent uses
them.

## Example prompts

For `gnome-hig`:

- "Build a note-taking app for GNOME with a sidebar of notes and an editor."
- "Add a preferences dialog for auto-save interval, theme, and notifications."
- "Review this GTK 4 window for GNOME HIG violations."
- "Should I use a toast, a banner, or a dialog when the document becomes
  read-only?"
- "Make this window work at 1024×600 and at phone width."
- "Pick the right widgets for a three-option theme switcher."
- "Which shortcut should I use for duplicating the current item?"

For `gnome-shell-extension`:

- "Build a GNOME Shell extension that adds a panel indicator with a popup menu."
- "Add a preferences window with a GSettings switch and spin button."
- "Write a quick settings toggle or a search provider for GNOME Shell."
- "Review my extension's enable/disable cleanup before submitting to EGO."
- "Port my extension to GNOME 45 ES modules and declare supported Shell
  versions."
- "Why does my extension leak a timeout after it is disabled?"

## Compatibility and requirements

**To use the skills:** any agent or harness that discovers project skills under
`.agents/skills/`. If your agent reads skills from another project-local
location, copy or symlink the same directories there. Because the skills are
Markdown only, they can also be attached as context manually.

**To build apps described by `gnome-hig`:**

- GTK 4 and Libadwaita development files and bindings for your language
  (the examples use PyGObject: `gi`, GTK 4, and Libadwaita typelibs from your
  distribution's packages).
- A GNOME or GTK 4-capable desktop session for visual and accessibility
  testing.
- The skill targets GTK 4 / Libadwaita only. It is not a guide for Qt, macOS
  AppKit, or other toolkits.

**To build extensions described by `gnome-shell-extension`:**

- GNOME Shell 45 or later for testing; extension code uses ES modules.
- GJS, GLib/GSettings tooling (`glib-compile-schemas`), gettext tools
  (`xgettext`, `msgfmt`), and `gnome-extensions` for packaging and testing.
- A nested GNOME Shell or a test session for installing and reloading
  extensions safely.

The skills themselves have no runtime dependencies beyond a Markdown-reading
agent.

## Repository design principles

- **Modular:** one self-contained directory per skill under `skills/`. Each has
  its own `SKILL.md` and `references/` and can be installed independently.
- **Progressive disclosure:** concise entry points with detailed material in a
  single level of references. `SKILL.md` files stay well under 500 lines.
- **Markdown-only:** no scripts, binaries, templates directories, or build
  artifacts. Code samples and extension templates live in fenced code blocks in
  reference files. The only non-Markdown tracked files are `LICENSE`,
  `.gitignore`, and `.github/workflows/verify.yml`.
- **Source-anchored:** HIG references map every one of the 55 HIG pages to a
  covering file and pin the source revision; extension references link to
  gjs.guide and API documentation.
- **Current APIs first:** deprecated HIG-linked widgets are mapped to current
  Libadwaita 1.10 classes instead of being copied blindly.
- **Cross-skill routing:** each skill names the other and states when to use it,
  so agents pick the right tool and combine them for extension preferences UI.
- **GitHub-only distribution:** clone and copy from GitHub. No registry,
  installer script, badge, or package-manager command is used.
- **Verifiable:** CI validates every skill with the Agent Skills reference
  validator and enforces the Markdown-only repository shape.

## Repository layout

```text
.
├── .github/
│   └── workflows/
│       └── verify.yml
├── .gitignore
├── LICENSE
├── README.md
├── evals/
│   └── README.md
└── skills/
    ├── gnome-hig/
    │   ├── SKILL.md
    │   └── references/
    │       ├── adaptive-navigation.md
    │       ├── containers.md
    │       ├── controls.md
    │       ├── feedback.md
    │       ├── gtk4-libadwaita.md
    │       ├── identity-and-style.md
    │       ├── interaction.md
    │       ├── principles.md
    │       ├── reference.md
    │       ├── source-map.md
    │       └── writing-and-typography.md
    └── gnome-shell-extension/
        ├── SKILL.md
        └── references/
            ├── accessibility.md
            ├── debugging.md
            ├── extension-anatomy.md
            ├── gjs-fundamentals.md
            ├── imports-and-modules.md
            ├── porting-and-version-targeting.md
            ├── preferences-and-settings.md
            ├── review-and-best-practices.md
            ├── source-map.md
            ├── templates.md
            ├── translations.md
            └── ui-patterns.md
```

## Evaluations

`evals/README.md` contains manual agent-run prompts and a pass rubric for both
skills:

- **GNOME HIG prompts** cover a sidebar app, preferences, HIG review, offline
  state feedback, destructive-action confirmation, theme switcher, responsive
  layouts, and a negative trigger that must route to
  `gnome-shell-extension`.
- **Shell extension prompts** cover a panel indicator, GSettings preferences,
  EGO cleanup review, quick settings, and a negative trigger that must route to
  `gnome-hig`.
- The **pass rubric** checks correct references loaded, current APIs, HIG
  accuracy, exact numeric rules, keyboard/accessibility coverage, honest
  reporting of testing, negative triggers, and extension lifecycle/schema
  rules.

Run the relevant prompts after changing a `SKILL.md` or reference file. These
evaluations are manual and are not run in CI.

## Verification and CI

The GitHub Actions workflow at `.github/workflows/verify.yml` runs on every
push and pull request:

1. Installs the Agent Skills reference validator (`skills-ref==0.1.1`).
2. Fails if any tracked file is not Markdown (allowed exceptions: `LICENSE`,
   `.gitignore`, and `.github/workflows/*.yml`).
3. Runs `agentskills validate` on every directory under `skills/`.

Run the same validation locally:

```sh
python3 -m pip install --quiet skills-ref==0.1.1
for d in skills/*/; do agentskills validate "$d"; done
```

The validator checks each skill's frontmatter, naming, directory structure, and
spec conformance. Keep it green before opening a pull request.

## Contributing

Contributions that improve accuracy, add source-mapped rules, or fix broken
links are welcome.

1. Edit the source of truth under `skills/<skill-name>/`. Do not edit installed
   copies inside a downstream project.
2. Keep `SKILL.md` concise (well under 500 lines) and keep detailed material in
   `references/` one level deep.
3. Update the `SKILL.md` reference map and the relevant `source-map.md` when
   adding, removing, or renaming references.
4. Keep the repository Markdown-only. Put code, templates, and scripts in
   fenced code blocks inside Markdown references.
5. Use current GTK 4 / Libadwaita / GNOME Shell APIs and note any HIG or
   documentation conflict explicitly.
6. Update `evals/README.md` when behavior or trigger routing changes.
7. Validate locally with `agentskills validate`, keep commits atomic, and make
   sure CI passes.

When updating against a newer HIG snapshot, update `hig-revision` in
`skills/gnome-hig/SKILL.md` metadata and the baseline in
`skills/gnome-hig/references/source-map.md`.

## Scope and non-goals

- No starter application templates, generated projects, or build tooling for
  `gnome-hig`.
- No non-GTK adapters for the HIG skill; the implementation target is GTK 4 and
  Libadwaita.
- No runtime extension code, executable scripts, binaries, or compiled assets in
  this repository. The extension templates and scaffold script exist as
  copy-ready Markdown.
- No global install, package registry, or non-GitHub distribution.
- The skills complement, not replace, the GNOME HIG, Libadwaita, GTK, and
  gjs.guide documentation. Always verify against the linked upstream sources and
  test on a real GNOME system.

## License and credits

MIT. See [`LICENSE`](LICENSE).

The HIG references condense and cite the [GNOME Human Interface
Guidelines](https://developer.gnome.org/hig/), developed by GNOME contributors.
The GNOME Shell extension skill is informed by the [gjs.guide extensions
documentation](https://gjs.guide/extensions/) (MIT licensed) and was previously
published in the `gnome-shell-extension-skills` repository. Both skills now live
here in a single modular collection.

This project is independent and not affiliated with or endorsed by the GNOME
Foundation.
