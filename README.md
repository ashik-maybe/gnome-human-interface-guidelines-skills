# GNOME Skills

A modular collection of agent skills covering GNOME development: apps with
GTK 4, Libadwaita and the HIG, and GNOME Shell extensions with GJS.

Distributed from GitHub only.

## Skills

- `gnome-hig` — design, build, and review GNOME apps with GTK 4 and Libadwaita
  following the GNOME Human Interface Guidelines.
- `gnome-shell-extension` — build GNOME Shell extensions with GJS for GNOME Shell
  45 and later, including `extension.js`, `prefs.js`, `metadata.json`, GSettings,
  translations, panel indicators, quick settings, and EGO review checks. Ships
  reference files, a template extension, and `scripts/create-extension.sh`.

## Install

Skills install into a project's `.agents/skills/` directory. Nothing is
installed globally.

### From a clone

```sh
git clone --depth 1 https://github.com/ashik-maybe/gnome-human-interface-guidelines-skills.git /tmp/gnome-skills
cd /path/to/your-project
/tmp/gnome-skills/scripts/install.sh
```

With no arguments, `scripts/install.sh` installs every skill in this repository
into `.agents/skills/`, including each skill's `SKILL.md`, `references/`, and
`LICENSE`, plus `scripts/` and `templates/` when present.

Install specific skills by name, or target another project directory:

```sh
/tmp/gnome-skills/scripts/install.sh gnome-hig
/tmp/gnome-skills/scripts/install.sh gnome-shell-extension
/tmp/gnome-skills/scripts/install.sh --project /path/to/your-project gnome-hig
```

### Manual symlink

```sh
mkdir -p .agents/skills
ln -s /path/to/gnome-skills/skills/gnome-hig .agents/skills/gnome-hig
ln -s /path/to/gnome-skills/skills/gnome-shell-extension .agents/skills/gnome-shell-extension
```

## Use

Ask your agent to build or review a GNOME app. Examples:

- "Build a note-taking app for GNOME with a sidebar and editor."
- "Review this GTK 4 window for GNOME HIG violations."
- "Which dialog should I use for deleting an item?"
- "Make my layout work at 1024×600 and in phone width."

Or ask it to build or review a GNOME Shell extension. Examples:

- "Build a GNOME Shell extension that adds a panel indicator."
- "Add a preferences window with GSettings for my extension."
- "Review my extension's enable/disable cleanup and EGO checklist."
- "Write a quick settings toggle or search provider for GNOME Shell."

Each skill loads its `SKILL.md` and the needed reference files on demand.

## Contents

```text
skills/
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
    ├── references/
    │   ├── accessibility.md
    │   ├── debugging.md
    │   ├── extension-anatomy.md
    │   ├── gjs-fundamentals.md
    │   ├── imports-and-modules.md
    │   ├── porting-and-version-targeting.md
    │   ├── preferences-and-settings.md
    │   ├── review-and-best-practices.md
    │   ├── source-map.md
    │   ├── translations.md
    │   └── ui-patterns.md
    ├── scripts/
    │   └── create-extension.sh
    └── templates/
        ├── extension.js
        ├── metadata.json
        ├── prefs.js
        ├── stylesheet.css
        ├── po/
        └── schemas/
```

Root files:

- `scripts/install.sh` — project-local installer for all or selected skills.
- `scripts/verify.py` — repository validation.
- `evals/README.md` — test prompts and pass rubric.

## Verify

```sh
python3 scripts/verify.py
python3 scripts/verify.py --links   # also checks external URLs
```

And validate every skill with the Agent Skills reference validator:

```sh
python3 -m pip install --quiet skills-ref==0.1.1
for d in skills/*/; do agentskills validate "$d"; done
```

## License and Credits

MIT. See `LICENSE`.

The HIG references condense and cite the GNOME Human Interface Guidelines
(https://developer.gnome.org/hig/), developed by GNOME contributors. The GNOME
Shell extension skill is informed by the gjs.guide extensions documentation
(MIT licensed, https://gjs.guide/extensions/) and was previously published in
the `gnome-shell-extension-skills` repository. Both skills now live here in a
single modular collection.

This project is independent and not affiliated with or endorsed by the GNOME
Foundation.
