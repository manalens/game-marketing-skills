# game-marketing (Claude directory version)

This folder is built from [`skills/`](../skills) by `scripts/build_directory_plugin.py`. Do not
edit it by hand.

It holds the same 22 skills as the full version, without the check scripts, because the Claude
plugin directory accepts only Markdown, JSON, YAML, and images. Install it in Claude Code:

```
/plugin install game-marketing --marketplace manalens/game-marketing-skills
```

For the version with the check scripts, install the full skills:

```bash
npx skills add manalens/game-marketing-skills
```

Source and docs: https://github.com/manalens/game-marketing-skills
