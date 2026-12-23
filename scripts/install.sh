#!/bin/sh
# Install GNOME skills into a project's .agents/skills directory.
#
# Usage:
#   scripts/install.sh [--project DIR] [skill ...]
#
# With no skill names, every skill in this repository is installed.
# Destination: <project>/.agents/skills/<skill-name>/
set -eu

REPO_URL="https://github.com/ashik-maybe/gnome-human-interface-guidelines-skills.git"
PROJECT="."
SKILLS=""

while [ $# -gt 0 ]; do
	case "$1" in
	--project)
		[ $# -ge 2 ] || { echo "error: --project needs a directory" >&2; exit 2; }
		PROJECT=$2
		shift 2
		;;
	--help | -h)
		sed -n '2,9p' "$0" | sed 's/^# \{0,1\}//'
		exit 0
		;;
	-*)
		echo "error: unknown option: $1" >&2
		exit 2
		;;
	*)
		SKILLS="$SKILLS $1"
		shift
		;;
	esac
done

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
REPO_ROOT=$(CDPATH= cd -- "$SCRIPT_DIR/.." && pwd)
TMP_ROOT=""

cleanup() {
	if [ -n "$TMP_ROOT" ] && [ -d "$TMP_ROOT" ]; then
		rm -rf "$TMP_ROOT"
	fi
}
trap cleanup EXIT

if [ -f "$REPO_ROOT/SKILL.md" ] || [ -d "$REPO_ROOT/skills" ]; then
	SOURCE_ROOT=$REPO_ROOT
else
	TMP_ROOT=$(mktemp -d)
	echo "Cloning $REPO_URL"
	git clone --depth 1 --quiet "$REPO_URL" "$TMP_ROOT/repo"
	SOURCE_ROOT="$TMP_ROOT/repo"
fi

if [ ! -d "$PROJECT" ]; then
	echo "error: project directory does not exist: $PROJECT" >&2
	exit 1
fi
PROJECT=$(CDPATH= cd -- "$PROJECT" && pwd)
DEST_ROOT="$PROJECT/.agents/skills"

# Discover available skills. A root SKILL.md is a legacy single-skill layout;
# skills/<name>/SKILL.md is the multi-skill collection layout.
AVAILABLE=""
if [ -f "$SOURCE_ROOT/SKILL.md" ]; then
	ROOT_NAME=$(sed -n 's/^name:[[:space:]]*//p' "$SOURCE_ROOT/SKILL.md" | head -n 1)
	AVAILABLE=${ROOT_NAME:-gnome-hig}
fi
if [ -d "$SOURCE_ROOT/skills" ]; then
	for dir in "$SOURCE_ROOT"/skills/*/; do
		[ -f "$dir/SKILL.md" ] || continue
		name=$(basename "$dir")
		AVAILABLE="$AVAILABLE $name"
	done
fi

if [ -z "$SKILLS" ]; then
	SKILLS=$AVAILABLE
fi

install_one() {
	name=$1
	if [ -f "$SOURCE_ROOT/skills/$name/SKILL.md" ]; then
		src="$SOURCE_ROOT/skills/$name"
	elif [ -f "$SOURCE_ROOT/SKILL.md" ] && [ "$name" = "$(sed -n 's/^name:[[:space:]]*//p' "$SOURCE_ROOT/SKILL.md" | head -n 1)" ]; then
		src="$SOURCE_ROOT"
	else
		echo "error: unknown skill: $name (available:$AVAILABLE)" >&2
		exit 1
	fi

	dest="$DEST_ROOT/$name"
	if [ -e "$dest" ]; then
		echo "error: already exists: $dest" >&2
		exit 1
	fi
	mkdir -p "$dest"
	cp "$src/SKILL.md" "$dest/SKILL.md"
	[ -d "$src/references" ] && cp -R "$src/references" "$dest/references"
	if [ "$src" != "$SOURCE_ROOT" ]; then
		[ -d "$src/scripts" ] && cp -R "$src/scripts" "$dest/scripts"
		[ -d "$src/templates" ] && cp -R "$src/templates" "$dest/templates"
		[ -f "$src/LICENSE" ] && cp "$src/LICENSE" "$dest/LICENSE"
	fi
	if [ -f "$SOURCE_ROOT/LICENSE" ]; then
		cp "$SOURCE_ROOT/LICENSE" "$dest/LICENSE"
	fi
	echo "Installed $name -> $dest"
}

for name in $SKILLS; do
	install_one "$name"
done

echo
echo "Skills installed in $DEST_ROOT"
echo "Commit .agents/skills/ or ignore it, depending on your project workflow."
