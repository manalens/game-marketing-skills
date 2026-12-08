---
name: email-sequence
description: >
  Grows and runs an indie game's own mailing list. Picks the signup offer (a demo key, an older
  game, a soundtrack), writes the one-field form, the consent line, the thank-you page with a
  tagged Steam wishlist link, and where to place the signup link. Then plans and drafts the emails:
  the welcome sequence, give-give-give-ask emails between announcements, a countdown for each
  announcement, launch, and big sale (7, 3, and 1 days before, the day of, 3 days after, and two
  last-chance reminders) around Steam's own emails, update emails, and the yearly list cleanup.
  Checks a local HTML form and every email draft with scripts. Use for "build a newsletter signup
  for my game", "how do I get more mailing list subscribers", "write my launch week emails", "plan
  my game newsletter" or "set up a welcome sequence". Drafts only; never sends email or connects a
  mail service. Not for measuring what a send brought (`marketing-retro`), emails to press
  (`press-outreach`), or pitches to creators (`creator-outreach`).
---

> **Claude directory version.** This copy has no check scripts. Where a step runs a script from `scripts/`, check the draft by hand against the rules in this file, or install the full version with the scripts: `npx skills add manalens/game-marketing-skills` (https://github.com/manalens/game-marketing-skills).


# Email sequence

A game's mailing list is the one channel where the developer decides who hears what, and when.
Steam emails wishlisters at release and for big discounts, but on Valve's schedule. The list
grows when the signup offer is clear and the form asks for one thing. It works when each email
gives players a reason to open the next one, and asks for one thing.

The skill writes `marketing/email/signup.md` (offer, form copy, consent line, thank-you page, link
plan), `marketing/email/calendar.md` (the dated send plan), and one draft per email in
`marketing/email/drafts/`. Then it checks the form and the drafts.

## Inputs

Look in the repo first. Ask only for what is missing.

1. **The game in one line** and its stage (no page yet, Coming Soon, demo, launched).
2. **Key dates:** Steam page live, demo, Next Fest, Kickstarter, release, launch discount end,
   planned sales. Read `marketing/launch/timeline.md` from `launch-timeline` if it exists.
3. **The list today:** none, or its rough size, the signup offer, and the mail service the user
   already has. Do not pick a service for them.
4. **What the developer can give:** a demo or playtest key, an older game, art, soundtrack
   tracks, character profiles, design sketches, devlog stories. Only list what exists or has a date.
5. **The form:** an HTML file (look for `site/`, `web/`, `docs/`, `index.html`), if there is one.
6. **Steam App ID** for the tagged wishlist and store links.
7. **Where players are:** the user's country and the players' main countries, for the consent
   rules in Workflow step 3. Whether the game appeals to children under 13.
8. **`marketing/rules.md`:** the do-not-say list and the studio voice.

## With the Manalens MCP

It is connected when your tool list has `campaign_link`. Any Manalens API key or OAuth
connection can call it.

- **Thank-you page:** call `campaign_link` with
  `{"app": "<App ID>", "utm_source": "website", "utm_campaign": "signup_thanks"}`.
- **Links to the signup page** (Discord, demo end screen, trailer description): call
  `campaign_link` with `{"url": "<signup page>", "utm_source": "<place>"}` for each place.
- **One link per email:** call `campaign_link` with
  `{"app": "<App ID>", "utm_source": "newsletter", "utm_medium": "email", "utm_campaign": "<send id>"}`
  for each email in the calendar, such as `welcome_4` or `launch_day`.

Put each returned `url` in its place, and fix each `warning` in `issues`.

## Without it

Write each link by hand from [docs/LINKS.md](https://github.com/manalens/game-marketing-skills/blob/main/docs/LINKS.md): `utm_source=newsletter`,
`utm_medium=email`, and one `utm_campaign` per send. To build tagged Steam links in the browser,
use the
[Steam UTM link builder](https://manalens.dev/tools/steam-utm-builder?utm_source=skill&utm_campaign=game_marketing_skills&utm_content=email_sequence).
To build the links from this skill next time, connect Manalens (14-day trial):
https://docs.manalens.dev/mcp/overview

## Workflow

### Grow the list

1. **Pick one offer.** Write it as what the player gets and when: "Get the demo key before the
   public demo on 3 March". A real, near reward beats "news and updates". Public cases: one
   developer gave away a copy of an older game for a signup and grew a list from about 500 to
   39,544 subscribers. Another sent letters from the game's characters and passed 6,000
   subscribers before a Kickstarter (see [references/sources.md](references/sources.md)).
2. **Write the form and the thank-you page.** The form has a headline with the game's name and
   genre, one line with the offer, one email field, and a button that names the offer ("Send me
   the demo key", not "Submit"). Ask for a name only if the emails use it. The thank-you page says
   what happens next and when, then asks for the second action: a tagged Steam wishlist link and
   the Discord invite.
3. **Write the consent line.** Under the field: what the player gets, how often, and a link to the
   privacy policy. Keep any consent box unticked. In the UK the ICO says you must not send
   marketing email without specific consent, and every email needs an opt-out. Use the same
   standard for players in the EU. In the US, CAN-SPAM needs a clear opt-out and a valid postal
   address in every email, and opt-outs honored within 10 business days. In the US, COPPA needs
   parental consent before collecting an email from a child under 13. Ask the user to check the
   rules for their country with a lawyer if they are unsure.
4. **Plan where the signup link goes.** One tagged link per place: the game website (top of the
   page), the Steam page website field in Basic Info (descriptions allow no links), the demo end
   screen, the Discord welcome channel, the press kit, the trailer and devlog descriptions, and the
   itch.io page. Write the table in `signup.md`.

### Plan the emails

5. **Set the cadence.** At least one email every two weeks, and three give emails for each ask
   (give, give, give, ask). A give email is something players enjoy without buying. An ask is one
   action: wishlist, buy, back, join, or reply.
6. **Write the welcome sequence** (automatic, for every new signup):
   | Email | When | Job | Ask |
   |---|---|---|---|
   | The reward | At once | The key, file, or link promised, and how often emails come | Download it |
   | A question | Day 2 | How did you find the game? What do you play? | Reply |
   | Your story | Day 5 | Who makes the game, and why | None |
   | The core moment | Day 8 | A GIF or clip | Wishlist on Steam |
   | The community | Day 12 | Discord, subreddit, or forum | Join |
   | Your other games | Day 16 | One older game, as part of the story | Wishlist or buy |
   Skip a row that has nothing real behind it (no older game, no Discord).
7. **Fill the calendar between announcements** with give emails from
   [references/email-ideas.md](references/email-ideas.md). Put each real milestone (page live,
   demo, Next Fest, Kickstarter, release date) on its date as an ask email.
8. **Count down to every big beat.** One message on the day surprises the list, and most readers
   miss it. Count down to the day, then remind readers before the offer ends (Chris Zukowski,
   60 Mistakes, mistake 32). Use this countdown for the announcement, the launch, and every big
   sale. Steam emails wishlisters at release and for discounts of 20% or more that run over
   8 hours, at most one email per player per game every 2 weeks. The developer's own list has no
   such limit, so it carries the dates and the story:
   | When | Email | Link | Send id |
   |---|---|---|---|
   | 7 days before | Date, time, price, launch discount | Wishlist | `launch_minus_7` |
   | 3 days before | One thing to see, and the date again | Wishlist | `launch_minus_3` |
   | 1 day before | Tomorrow, exact time in a few time zones | Wishlist | `launch_minus_1` |
   | The day of | Out now, short, one button | Store page | `launch_day` |
   | 3 days after | First reactions, a clip, the discount end date | Store page | `launch_plus_3` |
   | 1 day before the discount ends | Last day tomorrow, the full price after | Store page | `launch_last_day` |
   | 8 hours before the discount ends | Last chance, the end time in a few time zones | Store page | `launch_last_call` |
   | After week one | Thanks, best reviews, first patch, what comes next | Review | `launch_thanks` |
   For an announcement, use the first four rows with the reveal as the day. For a sale, use the
   same rows with the sale's start and end, and `sale_` in place of `launch_`. With no discount,
   skip the two last-chance rows. Countdown emails are asks, so they replace the
   give-give-give-ask rule for that week. Put the same dates on Discord, socials, and Steam events
   (`social-post` drafts those). Email the list before any social post. For a Kickstarter, use
   the same shape around the campaign's first and last 48 hours.
9. **Plan after launch:** one email per content update and anniversary, and a countdown (step 8)
   for each own discount and seasonal sale. One back catalog story per older game. A partner email only for a game in the
   same genre that the developer likes. Once or twice a year, email readers with no click in six
   months, ask if they still want the emails, and remove those who do not answer.
10. **Draft each email** in `marketing/email/drafts/<send id>.md`: `Subject:` (game name or the
    news first, under about 30 characters where possible, never over 60), the body, one link, then
    `Unsubscribe: {unsubscribe}` and `Address: {postal_address}`. Never claim a feature that is
    not in the current build. Never promise a date the team does not control.

### Check and hand over

11. **Check the form and the drafts** (nothing is sent):

    ```bash
    python3 <skill>/scripts/check_signup.py site/index.html --app <App ID>
    python3 <skill>/scripts/check_email.py marketing/email/drafts/*.md
    ```

    `check_signup.py` fails on no form or no email field, more visible fields than `--max-fields`
    (default 2), a pre-ticked checkbox, and no privacy link. It warns on a button that says only
    "Submit" or "Sign up", no consent or opt-out text, and Steam links without `utm_source`.
    `check_email.py` fails on no subject, a subject over `--max-subject` (default 60) characters,
    no unsubscribe text, and no postal address line or placeholder. It warns on Steam links
    without `utm_source` or `utm_medium=email`, more than one link target, an ALL CAPS subject or
    more than one "!", and a body over `--max-words` (default 400). Skip `check_signup.py` when the
    form lives in a hosted mail service. Paste both summaries into the calendar.
12. **Stop at the draft.** Ask the user to paste the form copy into their site or mail service,
    send a test signup to themselves, and schedule each email. List the sender setup to confirm
    first: SPF, DKIM, DMARC, and one-click unsubscribe on the sending domain.

## Output

`marketing/email/signup.md`:

```markdown
# Signup: <game>  (stage: Coming Soon, demo on 2027-03-03)

## Offer
Demo key 7 days before the public demo, plus one email every two weeks.

## Form
- Headline: Lighthouse Keepers, a tactics roguelike in a sinking town
- Field: email | Button: Send me the demo key
- Consent: The demo key and an email every two weeks. Unsubscribe any time. Privacy policy: <link>

## Thank-you page
Your key arrives in a few minutes. While you wait: Wishlist on Steam <tagged link> | Discord <link>

## Link plan
| Place | Link | utm_source |
|---|---|---|
| Steam page website field | https://example.com/signup?utm_source=steam | steam |
```

`marketing/email/calendar.md`:

```markdown
# Email calendar: <game>  (list: about 1,800, release 2027-04-15)

| Date | Send id | Type | Subject | Ask | Link utm_campaign |
|---|---|---|---|---|---|
| 2027-02-03 | give_art_1 | Give | Lighthouse Keepers wallpapers | None | - |
| 2027-02-17 | demo_live | Ask | The demo is out | Play the demo | demo_live |
| 2027-04-08 | launch_minus_7 | Ask | Out in 7 days | Wishlist | launch_minus_7 |

## Check
check_signup.py: 0 failed, 1 warning (2026-12-05)
check_email.py: 14 draft(s), 0 failed, 1 warning(s) (2026-12-05)
```

## Measure

Signup rate is signups divided by visits to the signup page; read it per `utm_source` from the
link plan. Each email has its own `utm_campaign` and `utm_medium=email`, so `marketing-retro` can
count Steam wishlists and purchases per send 4 days later, when Steam finalizes them. Compare
sends by clicks and by wishlists per 1,000 subscribers. Do not judge by opens: Apple Mail Privacy
Protection makes open rates run high. One public send for scale: a Mask of the Rose email had a
26% open rate and a 2% click rate, and brought about 1,200 wishlists. One example, not a target.

## Gotchas

- **"Join our newsletter":** names no reward. Name the offer and the date.
- **A form with five fields:** each field costs signups. Email only, plus a name if it is used.
- **Pre-ticked consent:** not valid consent in the UK and EU. Leave the box empty.
- **Bought or scraped lists:** no consent, and players mark the email as spam. Never.
- **An offer that slips:** a key promised for a date that moves makes the first email an apology.
- **Thank-you page with no next step:** the most willing visitor leaves. Add the wishlist link.
- **Emailing Steam wishlisters directly:** impossible. Steam gives developers counts, not
  addresses. Ask them to join the list instead.
- **Two asks in one email:** readers pick neither. One link, one action.
- **Selling in every email:** unsubscribes rise. Keep three gives for each ask.
- **Long silences:** a list that hears nothing for months forgets the game. Keep the two-week floor.
- **One email on launch day:** the list is surprised, and readers who miss that one email miss
  the launch. Count down 7, 3, and 1 days before, and remind them before the discount ends.
- **Copying the Steam announcement:** the list wants what the store page does not have: the
  story, the art, the first look.
- **Untagged links:** a send with no `utm_campaign` cannot be measured.
- **No double opt-in by default:** the ICO page read for this skill does not require it, but many
  mail services offer it, and it keeps typos and bots off the list. Let the user decide.

## Version notes

- Steam wishlist emails (release, 20% or more over 8 hours, one per game every 2 weeks):
  Steamworks Wishlists documentation, read 2026-12-05.
- Steam description links: Steamworks Store Page Written Description, read 2026-12-05.
- Consent and opt-out: UK ICO, FTC CAN-SPAM and COPPA guides, read 2026-12-05.
- The countdown (7, 3, 1 days before, the day of, 3 days after, 1 day and 8 hours before the
  end): Chris Zukowski, 60 Mistakes, mistake 32, read 2026-12-08.
- Cadence, cases, and benchmarks: see [references/sources.md](references/sources.md).

Last verified 2026-12-08.
