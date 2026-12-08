# Privacy: game-marketing-skills

This note covers the skills in this repository and the `game-marketing` plugin built from them
(`plugin/`). Last updated 29 November 2026.

## What the skills are

The skills are Markdown instructions (and, in the full version, Python check scripts) that your
coding agent follows on your own computer. The skills contain no server, collect nothing for us,
and send nothing to us by themselves. They only draft files; they never post, upload, or email.

## Data the skills read and write

- **Your repository.** The skills read your game's files and git history, and write drafts into
  your repository (for example `marketing/`, `launch/`, `press/`, and `analytics/`).
- **Personal data you give them.** `press-outreach` and `creator-outreach` keep a contacts file with the names, email
  addresses, and outlets of press and creators you plan to contact. `playtest` summarises a survey
  export you provide, which can hold tester answers. These files stay in your repository. Delete
  them when you no longer need them.
- **Exports you provide.** The measure skills read CSV exports you download yourself (Steam,
  platform stats, web analytics) from your repository.

## Services the skills can contact

Your agent contacts these only when a skill step needs them, and with your agent's normal
permission prompts:

| Service | Skills | What is sent | When |
|---|---|---|---|
| Manalens MCP (`https://api.manalens.dev/mcp`) | attribution-report, creator-outreach, launch-timeline, marketing-retro, player-funnel, press-outreach, reddit-post, short-video, social-post, steam-capsules, steam-page-review, steam-pricing, tracking-plan, wishlist-analysis | Tool arguments such as a Steam app ID, a URL to tag, UTM values, date ranges, and draft store text to check | Only if you connected the Manalens MCP yourself. Manalens handles that data under its privacy policy: https://manalens.dev/privacy |
| Web search and public web pages | game-name-check, marketing-retro, tracking-plan | Search terms such as your game's name, and requests for public pages (Steam store, trademark databases, social handles) | When the skill asks your agent to look something up |

Nothing else is sent anywhere by the skills. Your agent and its provider (for example Anthropic for
Claude Code) handle your conversation under their own terms.

## Retention

The skills keep nothing outside your repository. Data sent to the Manalens MCP is kept by
Manalens until you delete it, as described in its privacy policy.

## Contact

Questions: https://manalens.dev/support
