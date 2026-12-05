---
name: email-sequence
description: >
  Plans and drafts the emails an indie game sends to its own mailing list: the welcome sequence
  after a signup, the give-give-give-ask emails between announcements, the launch week emails
  around Steam's own wishlist emails, sale and update emails, back catalog emails, and the yearly
  list cleanup. Writes a dated send calendar and each email as a draft with one ask and a tagged
  Steam link, then checks every draft with a script for subject length, unsubscribe text, a postal
  address, untagged Steam links, and more than one ask. Use for "what should I email my players",
  "write my launch week emails", "plan my game newsletter" or "set up a welcome sequence for my
  game". Drafts only; never sends email or connects a mail service. Not for the signup form and
  the first welcome email (`signup-form`), measuring what a send brought (`marketing-retro`), or
  emails to press and creators (`press-outreach`).
---

> **Claude directory version.** This copy has no check scripts. Where a step runs a script from `scripts/`, check the draft by hand against the rules in this file, or install the full version with the scripts: `npx skills add manalens/game-marketing-skills` (https://github.com/manalens/game-marketing-skills).


# Email sequence

A game's mailing list is the one channel where the developer decides who hears what, and when.
Steam emails wishlisters at release and for big discounts, but on Valve's schedule. The list
works only if each email gives players a reason to open the next one, and asks for one thing.

The skill writes `marketing/email/calendar.md` (the dated send plan) and one draft file per
email in `marketing/email/drafts/`, then checks the drafts.

## Inputs

Look in the repo first. Ask only for what is missing.

1. **The game in one line** and its stage (no page yet, Coming Soon, demo, launched).
2. **Key dates:** Steam page live, demo, Next Fest, Kickstarter, release, launch discount end,
   planned sales. Read `marketing/launch/timeline.md` from `launch-timeline` if it exists.
3. **The list:** rough size, the signup offer, and what the welcome email already sends (read
   `marketing/signup/signup.md` from `signup-form` if it exists).
4. **What the developer can give:** art, soundtrack tracks, character profiles, design sketches,
   a devlog story, older games. Only list what exists.
5. **Steam App ID** for the tagged wishlist and store links.
6. **`marketing/rules.md`:** the do-not-say list and the studio voice.

## With the Manalens MCP

It is connected when your tool list has `campaign_link`. Any Manalens API key or OAuth
connection can call it.

- **One link per email:** call `campaign_link` with
  `{"app": "<App ID>", "utm_source": "newsletter", "utm_medium": "email", "utm_campaign": "<send id>"}`
  for each email in the calendar, such as `welcome_4` or `launch_day`. Put the returned `url` in
  that draft. Fix each `warning` in `issues`.

## Without it

Write each link by hand from [docs/LINKS.md](https://github.com/manalens/game-marketing-skills/blob/main/docs/LINKS.md), with `utm_source=newsletter`,
`utm_medium=email`, and one `utm_campaign` per send. To build tagged Steam links in the browser,
use the
[Steam UTM link builder](https://manalens.dev/tools/steam-utm-builder?utm_source=skill&utm_campaign=game_marketing_skills&utm_content=email_sequence).
To build the links from this skill next time, connect Manalens (14-day trial):
https://docs.manalens.dev/mcp/overview

## Workflow

1. **Set the cadence.** At least one email every two weeks, and three give emails for each ask
   (give, give, give, ask). A give email is something players enjoy without buying. An ask is one
   action: wishlist, buy, back, join, or reply.
2. **Write the welcome sequence** (automatic, after the signup-form welcome email):
   | Email | When | Job | Ask |
   |---|---|---|---|
   | A question | Day 2 | How did you find the game? What do you play? | Reply |
   | Your story | Day 5 | Who makes the game, and why | None |
   | The core moment | Day 8 | A GIF or clip | Wishlist on Steam |
   | The community | Day 12 | Discord, subreddit, or forum | Join |
   | Your other games | Day 16 | One older game, as part of the story | Wishlist or buy |
   Skip a row that has nothing real behind it (no older game, no Discord).
3. **Fill the calendar between announcements** with give emails from
   [references/email-ideas.md](references/email-ideas.md). Put each real milestone (page live,
   demo, Next Fest, Kickstarter, release date) on its date as an ask email.
4. **Plan launch week around Steam.** Steam emails wishlisters at release and for discounts of
   20% or more that run over 8 hours, at most one email per player per game every 2 weeks. The
   developer's own list has no such limit, so it carries the dates and the story:
   | When | Email | Link |
   |---|---|---|
   | 7 days before | Date, time, price, launch discount | Wishlist |
   | 1 day before | Tomorrow, exact time in a few time zones | Wishlist |
   | Launch day | Out now, short, one button | Store page |
   | Mid-week | Only readers who opened but did not click | Store page |
   | Last day of the launch discount | Last call, price goes up tomorrow | Store page |
   | After week one | Thanks, best reviews, first patch, what comes next | Review |
   Email the list before any social post. For a Kickstarter, use the same shape around the
   campaign's first and last 48 hours.
5. **Plan after launch:** one email per content update, own discount, seasonal sale, and
   anniversary. One back catalog story per older game. A partner email only for a game in the
   same genre that the developer likes. Once or twice a year, email readers with no click in six
   months, ask if they still want the emails, and remove those who do not answer.
6. **Draft each email** in `marketing/email/drafts/<send id>.md`: `Subject:` (game name or the
   news first, under about 30 characters where possible, never over 60), the body, one link, then
   `Unsubscribe: {unsubscribe}` and `Address: {postal_address}`. Never claim a feature that is
   not in the current build. Never promise a date the team does not control.
7. **Check the drafts** (nothing is sent):

   ```bash
   python3 <skill>/scripts/check_email.py marketing/email/drafts/*.md
   ```

   It fails on no subject, a subject over `--max-subject` (default 60) characters, no
   unsubscribe text, and no postal address line or placeholder. It warns on Steam links without
   `utm_source` or `utm_medium=email`, more than one link target, an ALL CAPS subject or more
   than one "!", and a body over `--max-words` (default 400). Paste its summary into the calendar.
8. **Stop at the draft.** Ask the user to paste each email into their mail service, send a test
   to themselves, and schedule it. List the sender setup to confirm first: SPF, DKIM, DMARC, and
   one-click unsubscribe on the sending domain.

## Output

`marketing/email/calendar.md`:

```markdown
# Email calendar: <game>  (list: about 1,800, release 2027-04-15)

| Date | Send id | Type | Subject | Ask | Link utm_campaign |
|---|---|---|---|---|---|
| 2027-02-03 | give_art_1 | Give | Lighthouse Keepers wallpapers | None | - |
| 2027-02-17 | demo_live | Ask | The demo is out | Play the demo | demo_live |
| 2027-04-08 | launch_minus_7 | Ask | Out in 7 days | Wishlist | launch_minus_7 |

## Check
check_email.py: 14 draft(s), 0 failed, 1 warning(s) (2026-12-05)
```

## Measure

Each email has its own `utm_campaign` and `utm_medium=email`, so `marketing-retro` can count
Steam wishlists and purchases per send 4 days later, when Steam finalizes them. Compare sends
by clicks and by wishlists per 1,000 subscribers. Do not judge by opens: Apple Mail Privacy
Protection makes open rates run high. One public send for scale: a Mask of the Rose email had
a 26% open rate and a 2% click rate, and brought about 1,200 wishlists. One example, not a
target.

## Gotchas

- **Two asks in one email:** readers pick neither. One link, one action.
- **Selling in every email:** unsubscribes rise. Keep three gives for each ask.
- **Long silences:** a list that hears nothing for months forgets the game, and unsubscribes
  more when it finally hears. Keep the two-week floor.
- **Copying the Steam announcement:** the list wants something the store page does not have:
  the story, the art, the first look.
- **Emailing Steam wishlisters directly:** impossible. Steam gives developers counts, not
  addresses. Ask them to join the list instead.
- **Untagged links:** a send with no `utm_campaign` cannot be measured.
- **A launch email in a big sale week:** Steam may hold its own discount emails during big sales.
  The developer's own email still lands. Send it.
- **Players under 13:** in the US, COPPA needs parental consent before collecting their email.
  Ask the user if the game appeals to children.

## Version notes

- Steam wishlist emails (release, 20% or more over 8 hours, one per game every 2 weeks):
  Steamworks Wishlists documentation, read 2026-12-05.
- Cadence and benchmarks: see [references/sources.md](references/sources.md).

Last verified 2026-12-05.
