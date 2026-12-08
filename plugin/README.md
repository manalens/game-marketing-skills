# game-marketing (Claude directory version)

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

Source and docs: https://github.com/manalens/game-marketing-skills
