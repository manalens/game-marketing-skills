---
name: signup-form
description: >
  Drafts and checks the email signup for an indie game: the offer (a demo, a playtest key, an old
  game, a devlog), the form with one field, the button, the consent line, the thank-you page with
  a tagged Steam wishlist link, the welcome email, and where to place the signup link (website,
  Steam page website field, demo end screen, Discord, trailer description). Checks a local HTML
  form with a script for field count, a pre-ticked box, a privacy link, and an untagged Steam
  link. Use for "build a newsletter signup for my game", "how do I get more mailing list
  subscribers", "review my email signup page" or "what should my welcome email say". Drafts only;
  never sends email or connects a mail service. Not for measuring what a newsletter send brought
  (`marketing-retro`) or press emails (`press-outreach`).
---

> **Claude directory version.** This copy has no check scripts. Where a step runs a script from `scripts/`, check the draft by hand against the rules in this file, or install the full version with the scripts: `npx skills add manalens/game-marketing-skills` (https://github.com/manalens/game-marketing-skills).


# Signup form

An email list is the one channel the developer owns. Steam emails wishlisters at launch and at
big discounts, but only Steam decides when. A list lets the developer write to players for a
demo, a playtest, a Kickstarter or a launch. The list grows when the offer is clear and the form
asks for one thing.

The skill writes `marketing/signup/signup.md` (offer, form copy, consent line, thank-you page,
welcome email, link plan) and checks the HTML form if one exists.

## Inputs

Look in the repo first. Ask only for what is missing.

1. **The game in one line** and its stage (no page yet, Coming Soon, demo, Early Access).
2. **What the developer can give:** a demo, a playtest or beta key, an older game, wallpapers,
   a devlog, a vote on a feature. Only offer what exists or has a date.
3. **The form:** an HTML file (look for `site/`, `web/`, `docs/`, `index.html`) or the mail
   service the user already has. Do not pick a service for them.
4. **Steam App ID** for the wishlist link on the thank-you page.
5. **Where players are:** the user's country and the players' main countries, for the consent
   rules in Workflow step 4.
6. **`marketing/rules.md`:** the do-not-say list.

## With the Manalens MCP

It is connected when your tool list has `campaign_link`. Any Manalens API key or OAuth
connection can call it.

- **Thank-you page wishlist link:** call `campaign_link` with
  `{"app": "<App ID>", "utm_source": "website", "utm_campaign": "signup_thanks"}`. Put the
  returned `url` on the thank-you page and in the welcome email (with `utm_source=newsletter`,
  `utm_medium=email`).
- **Links to the signup page** (Discord, demo end screen, trailer description): call
  `campaign_link` with `{"url": "<signup page>", "utm_source": "<place>"}` for each place. Fix
  each `warning` in `issues`.

## Without it

Write each link by hand from [docs/LINKS.md](https://github.com/manalens/game-marketing-skills/blob/main/docs/LINKS.md), then run the check script
(Workflow step 7). To build tagged Steam links in the browser, use the
[Steam UTM link builder](https://manalens.dev/tools/steam-utm-builder?utm_source=skill&utm_campaign=game_marketing_skills&utm_content=signup_form).
To build the links from this skill next time, connect Manalens (14-day trial):
https://docs.manalens.dev/mcp/overview

## Workflow

1. **Pick one offer.** Write it as what the player gets and when: "Get the demo key before the
   public demo on 3 March". A real, near reward beats "news and updates". Public cases:
   one developer gave away a copy of an older game for a signup and grew a list from about 500
   to 39,544 subscribers; another sent letters from the game's characters and passed 6,000
   subscribers before a Kickstarter (see [references/sources.md](references/sources.md)).
2. **Write the form copy.** A headline with the game's name and genre, one line with the offer,
   one email field, and a button that names the offer ("Send me the demo key", not "Submit").
   Ask for a name only if the emails will use it. Every extra field is a reason to leave.
3. **Write the thank-you page.** Confirm what happens next and when. Then ask for the second
   action: a tagged Steam wishlist link and the Discord invite. The player is most willing right
   after signing up.
4. **Write the consent line and the rules.** Under the field: what the player will get, how often,
   and a link to the privacy policy. Keep any consent box unticked. In the UK the ICO says you
   must not send marketing email without specific consent, and every email needs an opt-out.
   Use the same standard for players in the EU. In the US, CAN-SPAM needs a clear opt-out and a
   valid postal address in every email, and opt-outs honored within 10 business days. Ask the
   user to check the rules for their country with a lawyer if they are unsure.
5. **Write the welcome email.** Send the offer at once (key, link or file), say how often the
   next emails come, add the tagged wishlist link, the unsubscribe link and the postal address.
   One ask per email.
6. **Plan where the link goes.** One tagged link per place: the game website (top of the page),
   the Steam page website field in Basic Info (descriptions allow no links), the demo end screen,
   the Discord welcome channel, the press kit, the trailer and devlog descriptions, the itch.io
   page. Write the table in the output.
7. **Check the form** (draft only, nothing is sent):

   ```bash
   python3 <skill>/scripts/check_signup.py site/index.html --app <App ID>
   ```

   It fails on no form or no email field, more visible fields than `--max-fields` (default 2),
   a pre-ticked checkbox, and no privacy link. It warns on a button that says only "Submit" or
   "Sign up", no consent or opt-out text, and Steam links without `utm_source`. Paste its summary
   into the output.
8. **Stop at the draft.** Ask the user to paste the copy into their site or mail service, send
   a test signup to themselves, and report back.

## Output

`marketing/signup/signup.md`:

```markdown
# Signup: <game>  (stage: Coming Soon, demo on 2027-03-03)

## Offer
Demo key 7 days before the public demo, plus one devlog a month.

## Form
- Headline: Lighthouse Keepers, a tactics roguelike in a sinking town
- Line: Get the demo key a week before everyone else.
- Field: email
- Button: Send me the demo key
- Consent: One email a month and the demo key. Unsubscribe any time. Privacy policy: <link>

## Thank-you page
Your key arrives in a few minutes. While you wait: Wishlist on Steam <tagged link> | Discord <link>

## Welcome email
Subject: Your Lighthouse Keepers demo key ...

## Link plan
| Place | Link | utm_source |
|---|---|---|
| Steam page website field | https://example.com/signup?utm_source=steam | steam |

## Check
check_signup.py: 0 failed, 1 warning (2026-12-05)
```

## Measure

Signup rate is signups divided by visits to the page; read it per `utm_source` from the link
plan. Each email links to Steam with `utm_source=newsletter` and `utm_medium=email`, so
`marketing-retro` can count wishlists per send. One public send: a Mask of the Rose email had a
26% open rate, a 2% click rate, and brought about 1,200 wishlists. Use it as one example, not a
target. Compare sends by wishlists per 1,000 subscribers, not by opens.

## Gotchas

- **"Join our newsletter":** names no reward. Name the offer and the date.
- **A form with five fields:** each field costs signups. Email only, plus name if it is used.
- **Pre-ticked consent:** not valid consent in the UK and EU. Leave the box empty.
- **Bought or scraped lists:** no consent, and players mark the email as spam. Never.
- **An offer that slips:** a key promised for a date that moves makes the first email an
  apology. Promise what exists, or a date the team controls.
- **Links in the Steam description:** Valve allows none. Use the website field in Basic Info.
- **Thank-you page with no next step:** the most willing visitor leaves. Add the wishlist link.
- **No double opt-in by default:** the ICO page read for this skill does not require it, but
  many mail services offer it, and it keeps typos and bots off the list. Let the user decide.

## Version notes

- Consent and opt-out: UK ICO electronic mail marketing guidance, read 2026-12-05. CAN-SPAM:
  FTC compliance guide, read 2026-12-05.
- Steam description links: Steamworks Store Page Written Description, read 2026-12-05.
- Cases: see [references/sources.md](references/sources.md).

Last verified 2026-12-05.
