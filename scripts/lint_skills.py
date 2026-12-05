#!/usr/bin/env python3
"""Lint every skill in skills/<category>/<name>/SKILL.md against CONTRIBUTING.md.

Checks: frontmatter has only name and description; name matches the folder and the pattern;
description length and "Not for" clause; required sections; body length; relative links resolve;
scripts have --help that exits 0; no em or en dashes; each skill is in the marketplace and has
3 "should" and 1 "near-miss" prompt in evals/triggers.json.

Links to manalens.dev follow docs/LINKS.md: inside a skill, utm_source=skill,
utm_campaign=game_marketing_skills and utm_content=<skill name with underscores>; in the README and
docs, utm_source=github, utm_campaign=game_marketing_skills and a utm_content place. No utm_medium.
A SKILL.md has at most MAX_MANALENS_LINKS manalens.dev links. "free plan" and "free tool(s)" are
never said about Manalens.

facts.json (the Steam rules and benchmarks the skills state): every row has the fields, a known
kind, an https source and a read date; each skill it lists states its value; and a row of the
launch-timeline rules table with the same key has the same value and source.

launch-plan.json (the launch plan graph): see lint_launch_plan.
"""
import argparse
import datetime
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parent.parent
NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
REQUIRED = ["## Workflow", "## Measure", "## Gotchas", "## Version notes"]
CATEGORIES = {"marketing", "measure", "launch"}
CAMPAIGN = "game_marketing_skills"
MAX_MANALENS_LINKS = 3
# manalens.dev itself, not docs.manalens.dev or the events API.
MANALENS_URL = re.compile(r"https?://(?:www\.)?manalens\.dev(?![\w.-])[^\s)\]>\"'`,]*")
PLACE = re.compile(r"^[a-z0-9]+(_[a-z0-9]+)*$")
FREE_WORDS = re.compile(r"(?<!\")free (plan|tools?|manalens)\b", re.I)  # a quoted rule is fine


def manalens_links(text):
    """Every manalens.dev URL in the text, without trailing punctuation."""
    return [u.rstrip(".;:") for u in MANALENS_URL.findall(text)]


def link_errors(where, text, source, content=None):
    """UTM problems of the manalens.dev links in text (docs/LINKS.md).

    source is "skill" or "github". content is the exact utm_content a skill link needs, or None
    for repo links, which need any lower-case place name with underscores.
    """
    errs = []
    for url in manalens_links(text):
        q = {k: v[0] for k, v in parse_qs(urlsplit(url).query, keep_blank_values=True).items()}
        problems = []
        if q.get("utm_source") != source:
            problems.append(f"utm_source must be {source}")
        if q.get("utm_campaign") != CAMPAIGN:
            problems.append(f"utm_campaign must be {CAMPAIGN}")
        if "utm_medium" in q:
            problems.append("no utm_medium on a referral link")
        got = q.get("utm_content", "")
        if content is not None and got != content:
            problems.append(f"utm_content must be {content}")
        elif content is None and not PLACE.match(got):
            problems.append("utm_content must name the place, lower case with underscores")
        if problems:
            errs.append(f"{where}: link {url}: {'; '.join(problems)}")
    return errs


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None, text
    fm, body = m.group(1), text[m.end():]
    fields, key = {}, None
    for line in fm.splitlines():
        km = re.match(r"^([a-zA-Z_-]+):\s*(.*)$", line)
        if km:
            key = km.group(1)
            fields[key] = km.group(2).strip().lstrip(">|").strip()
        elif key:
            fields[key] = (fields[key] + " " + line.strip()).strip()
    return fields, body


