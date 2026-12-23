#!/usr/bin/env python3
"""Validate the skills in this repository.

Checks Agent Skills frontmatter, file references, Markdown links, code fences,
Python snippets, HIG coverage, and repository hygiene.

Usage:
    python3 scripts/verify.py [--links]

--links also checks every external URL in references/ (network required).
"""

from __future__ import annotations

import argparse
import ast
import concurrent.futures
import json
import re
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

HIG_PAGES = """
index
principles
resources
guidelines
guidelines/app-naming
guidelines/app-icons
guidelines/pointer-touch
guidelines/keyboard
guidelines/ui-icons
guidelines/ui-styling
guidelines/writing-style
guidelines/typography
guidelines/navigation
guidelines/adaptive
guidelines/accessibility
patterns
patterns/containers
patterns/containers/windows
patterns/containers/header-bars
patterns/containers/popovers
patterns/containers/utility-panes
patterns/containers/boxed-lists
patterns/containers/grid-views
patterns/containers/list-column-views
patterns/containers/selection-mode
patterns/nav
patterns/nav/browsing
patterns/nav/view-switchers
patterns/nav/tabs
patterns/nav/sidebars
patterns/nav/search
patterns/controls
patterns/controls/buttons
patterns/controls/menus
patterns/controls/switches
patterns/controls/text-fields
patterns/controls/checkboxes
patterns/controls/radio-buttons
patterns/controls/drop-downs
patterns/controls/sliders
patterns/controls/spin-buttons
patterns/controls/overlaid
patterns/feedback
patterns/feedback/notifications
patterns/feedback/toasts
patterns/feedback/banners
patterns/feedback/progress-bars
patterns/feedback/spinners
patterns/feedback/dialogs
patterns/feedback/placeholders
patterns/feedback/tooltips
reference
reference/keyboard
reference/palette
reference/backgrounds
""".split()

