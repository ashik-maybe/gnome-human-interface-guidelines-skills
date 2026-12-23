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
  reference files and copy-ready extension templates in
  `references/templates.md`.

## Install

Skills install into a project's `.agents/skills/` directory. Nothing is
installed globally.

From your project root, run this single command to install the whole pack:

```sh
git clone --depth 1 https://github.com/ashik-maybe/gnome-human-interface-guidelines-skills.git /tmp/gnome-skills && mkdir -p .agents/skills && cp -R /tmp/gnome-skills/skills/. .agents/skills/
```

It shallow-clones this repository into `/tmp/gnome-skills`, creates
`.agents/skills/` in the current project, and copies every skill directory
(`SKILL.md` and its `references/`) into it. You can delete `/tmp/gnome-skills`
afterward.

### Install one skill

Clone once, then copy only the skill directory you need:

```sh
git clone --depth 1 https://github.com/ashik-maybe/gnome-human-interface-guidelines-skills.git /tmp/gnome-skills
mkdir -p .agents/skills
cp -R /tmp/gnome-skills/skills/gnome-hig .agents/skills/
# or: cp -R /tmp/gnome-skills/skills/gnome-shell-extension .agents/skills/
```

### Manual symlink

```sh
mkdir -p .agents/skills
ln -s /path/to/gnome-skills/skills/gnome-hig .agents/skills/gnome-hig
ln -s /path/to/gnome-skills/skills/gnome-shell-extension .agents/skills/gnome-shell-extension
```

## Modular by Design

Each skill is self-contained and works on its own:

- `skills/gnome-hig/` — apps with GTK 4, Libadwaita, and the HIG.
- `skills/gnome-shell-extension/` — GNOME Shell extensions with GJS.

Every skill has its own `SKILL.md` and references. Each `SKILL.md` frontmatter
tells agents when to load it, so modern
agents pick the right skill from `.agents/skills/` automatically. Install both
when a project spans both worlds, or install only the one you need.

Use both together when building an extension's preferences UI (GTK 4 /
Libadwaita) or when an app ships a companion Shell extension: the extension
skill covers `extension.js`, `prefs.js`, GSettings, and EGO rules; the HIG skill
covers the window, controls, dialogs, text, and accessibility of the GTK UI.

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
    │   ├── templates.md
    │   ├── translations.md
    │   └── ui-patterns.md
evals/
└── README.md
```

## Repository Layout

The repository is Markdown-only: each skill is a self-contained directory with
`SKILL.md` and `references/`; `evals/README.md` holds test prompts; the GitHub
workflow validates every skill and enforces the Markdown-only layout.

## Verify

Validate every skill with the Agent Skills reference validator:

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
