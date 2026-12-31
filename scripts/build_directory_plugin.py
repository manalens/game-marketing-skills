#!/usr/bin/env python3
"""Build plugin/, the copy of the skills for the Claude plugin directory.

The Claude directory accepts only Markdown, text, JSON, YAML, and images from organizations that
are not Verified, with each skill directly in skills/. So this copy:

- puts every skill at plugin/skills/<name>/ (one level up from skills/<category>/<name>/),
- keeps SKILL.md and the Markdown files in references/ and assets/,
- turns each CSV file into a Markdown table with the same name and a .md extension,
- leaves out scripts/ (the check scripts stay in the full version),
- points links that leave the skill folder at the files on GitHub.

Do not edit plugin/ by hand. Edit skills/ and run:

    python3 scripts/build_directory_plugin.py          # write plugin/
    python3 scripts/build_directory_plugin.py --check  # fail if plugin/ is out of date (CI)
"""
from __future__ import annotations

import argparse
import csv
import filecmp
import io
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "plugin"
REPO_URL = "https://github.com/manalens/game-marketing-skills"
BLOB = f"{REPO_URL}/blob/main"
KEEP_DIRS = ("references", "assets")

NOTE = (
    "> **Claude directory version.** This copy has no check scripts. Where a step runs a script "
    "from `scripts/`, check the draft by hand against the rules in this file, or install the full "
    "version with the scripts: `npx skills add manalens/game-marketing-skills` "
    f"({REPO_URL})."
)

PLUGIN_JSON = {
    "name": "game-marketing",
    "version": "1.0.0",
    "description": (
        "20 skills for indie game marketing: devlog ideas from git, Shorts scripts, Reddit plans "
        "checked against 200 subreddits' rules, Steam page review, capsules, pricing, launch "
        "timeline, press kit, and wishlist attribution. The skills only draft files; nothing posts "
        "for you."
    ),
    "author": {"name": "Manalens"},
    "homepage": REPO_URL,
    "repository": REPO_URL,
    "license": "MIT",
    "supportUrl": "https://manalens.dev/support",
    "privacyPolicyUrl": f"{BLOB}/PRIVACY.md",
    "termsOfServiceUrl": "https://manalens.dev/terms",
    "keywords": ["gamedev", "indie games", "marketing", "steam", "reddit", "devlog", "launch"],
    "icon": ".claude-plugin/icon.png",
}

README = f"""# game-marketing (Claude directory version)

This folder is built from [`skills/`](../skills) by `scripts/build_directory_plugin.py`. Do not
edit it by hand.

It holds the same 21 skills as the full version, without the check scripts, because the Claude
plugin directory accepts only Markdown, JSON, YAML, and images. Install it in Claude Code:

```
/plugin install game-marketing --marketplace manalens/game-marketing-skills
```

For the version with the check scripts, install the full skills:

```bash
npx skills add manalens/game-marketing-skills
```

## Data and services

The skills draft files in your repository and contact nothing by themselves. Some steps can use:

- **The Manalens MCP**, only if you connect it: attribution-report, creator-outreach, launch-timeline,
  marketing-retro, player-funnel, press-outreach, reddit-post, short-video, social-post,
  steam-capsules, steam-page-review, steam-pricing, tracking-plan, and wishlist-analysis.
- **Web search and public pages** (Steam store, trademark databases, social handles):
  game-name-check, marketing-retro, and tracking-plan.

`press-outreach` and `creator-outreach` keep press and creator contacts (names and emails) in your repository. Details:
[PRIVACY.md](PRIVACY.md).

Source and docs: {REPO_URL}
"""

LINK = re.compile(r"(\]\()([^)\s]+)(\))")


def csv_to_md(path: Path) -> str:
    rows = list(csv.reader(io.StringIO(path.read_text(encoding="utf-8"))))
    if not rows:
        return ""
    width = max(len(r) for r in rows)
    esc = lambda c: c.replace("|", "\\|").replace("\n", " ").strip()
    lines = [f"# {path.stem}", "", f"Converted from `{path.name}` in the full version.", ""]
    lines.append("| " + " | ".join(esc(c) for c in rows[0] + [""] * (width - len(rows[0]))) + " |")
    lines.append("|" + "---|" * width)
    for r in rows[1:]:
        lines.append("| " + " | ".join(esc(c) for c in r + [""] * (width - len(r))) + " |")
    return "\n".join(lines) + "\n"