def lint_skill(skill_dir, triggers, market, run_scripts):
    errs = []
    rel = skill_dir.relative_to(ROOT)
    md = skill_dir / "SKILL.md"
    text = md.read_text(encoding="utf-8")
    fields, body = frontmatter(text)
    if fields is None:
        return [f"{rel}: no frontmatter"]
    extra = set(fields) - {"name", "description"}
    if extra:
        errs.append(f"{rel}: extra frontmatter fields {sorted(extra)}")
    name = fields.get("name", "")
    if name != skill_dir.name or not NAME.match(name) or len(name) > 64:
        errs.append(f"{rel}: name '{name}' must match folder and [a-z0-9-], max 64")
    desc = fields.get("description", "")
    if not desc or len(desc) > 1024:
        errs.append(f"{rel}: description empty or over 1024 characters ({len(desc)})")
    if "Not for" not in desc:
        errs.append(f"{rel}: description has no 'Not for ...' clause")
    if skill_dir.parent.name not in CATEGORIES:
        errs.append(f"{rel}: category must be one of {sorted(CATEGORIES)}")
    for sec in REQUIRED:
        if not re.search(rf"^{re.escape(sec)}\b", body, re.M):
            errs.append(f"{rel}: missing section '{sec}'")
    if "Last verified 20" not in body:
        errs.append(f"{rel}: Version notes need 'Last verified YYYY-MM-DD'")
    if len(text.splitlines()) > 400:
        errs.append(f"{rel}: SKILL.md over 400 lines")
    n_links = len(manalens_links(text))
    if n_links > MAX_MANALENS_LINKS:
        errs.append(f"{rel}: SKILL.md has {n_links} manalens.dev links, at most {MAX_MANALENS_LINKS}")

    for f in skill_dir.rglob("*"):
        if f.is_file() and f.suffix in {".md", ".py", ".json", ".sh"}:
            content = f.read_text(encoding="utf-8")
            if "\u2014" in content or "\u2013" in content:
                errs.append(f"{f.relative_to(ROOT)}: contains an em or en dash")
            errs += link_errors(f.relative_to(ROOT), content, "skill", name.replace("-", "_"))
            if f.suffix == ".md" and re.search(r"manalens", content, re.I):
                for line in content.splitlines():
                    if FREE_WORDS.search(line) and "manalens" in line.lower():
                        errs.append(f"{f.relative_to(ROOT)}: never say 'free plan' or 'free tools' about Manalens")
            if f.suffix == ".md":
                prose = re.sub(r"^```.*?^```", "", content, flags=re.M | re.S)
                for link in re.findall(r"\]\(([^)#\s]+)", prose):
                    if link.startswith(("http://", "https://", "mailto:")):
                        continue
                    if not (f.parent / link).resolve().exists():
                        errs.append(f"{f.relative_to(ROOT)}: broken link {link}")

    if run_scripts:
        for script in sorted((skill_dir / "scripts").glob("*.py")):
            r = subprocess.run([sys.executable, str(script), "--help"], capture_output=True, text=True)
            if r.returncode != 0:
                errs.append(f"{script.relative_to(ROOT)}: --help exited {r.returncode}")

    kinds = [t["kind"] for t in triggers if t.get("id", "").startswith(name + ".")]
    if kinds.count("should") < 3 or kinds.count("near-miss") < 1:
        errs.append(f"{rel}: evals/triggers.json needs 3 'should' and 1 'near-miss' (has {kinds})")
    if f"./{rel.as_posix()}" not in market:
        errs.append(f"{rel}: not listed in .claude-plugin/marketplace.json")
    return errs


FACT_FIELDS = ["id", "rule", "value", "unit", "kind", "source", "source_url", "read_date", "skills", "terms"]
FACT_KINDS = {"steam_rule", "benchmark"}
FACT_ID = re.compile(r"^[a-z0-9]+(_[a-z0-9]+)*$")
RULES_TABLE = ROOT / "skills/launch/launch-timeline/references/steam-rules.md"


def value_forms(value):
    """The ways a skill may write a number: 2000, 2,000; and 100k for whole thousands."""
    forms = {str(value), f"{value:,}"}
    if value >= 1000 and value % 1000 == 0:
        forms.add(f"{value // 1000}k")
    return forms


def skill_text(skill_dir):
    """SKILL.md and every references/*.md of a skill, as one text."""
    return "\n".join(f.read_text(encoding="utf-8") for f in [skill_dir / "SKILL.md", *sorted((skill_dir / "references").glob("*.md"))] if f.exists())