PALETTE_NAMES = [
    f"{family} {i}"
    for family in (
        "Blue",
        "Green",
        "Yellow",
        "Orange",
        "Red",
        "Purple",
        "Brown",
        "Light",
        "Dark",
    )
    for i in range(1, 6)
]

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
FENCE_RE = re.compile(r"^```")
URL_RE = re.compile(r"https?://[^\s)>'\"]+")


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.checks = 0

    def ok(self, message: str) -> None:
        self.checks += 1
        print(f"ok   {message}")

    def fail(self, message: str) -> None:
        self.checks += 1
        self.errors.append(message)
        print(f"FAIL {message}")

    def warn(self, message: str) -> None:
        self.warnings.append(message)
        print(f"WARN {message}")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    """Parse the small subset of YAML used by SKILL.md frontmatter."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("missing opening frontmatter fence")
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        raise ValueError("missing closing frontmatter fence")
    data: dict[str, str] = {}
    key: str | None = None
    for raw in lines[1:end]:
        line = raw.rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith((" ", "\t")) and key:
            data[key] = (data[key] + " " + line.strip()).strip()
            continue
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if not m:
            raise ValueError(f"cannot parse frontmatter line: {raw!r}")
        key, value = m.group(1), m.group(2).strip()
        if value in (">", ">-", "|", "|-"):
            value = ""
        elif len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        data[key] = value
    return data, "\n".join(lines[end + 1 :])


def check_frontmatter(skill_dir: Path, report: Report) -> tuple[str, str]:
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        report.fail(f"{skill_dir.relative_to(ROOT)}: missing SKILL.md")
        return "", ""
    text = skill_md.read_text(encoding="utf-8")
    try:
        fm, body = parse_frontmatter(text)
    except ValueError as exc:
        report.fail(f"{skill_md.relative_to(ROOT)}: {exc}")
        return "", ""

    name = fm.get("name", "")
    desc = fm.get("description", "")
    if not name or not NAME_RE.match(name) or len(name) > 64:
        report.fail(f"{skill_md.relative_to(ROOT)}: invalid name {name!r}")
    if skill_dir.name != name and skill_dir != ROOT:
        report.fail(
            f"{skill_md.relative_to(ROOT)}: name {name!r} does not match directory"
        )
    if not desc or len(desc) > 1024:
        report.fail(
            f"{skill_md.relative_to(ROOT)}: description must be 1-1024 characters (got {len(desc)})"
        )
    lines = text.count("\n") + 1
    if lines > 500:
        report.fail(f"{skill_md.relative_to(ROOT)}: {lines} lines (max 500)")
    report.ok(f"{skill_md.relative_to(ROOT)}: frontmatter ({name}, {lines} lines)")
    return body, name


def check_markdown(skill_dir: Path, report: Report) -> None:
    md_files = [skill_dir / "SKILL.md"] + sorted(
        (skill_dir / "references").glob("*.md")
    )
    for path in md_files:
        if not path.exists():
            continue
        rel = path.relative_to(ROOT)
        text = path.read_text(encoding="utf-8")
        if FENCE_RE.search(text):
            # Count lines that are exactly a fence opener/closer.
            fences = [ln for ln in text.splitlines() if ln.startswith("```")]
            if len(fences) % 2:
                report.fail(f"{rel}: unbalanced code fences")
        for m in LINK_RE.finditer(text):
            target = m.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = target.split("#", 1)[0]
            if not target:
                continue
            resolved = (path.parent / target).resolve()
            if not resolved.exists():
                report.fail(f"{rel}: broken relative link {target!r}")
        # Python fences must compile.
        blocks = re.findall(r"```python\n(.*?)```", text, re.S)
        for idx, block in enumerate(blocks, 1):
            try:
                ast.parse(block)
            except SyntaxError as exc:
                report.fail(f"{rel}: Python snippet {idx} does not parse: {exc}")
        if "TODO" in text or "TBD" in text or "FIXME" in text:
            report.fail(f"{rel}: placeholder marker found")
    report.ok(f"{skill_dir.relative_to(ROOT)}: markdown links, fences, snippets")


def check_reference_map(skill_dir: Path, body: str, report: Report) -> None:
    refs = sorted(p.name for p in (skill_dir / "references").glob("*.md"))
    missing = [r for r in refs if r not in body]
    if missing:
        report.fail(
            f"{skill_dir.relative_to(ROOT)}: references not mentioned in SKILL.md: {missing}"
        )
    broken = [
        name
        for name in re.findall(r"references/[A-Za-z0-9_.-]+\.md", body)
        if not (skill_dir / name).exists()
    ]
    if broken:
        report.fail(
            f"{skill_dir.relative_to(ROOT)}: missing reference files: {sorted(set(broken))}"
        )
    report.ok(f"{skill_dir.relative_to(ROOT)}: {len(refs)} references mapped")


def check_gnome_hig(skill_dir: Path, report: Report) -> None:
    source_map = skill_dir / "references" / "source-map.md"
    ref = skill_dir / "references" / "reference.md"
    if not source_map.exists():
        return
    text = source_map.read_text(encoding="utf-8")
    missing = [
        page
        for page in HIG_PAGES
        if f"https://developer.gnome.org/hig/{page}.html" not in text
    ]
    if missing:
        report.fail(f"HIG coverage: missing pages in source-map.md: {missing}")
    else:
        report.ok(f"HIG coverage: all {len(HIG_PAGES)} pages mapped")

    if ref.exists():
        ref_text = ref.read_text(encoding="utf-8")
        missing_colors = [
            name for name in PALETTE_NAMES if f"| {name} |" not in ref_text
        ]
        if missing_colors:
            report.fail(f"palette: missing colors: {missing_colors}")
        else:
            report.ok(f"palette: all {len(PALETTE_NAMES)} colors present")


def check_skill_assets(skill_dir: Path, report: Report) -> None:
    """Validate extension templates/schemas when this skill ships them."""
    scripts = skill_dir / "scripts"
    if scripts.is_dir():
        for script in sorted(scripts.glob("*.sh")):
            proc = subprocess.run(
                ["sh", "-n", str(script)], capture_output=True, text=True
            )
            if proc.returncode != 0:
                report.fail(
                    f"{script.relative_to(ROOT)}: shell syntax error: {proc.stderr.strip()}"
                )
            else:
                report.ok(f"{script.relative_to(ROOT)}: shell syntax ok")
    templates = skill_dir / "templates"
    if not templates.is_dir():
        return
    metadata = templates / "metadata.json"
    if metadata.exists():
        try:
            json.loads(metadata.read_text(encoding="utf-8"))
            report.ok(
                f"{skill_dir.relative_to(ROOT)}: templates/metadata.json is valid JSON"
            )
        except json.JSONDecodeError as exc:
            report.fail(f"{metadata.relative_to(ROOT)}: {exc}")
    schemas = list(templates.glob("schemas/*.gschema.xml"))
    if schemas:
        import xml.etree.ElementTree as ET

        for schema in schemas:
            try:
                ET.parse(schema)
                report.ok(f"{skill_dir.relative_to(ROOT)}: {schema.name} is valid XML")
            except ET.ParseError as exc:
                report.fail(f"{schema.relative_to(ROOT)}: {exc}")
    node = subprocess.run(
        ["sh", "-c", "command -v node"], capture_output=True, text=True
    )
    if node.returncode == 0:
        for js in sorted(templates.glob("*.js")):
            proc = subprocess.run(
                ["node", "--input-type=module", "--check"],
                input=js.read_text(encoding="utf-8"),
                capture_output=True,
                text=True,
            )
            if proc.returncode != 0:
                report.fail(
                    f"{js.relative_to(ROOT)}: syntax error: {proc.stderr.strip()}"
                )
            else:
                report.ok(f"{skill_dir.relative_to(ROOT)}: {js.name} syntax ok")


def check_repo_hygiene(report: Report) -> None:
    files = [
        p
        for p in ROOT.rglob("*")
        if p.is_file()
        and ".git" not in p.parts
        and p.suffix in {".md", ".py", ".sh", ".yml", ".yaml", ".json", ".txt"}
    ]
    forbidden = []
    for path in files:
        for word in ("skills.sh", "npx skills"):
            if word in path.read_text(encoding="utf-8", errors="ignore").lower():
                forbidden.append(f"{path.relative_to(ROOT)}: contains {word!r}")
    # The verifier itself mentions the forbidden strings to enforce them.
    forbidden = [f for f in forbidden if not f.startswith("scripts/verify.py")]
    if forbidden:
        report.fail("skills.sh references found: " + "; ".join(forbidden))
    else:
        report.ok("hygiene: no skills.sh references")
    if not (ROOT / "LICENSE").exists():
        report.fail("missing LICENSE")
    else:
        report.ok("hygiene: LICENSE present")


def check_external_links(report: Report) -> None:
    urls: set[str] = set()
    for path in ROOT.rglob("*.md"):
        if ".git" in path.parts:
            continue
        for url in URL_RE.findall(path.read_text(encoding="utf-8")):
            urls.add(url.rstrip(".,;"))
    if not urls:
        return

    def fetch(url: str) -> tuple[str, str]:
        for _ in range(2):
            try:
                req = urllib.request.Request(
                    url, method="HEAD", headers={"User-Agent": "gnome-hig-verify/1.0"}
                )
                with urllib.request.urlopen(req, timeout=25) as resp:
                    return url, str(resp.status)
            except urllib.error.HTTPError as exc:
                if exc.code in (405, 403):
                    try:
                        req = urllib.request.Request(
                            url, headers={"User-Agent": "gnome-hig-verify/1.0"}
                        )
                        with urllib.request.urlopen(req, timeout=25) as resp:
                            return url, str(resp.status)
                    except Exception:
                        continue
                return url, str(exc.code)
            except Exception:
                continue
        return url, "error"

    bad = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        for url, status in pool.map(fetch, sorted(urls)):
            if not status.startswith("2"):
                bad.append((url, status))
    if bad:
        for url, status in bad:
            report.warn(f"link check: {url} -> {status}")
    else:
        report.ok(f"external links: {len(urls)} URLs reachable")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--links", action="store_true", help="also check external URLs")
    args = parser.parse_args()

    report = Report()
    skill_dirs: list[Path] = []
    if (ROOT / "SKILL.md").exists():
        skill_dirs.append(ROOT)
    skills_root = ROOT / "skills"
    if skills_root.is_dir():
        skill_dirs.extend(p.parent for p in sorted(skills_root.glob("*/SKILL.md")))
    if not skill_dirs:
        report.fail("no SKILL.md found")
    for skill_dir in skill_dirs:
        body, name = check_frontmatter(skill_dir, report)
        check_markdown(skill_dir, report)
        check_reference_map(skill_dir, body, report)
        if name == "gnome-hig":
            check_gnome_hig(skill_dir, report)
        check_skill_assets(skill_dir, report)
    check_repo_hygiene(report)
    if args.links:
        check_external_links(report)

    print()
    if report.errors:
        print(f"{len(report.errors)} error(s), {len(report.warnings)} warning(s)")
        return 1
    print(
        f"All checks passed ({report.checks} checks, {len(report.warnings)} warnings)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