def rewrite(text: str, src_file: Path, skill_dir: Path, csv_names: set[str]) -> str:
    """Fix links for the new layout and point CSV mentions at their .md copies."""

    def fix(m: re.Match) -> str:
        target = m.group(2)
        if re.match(r"^[a-z]+:", target) or target.startswith("#"):
            return m.group(0)
        path, _, anchor = target.partition("#")
        resolved = (src_file.parent / path).resolve()
        try:
            rel = resolved.relative_to(skill_dir)
        except ValueError:
            rel = None
        if rel is not None and rel.parts and rel.parts[0] in KEEP_DIRS + ("SKILL.md",):
            new = path[:-4] + ".md" if path.endswith(".csv") else path
            return f"{m.group(1)}{new}{'#' + anchor if anchor else ''}{m.group(3)}"
        # Outside the skill folder, or inside scripts/: link to the file on GitHub.
        if not resolved.is_relative_to(ROOT):
            sys.exit(f"error: {src_file.relative_to(ROOT)}: the link '{target}' points outside the repository")
        gh = f"{BLOB}/{resolved.relative_to(ROOT).as_posix()}"
        return f"{m.group(1)}{gh}{'#' + anchor if anchor else ''}{m.group(3)}"

    text = LINK.sub(fix, text)
    for name in csv_names:
        text = re.sub(rf"((?:references|assets)/){re.escape(name)}\b", rf"\g<1>{name[:-4]}.md", text)
    return text


def add_note(skill_md: str) -> str:
    if not skill_md.startswith("---"):
        return NOTE + "\n\n" + skill_md
    end = skill_md.index("\n---", 3) + len("\n---")
    return skill_md[:end] + "\n\n" + NOTE + "\n" + skill_md[end:]


def build(out: Path) -> int:
    if out.exists():
        shutil.rmtree(out)
    (out / ".claude-plugin").mkdir(parents=True)
    (out / ".claude-plugin" / "plugin.json").write_text(json.dumps(PLUGIN_JSON, indent=2) + "\n")
    shutil.copyfile(ROOT / "docs/assets/plugin-icon.png", out / ".claude-plugin" / "icon.png")
    shutil.copyfile(ROOT / "LICENSE", out / "LICENSE")
    shutil.copyfile(ROOT / "PRIVACY.md", out / "PRIVACY.md")
    (out / "README.md").write_text(README)

    skills = sorted(p.parent for p in (ROOT / "skills").glob("*/*/SKILL.md"))
    names = [s.name for s in skills]
    dupes = {n for n in names if names.count(n) > 1}
    if dupes:
        sys.exit(f"skill names must be unique to flatten them: {sorted(dupes)}")

    for skill in skills:
        dest = out / "skills" / skill.name
        dest.mkdir(parents=True)
        csv_names = {p.name for d in KEEP_DIRS for p in (skill / d).glob("*.csv")}
        files = [skill / "SKILL.md"] + [p for d in KEEP_DIRS for p in sorted((skill / d).glob("*")) if p.is_file()]
        for src in files:
            rel = src.relative_to(skill)
            if src.suffix == ".csv":
                target = dest / rel.with_suffix(".md")
                text = csv_to_md(src)
            elif src.suffix == ".md":
                target = dest / rel
                text = rewrite(src.read_text(encoding="utf-8"), src, skill.resolve(), csv_names)
                if src.name == "SKILL.md" and rel.parent == Path("."):
                    text = add_note(text)
            else:
                sys.exit(f"{src}: only .md and .csv files go in references/ and assets/")
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
    return len(skills)


def same_tree(a: Path, b: Path) -> list[str]:
    diffs = []
    files_a = {p.relative_to(a) for p in a.rglob("*") if p.is_file()}
    files_b = {p.relative_to(b) for p in b.rglob("*") if p.is_file()}
    diffs += [f"missing: {p}" for p in sorted(files_a - files_b)]
    diffs += [f"extra: {p}" for p in sorted(files_b - files_a)]
    diffs += [f"changed: {p}" for p in sorted(files_a & files_b) if not filecmp.cmp(a / p, b / p, shallow=False)]
    return diffs


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="fail if plugin/ is not up to date")
    args = ap.parse_args()
    if args.check:
        with tempfile.TemporaryDirectory() as tmp:
            n = build(Path(tmp) / "plugin")
            diffs = same_tree(Path(tmp) / "plugin", OUT) if OUT.exists() else ["plugin/ does not exist"]
        if diffs:
            print("plugin/ is out of date. Run: python3 scripts/build_directory_plugin.py", file=sys.stderr)
            print("\n".join(diffs[:20]), file=sys.stderr)
            sys.exit(1)
        print(f"ok: plugin/ is up to date ({n} skills)")
    else:
        n = build(OUT)
        print(f"wrote plugin/ ({n} skills)")


if __name__ == "__main__":
    main()
