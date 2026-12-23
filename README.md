# GNOME HIG Skill

An agent skill that teaches AI coding agents to design, build, and review
GNOME apps with GTK 4 and Libadwaita following the GNOME Human Interface
Guidelines.

Distributed from GitHub only.

## Install

Skills install into a project's `.agents/skills/` directory. Nothing is
installed globally.

### From a clone

```sh
git clone --depth 1 https://github.com/ashik-maybe/gnome-human-interface-guidelines-skills.git /tmp/gnome-skills
cd /path/to/your-project
/tmp/gnome-skills/scripts/install.sh
```

This copies `SKILL.md`, `references/`, and `LICENSE` into
`.agents/skills/gnome-hig/`.

### Manual symlink

```sh
mkdir -p .agents/skills
ln -s /path/to/gnome-skills .agents/skills/gnome-hig
```

## Use

Ask your agent to build or review a GNOME app. Examples:

- "Build a note-taking app for GNOME with a sidebar and editor."
- "Review this GTK 4 window for GNOME HIG violations."
- "Which dialog should I use for deleting an item?"
- "Make my layout work at 1024×600 and in phone width."

The agent loads `SKILL.md` and the needed reference files on demand.

## Contents

- `SKILL.md` — entry point: hard rules, workflow, pattern picks, checklist,
  pitfalls.
- `references/` — detailed HIG rules and GTK 4 / Libadwaita implementation
  notes.
  - `principles.md` — design principles and design tools.
  - `identity-and-style.md` — app naming, app icons, UI icons, styling.
  - `writing-and-typography.md` — writing style, capitalization, Unicode,
    typography.
  - `interaction.md` — pointer, touch, keyboard, shortcuts, accessibility.
  - `adaptive-navigation.md` — adaptive layouts, view switchers, sidebars,
    tabs, search.
  - `containers.md` — windows, header bars, popovers, panes, lists, selection
    modes.
  - `controls.md` — buttons, menus, switches, text fields, and other controls.
  - `feedback.md` — notifications, toasts, banners, progress, dialogs,
    placeholders, tooltips.
  - `gtk4-libadwaita.md` — current widget mapping, deprecations, recipes.
  - `reference.md` — standard shortcuts, palette, backgrounds.
  - `source-map.md` — every HIG page mapped to a reference file.
- `scripts/install.sh` — project-local installer.
- `scripts/verify.py` — repository validation.
- `evals/README.md` — test prompts and pass rubric.

## Verify

```sh
python3 scripts/verify.py
python3 scripts/verify.py --links   # also checks external URLs
```

And validate the skill with the Agent Skills reference validator:

```sh
python3 -m pip install skills-ref
mkdir -p /tmp/skills && ln -sfn "$PWD" /tmp/skills/gnome-hig
agentskills validate /tmp/skills/gnome-hig
```

## License and Credits

MIT. See `LICENSE`.

The references condense and cite the GNOME Human Interface Guidelines
(https://developer.gnome.org/hig/), developed by GNOME contributors. This
project is independent and not affiliated with or endorsed by the GNOME
Foundation.
