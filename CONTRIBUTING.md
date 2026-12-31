# Contributing

Thanks for helping. This repo values short, correct, tested skills over volume.

## What a skill is

A folder with a `SKILL.md` file, under the matching category:

```
skills/<category>/<skill-name>/
├── SKILL.md       # required
├── references/    # optional longer material, loaded only when needed
├── scripts/       # optional helpers with --help
└── assets/        # optional templates
```

Categories: `marketing/` (make and post content), `measure/` (find out what worked) and `launch/`
(store page, capsules, press, pricing, events and other launch work that is not code).
Start from [`templates/SKILL.template.md`](templates/SKILL.template.md).

## Rules

- **Frontmatter:** only `name` and `description`. `name` is lowercase letters, digits and hyphens,
  at most 64 characters, and equals the folder name. `description` is at most 1024 characters,
  says what the skill does and when to use it, and ends with a "Not for ..." clause.
- **Lean:** `SKILL.md` stays under about 400 lines. Push detail into `references/`.
- **Draft only:** a skill never posts, uploads, emails, buys or signs up. It writes files and tells
  the person what to do.
- **True claims only:** every hook, caption and title the skill writes must be true in the
  current build. Platform numbers (view counts, limits, rules) need a source and a date.
- **Facts table:** a Steam rule or a market benchmark that a skill states also has a row in
  [`facts.json`](facts.json). A row has the rule, the value and unit, the kind, the source and
  its URL, and the read date. It also lists the skills that state the value, and the terms that
  tie the number to the rule. The kind is `steam_rule` or `benchmark`. The Manalens launch playbook
  and Agent read the same rows. When a source changes, edit the row, then the skills it lists.
  The lint checks that each listed skill states the value.
- **Measurable:** each skill ends with a `## Measure` section: the link or tag to add, and the
  number to check later.
- **Gotchas and Version notes:** one `## Gotchas` section and one `## Version notes` section with
  "Last verified YYYY-MM-DD".
- **Original:** write in your own words. You may learn from videos and articles; cite them in
  `references/sources.md`. Never paste their text.
- **Evals:** add 3 prompts that should load the skill and 1 near-miss to
  [`evals/triggers.json`](evals/triggers.json).
- **Scripts:** have `--help`, exit non-zero on failure, and were run at least once.
- **Links:** game links follow [`docs/LINKS.md`](docs/LINKS.md). Links to manalens.dev inside a
  skill use `utm_source=skill&utm_campaign=game_marketing_skills&utm_content=<skill_name>`, at
  most 3 per SKILL.md. Never call Manalens a "free plan" or "free tools".
- **Manalens MCP:** when a Manalens MCP tool fits the skill, add a short `## With the Manalens MCP`
  section (how to tell it is connected, which tool and arguments, how the result maps into the
  output) and a `## Without it` section (the skill's own script or export, one tagged tool link,
  and one line: connect Manalens, 14-day trial).

Run `python3 scripts/lint_skills.py`, `python3 scripts/test_links.py`,
`python3 scripts/test_scripts.py` (needs ffmpeg), and `python3 scripts/test_workflows.py` before
you open a PR. CI runs all four, and checks that
`LAUNCH-PLAN.md` and `plugin/` are up to date. The last one checks
that every action in `.github/workflows/` is pinned to a full commit SHA.

`plugin/` is the copy of the skills for the Claude plugin directory: Markdown only, no scripts,
each skill directly in `plugin/skills/`. It is built from `skills/`, so never edit it by hand.
After you change a skill, run `python3 scripts/build_directory_plugin.py` and commit `plugin/` with
your change. CI fails if `plugin/` is out of date.

## The launch playbook

[`launch-plan.json`](launch-plan.json) is the launch playbook: the steps to market and launch an indie
game on Steam, in stages, as a graph. [`LAUNCH-PLAN.md`](LAUNCH-PLAN.md) is the same playbook to read.
Manalens shows this playbook in its app and on its website, so a fix here reaches every team that uses it.

To correct a step or add one:

1. Edit `launch-plan.json`. Never edit `LAUNCH-PLAN.md` by hand.
2. Give each claim a source. Add the source to `sources` once, then name its key in the step.
3. For a Valve rule or a benchmark, add a row to [`facts.json`](facts.json). Then write
   `{fact_id}` in the text, or `{fact_id:weeks}` for days shown as weeks, and list the row in the
   step's `facts`. Never type the number itself.
4. Keep a step's `id` when you change it. Teams save their progress by step id.
5. Run `python3 scripts/build_launch_plan.py`, then `python3 scripts/lint_skills.py`, and commit
   both files.

The lint checks the plan:

- Each step comes after earlier steps only, so the graph has no loops.
- The skills, facts, sources, and target dates that a step names all exist.
- A label is at most 23 characters, a hint is at most 30, and a step has 2 to 4 tasks.

CI fails if `LAUNCH-PLAN.md` is out of date.
