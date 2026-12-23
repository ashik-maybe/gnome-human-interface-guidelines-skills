# Extension Templates

These are the copy-ready files for a GNOME Shell 45+ extension. Create the files under the paths shown.

Replace `example@gjs.guide`, `Example Extension`, and
`org.gnome.shell.extensions.example` with your own UUID, name, and schema ID.

## `metadata.json`

```json
{
    "uuid": "example@gjs.guide",
    "name": "Example Extension",
    "description": "An example extension",
    "shell-version": ["45", "46", "47", "48", "49", "50", "51"],
    "url": "https://gjs.guide/extensions",
    "gettext-domain": "example@gjs.guide",
    "settings-schema": "org.gnome.shell.extensions.example"
}
```

## `extension.js`

```js
// Generated with AI for personal use.
// Do NOT upload to extensions.gnome.org (EGO) unless you understand JavaScript
// and can maintain this code.

import St from 'gi://St';

import {Extension} from 'resource:///org/gnome/shell/extensions/extension.js';
import * as Main from 'resource:///org/gnome/shell/ui/main.js';
import * as PanelMenu from 'resource:///org/gnome/shell/ui/panelMenu.js';

export default class ExampleExtension extends Extension {
    enable() {
        this._indicator = new PanelMenu.Button(0.0, this.metadata.name, false);

        const icon = new St.Icon({
            icon_name: 'face-laugh-symbolic',
            style_class: 'system-status-icon',
        });
        this._indicator.add_child(icon);

        Main.panel.addToStatusArea(this.uuid, this._indicator);
    }

    disable() {
        if (this._indicator) {
            this._indicator.destroy();
            this._indicator = null;
        }
    }
}
```

## `prefs.js`

```js
// Generated with AI for personal use.
// Do NOT upload to extensions.gnome.org (EGO) unless you understand JavaScript
// and can maintain this code.

import Gio from 'gi://Gio';
import Adw from 'gi://Adw';

import {ExtensionPreferences, gettext as _} from 'resource:///org/gnome/Shell/Extensions/js/extensions/prefs.js';

export default class ExamplePreferences extends ExtensionPreferences {
    fillPreferencesWindow(window) {
        const page = new Adw.PreferencesPage({
            title: _('General'),
            icon_name: 'dialog-information-symbolic',
        });
        window.add(page);

        const group = new Adw.PreferencesGroup({
            title: _('Appearance'),
            description: _('Configure the appearance of the extension'),
        });
        page.add(group);

        const row = new Adw.SwitchRow({
            title: _('Show Indicator'),
            subtitle: _('Whether to show the panel indicator'),
        });
        group.add(row);

        const settings = this.getSettings();
        settings.bind('show-indicator', row, 'active',
            Gio.SettingsBindFlags.DEFAULT);
    }
}
```

## `stylesheet.css`

```css
/* Add your Shell styles here. */

.example-extension-indicator {
    color: white;
}
```

## `schemas/org.gnome.shell.extensions.example.gschema.xml`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<schemalist>
  <schema id="org.gnome.shell.extensions.example" path="/org/gnome/shell/extensions/example/">
    <key name="show-indicator" type="b">
      <default>true</default>
      <summary>Show indicator</summary>
      <description>Whether to show the panel indicator</description>
    </key>
  </schema>
</schemalist>
```

## `po/example@gjs.guide.pot`

```po
# SOME DESCRIPTIVE TITLE.
# Copyright (C) YEAR THE PACKAGE'S COPYRIGHT HOLDER
# This file is distributed under the same license as the PACKAGE package.
# FIRST AUTHOR <EMAIL@ADDRESS>, YEAR.
#
#, fuzzy
msgid ""
msgstr ""
"Project-Id-Version: example@gjs.guide 1.0\n"
"Report-Msgid-Bugs-To: \n"
"POT-Creation-Date: 2026-11-11 00:00+0000\n"
"PO-Revision-Date: YEAR-MO-DA HO:MI+ZONE\n"
"Last-Translator: FULL NAME <EMAIL@ADDRESS>\n"
"Language-Team: LANGUAGE <LL@li.org>\n"
"Language: \n"
"MIME-Version: 1.0\n"
"Content-Type: text/plain; charset=UTF-8\n"
"Content-Transfer-Encoding: 8bit\n"

#: extension.js:8
msgid "Example Extension"
msgstr ""

#: prefs.js:13
msgid "General"
msgstr ""

#: prefs.js:20
msgid "Appearance"
msgstr ""

#: prefs.js:21
msgid "Configure the appearance of the extension"
msgstr ""

#: prefs.js:26
msgid "Show Indicator"
msgstr ""

#: prefs.js:27
msgid "Whether to show the panel indicator"
msgstr ""
```

## Scaffold script

This script copies the templates above into a new extension directory,
renaming the UUID, name, and GSettings schema ID. Save it as
`create-extension.sh` next to a directory containing the template files in the
same `templates/` layout shown here, or copy and substitute the placeholder
strings by hand.

```sh
#!/bin/sh -e

# Create a new extension from the templates.
# Usage: ./create-extension.sh <uuid> <name> [directory]

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "$SCRIPT_DIR/.."

UUID=${1:-example@gjs.guide}
NAME=${2:-Example Extension}
DEST=${3:-./$UUID}
SLUG=$(printf '%s' "$UUID" | cut -d@ -f1 | tr '[:upper:]' '[:lower:]' | tr -cd 'a-z0-9-')

if [ -z "$SLUG" ]; then
	SLUG=extension
fi

if [ -d "$DEST" ]; then
	echo "Directory exists: $DEST" >&2
	exit 1
fi

mkdir -p "$DEST/schemas" "$DEST/po"

sed -e "s/example@gjs.guide/$UUID/g" \
	-e "s/Example Extension/$NAME/g" \
	-e "s/org.gnome.shell.extensions.example/org.gnome.shell.extensions.$SLUG/g" \
	templates/metadata.json >"$DEST/metadata.json"

sed -e "s/example@gjs.guide/$UUID/g" \
	-e "s/Example Extension/$NAME/g" \
	templates/extension.js >"$DEST/extension.js"

sed -e "s/example@gjs.guide/$UUID/g" \
	-e "s/Example Extension/$NAME/g" \
	templates/prefs.js >"$DEST/prefs.js"

cp templates/stylesheet.css "$DEST/stylesheet.css"

sed -e "s/org.gnome.shell.extensions.example/org.gnome.shell.extensions.$SLUG/g" \
	templates/schemas/org.gnome.shell.extensions.example.gschema.xml \
	>"$DEST/schemas/org.gnome.shell.extensions.$SLUG.gschema.xml"

sed -e "s/example@gjs.guide/$UUID/g" \
	templates/po/example@gjs.guide.pot >"$DEST/po/$UUID.pot"

echo "Created $DEST"
```