def lint_facts(skills):
    """Problems in facts.json (see the module docstring)."""
    path = ROOT / "facts.json"
    if not path.exists():
        return ["facts.json is missing"]
    text = path.read_text(encoding="utf-8")
    if "\u2014" in text or "\u2013" in text:
        return ["facts.json: contains an em or en dash"]
    facts = json.loads(text).get("facts")
    if not isinstance(facts, list) or not facts:
        return ["facts.json: needs a non-empty facts list"]
    by_name = {s.name: s for s in skills}
    rules = {}
    for line in RULES_TABLE.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 7 and FACT_ID.match(cells[0]) and re.match(r"^\d+$", cells[1]):
            rules[cells[0]] = (int(cells[1]), cells[5])
    errs, seen = [], set()
    today = datetime.date.today()
    for i, fact in enumerate(facts):
        where = f"facts.json: {fact.get('id', f'row {i}')}"
        if list(fact) != FACT_FIELDS:
            errs.append(f"{where}: fields must be {', '.join(FACT_FIELDS)} in that order")
            continue
        if not FACT_ID.match(fact["id"]) or fact["id"] in seen:
            errs.append(f"{where}: id must be unique, lower case with underscores")
        seen.add(fact["id"])
        if not isinstance(fact["value"], int) or isinstance(fact["value"], bool) or fact["value"] <= 0:
            errs.append(f"{where}: value must be a positive whole number")
            continue
        if fact["kind"] not in FACT_KINDS:
            errs.append(f"{where}: kind must be one of {sorted(FACT_KINDS)}")
        if not fact["rule"].strip() or not fact["unit"].strip() or not fact["source"].strip():
            errs.append(f"{where}: rule, unit and source must not be empty")
        if not fact["source_url"].startswith("https://"):
            errs.append(f"{where}: source_url must be an https link")
        try:
            read = datetime.date.fromisoformat(fact["read_date"])
            if read > today:
                errs.append(f"{where}: read_date is in the future")
        except (TypeError, ValueError):
            errs.append(f"{where}: read_date must be YYYY-MM-DD")
        if not fact["terms"] or any(not t or t != t.lower() for t in fact["terms"]):
            errs.append(f"{where}: terms must be a list of lower-case words")
        if not fact["skills"]:
            errs.append(f"{where}: list at least one skill that states it")
        for name in fact["skills"]:
            if name not in by_name:
                errs.append(f"{where}: no skill {name}")
            elif not any(re.search(rf"(?<![\d,.]){re.escape(form)}(?![\d,])", skill_text(by_name[name]), re.I) for form in value_forms(fact["value"])):
                errs.append(f"{where}: skill {name} does not state {fact['value']}")
        if fact["id"] in rules and rules[fact["id"]] != (fact["value"], fact["source_url"]):
            errs.append(f"{where}: differs from the {fact['id']} row in {RULES_TABLE.relative_to(ROOT)}")
    return errs


PLAN_STEP_FIELDS = ["id", "stage", "label", "hint", "detail", "tasks", "after", "skill", "own_date",
                    "before_date", "days_before_launch", "sources", "facts"]
PLAN_PLACEHOLDER = re.compile(r"\{([a-z0-9_]+)(?::weeks)?\}")


def lint_launch_plan(skills):
    """launch-plan.json: known fields, unique ids, known stages, skills, facts, sources and dates;
    a step comes after earlier steps only (so no cycles); each {fact} in the text is in its facts
    list and the other way round; short labels and hints, 2 to 4 tasks, no dashes, https sources."""
    path = ROOT / "launch-plan.json"
    if not path.exists():
        return ["launch-plan.json is missing"]
    plan = json.loads(path.read_text(encoding="utf-8"))
    errs = []
    facts = {f["id"]: f for f in json.loads((ROOT / "facts.json").read_text(encoding="utf-8"))["facts"]}
    names = {s.name for s in skills}
    dates = set(plan.get("target_dates", []))
    stages = [s["id"] for s in plan.get("stages", [])]
    sources = plan.get("sources", {})
    for key, src in sources.items():
        if not PLACE.match(key) or not src.get("name") or not str(src.get("url", "")).startswith("https://"):
            errs.append(f"launch-plan.json: source {key} needs a snake_case key, a name and an https url")
    seen = {}
    used_sources = set()
    for i, step in enumerate(plan.get("steps", [])):
        sid = step.get("id", f"#{i}")
        where = f"launch-plan.json {sid}"
        extra = set(step) - set(PLAN_STEP_FIELDS)
        if extra:
            errs.append(f"{where}: unknown fields {sorted(extra)}")
        if not NAME.match(str(sid)) or sid in seen:
            errs.append(f"{where}: id must be unique and lower case with hyphens")
        if step.get("stage") not in stages:
            errs.append(f"{where}: unknown stage {step.get('stage')}")
        for before in step.get("after", []):
            if before not in seen:
                errs.append(f"{where}: after {before}, which must be an earlier step")
            elif stages.index(seen[before]) > stages.index(step["stage"]):
                errs.append(f"{where}: after {before}, which is in a later stage")
        seen[sid] = step.get("stage")
        if step.get("skill") and step["skill"] not in names:
            errs.append(f"{where}: no skill {step['skill']}")
        if step.get("own_date") and step["own_date"] not in dates:
            errs.append(f"{where}: own_date {step['own_date']} is not a target date")
        before_date = step.get("before_date")
        if before_date and (before_date.get("date") not in dates or not isinstance(before_date.get("days"), int)):
            errs.append(f"{where}: before_date needs a target date and whole days")
        if "days_before_launch" in step and not isinstance(step["days_before_launch"], int):
            errs.append(f"{where}: days_before_launch must be whole days")
        for key in step.get("sources", []):
            used_sources.add(key)
            if key not in sources:
                errs.append(f"{where}: no source {key}")
        texts = [step.get("label", ""), step.get("hint", ""), step.get("detail", ""), *step.get("tasks", [])]
        named = {m for text in texts for m in PLAN_PLACEHOLDER.findall(text)}
        listed = set(step.get("facts", []))
        for f in named | listed:
            if f not in facts:
                errs.append(f"{where}: no fact {f} in facts.json")
        if named != listed:
            errs.append(f"{where}: facts must list exactly the facts its text names ({sorted(named)})")
        if not 0 < len(step.get("label", "")) <= 23:
            errs.append(f"{where}: label must be 1 to 23 characters (it is a card title)")
        if not 0 < len(step.get("hint", "")) <= 30:
            errs.append(f"{where}: hint must be 1 to 30 characters")
        if not 2 <= len(step.get("tasks", [])) <= 4:
            errs.append(f"{where}: 2 to 4 tasks")
        if any("\u2014" in text or "\u2013" in text for text in texts):
            errs.append(f"{where}: contains an em or en dash")
    for key in set(sources) - used_sources:
        errs.append(f"launch-plan.json: source {key} is not used by any step")
    for stage in stages:
        if stage not in seen.values():
            errs.append(f"launch-plan.json: stage {stage} has no steps")
    return errs


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--no-scripts", action="store_true", help="skip running each script's --help")
    args = p.parse_args()

    triggers = json.loads((ROOT / "evals/triggers.json").read_text(encoding="utf-8"))
    market = {s for pl in json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())["plugins"]
              for s in pl.get("skills", [])}
    skills = sorted(p.parent for p in (ROOT / "skills").glob("*/*/SKILL.md"))
    if not skills:
        sys.exit("no skills found under skills/<category>/<name>/SKILL.md")

    errors = []
    for s in skills:
        errors += lint_skill(s, triggers, market, not args.no_scripts)
    for m in market:
        if not (ROOT / m / "SKILL.md").exists():
            errors.append(f"marketplace lists {m}, which has no SKILL.md")
    for doc in [ROOT / "README.md", ROOT / "CONTRIBUTING.md", *sorted((ROOT / "docs").glob("*.md"))]:
        if doc.exists():
            text = doc.read_text(encoding="utf-8")
            errors += link_errors(doc.relative_to(ROOT), text, "github")
            if FREE_WORDS.search(text):
                errors.append(f"{doc.relative_to(ROOT)}: never say 'free plan' or 'free tools' about Manalens")
            if "\u2014" in text or "\u2013" in text:
                errors.append(f"{doc.relative_to(ROOT)}: contains an em or en dash")
    errors += lint_facts(skills)
    errors += lint_launch_plan(skills)
    for t in triggers:
        if t.get("kind") not in {"should", "near-miss"}:
            errors.append(f"evals: {t.get('id')} kind must be 'should' or 'near-miss'")

    for e in errors:
        print(e)
    if errors:
        print(f"\n{len(errors)} problem(s) in {len(skills)} skills")
        sys.exit(1)
    print(f"ok: {len(skills)} skills")


if __name__ == "__main__":
    main()
