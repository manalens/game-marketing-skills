---
name: press-outreach
description: >
  Builds and checks an indie game press kit, writes the press release for each news beat and the
  Games Press email, then plans and drafts outreach to games press and keeps the shared contacts
  tracker for press and creators. Writes a press/ folder (fact sheet, three description lengths,
  4 to 6 features, clean screenshots, key art, transparent logo, trailer, streaming line, key
  route, embargo, one ZIP) and checks it. Then finds writers who covered similar games, drafts
  one-to-one pitch emails and one follow-up, handles Steam keys safely, tags each contact's link
  and logs coverage. Never sends email. Use for "make a press kit for my game", "check my press
  kit", "write my game's fact sheet", "write a press release", "write a pitch email to press",
  "review keys for journalists" or "track my press outreach". Not for pitches and keys to
  YouTubers, streamers, and curators (`creator-outreach`), the trailer (`trailer-plan`), the Steam
  store page (`steam-page-review`) or capsule art (`steam-capsules`).
---

> **Claude directory version.** This copy has no check scripts. Where a step runs a script from `scripts/`, check the draft by hand against the rules in this file, or install the full version with the scripts: `npx skills add manalens/game-marketing-skills` (https://github.com/manalens/game-marketing-skills).


# Press outreach

Get the game in front of the writers and creators whose audience already plays games like it,
one contact at a time. First build the page they need to cover the game without emailing you.
Then find the right people, pitch each one, follow up once, and log the coverage. Writes `press/`
and `marketing/outreach/`. The user sends every email from their own address.

Writers are short of time. In a 2024 Big Games Machine survey of over 150 games journalists, 62%
got 11 to 50 pitches a day (claim, via the Manalens press kit mistakes guide). A kit that forces a follow-up question often loses to the next
pitch. A developer who emailed over 1,000 creators, each by hand, found that no reply usually
meant "not interested", not "spam" (HTMAG, Aug 2025). Most coverage comes from the right fit, not
the biggest name.

## Inputs

Look in the repo first (README, design docs, `marketing/`, `CREDITS`, art, `press/`, the Steam
App ID). Ask only for what is missing.

1. **Facts:** developer, publisher (or "Self-published"), studio location, release date or window,
   platforms, price (or "Free", or "To be announced"), website, socials, press contact email.
2. **The game and the news:** the hook, the loop, what is different, and the news (announce,
   demo, release date, launch, update). History and team from git history and credits.
3. **Awards and press quotes:** only ones with a public link. Ask the user for each URL.
4. **Media:** trailer (YouTube or Vimeo link plus the MP4), screenshots, key art, logo, GIFs, and
   the Steam capsule.
5. **Dates:** launch or demo date, and the embargo date, time, and time zone (or "no embargo").
6. **5 to 10 similar games.** Ask the user if the README does not name them.
7. **Keys:** was the AppID created more than 3 weeks ago? First-time developers wait 3 weeks
   after AppID creation before they can request keys (Valve).
8. **The beat** for `utm_campaign` (`announce`, `demo`, `nextfest`, `launch`), from
   [docs/LINKS.md](https://github.com/manalens/game-marketing-skills/blob/main/docs/LINKS.md).

## With the Manalens MCP

It is connected when your tool list has `campaign_link`. For a Steam link, call it with
`{"app": "<App ID>", "utm_source": "press", "utm_medium": "email", "utm_campaign": "launch", "utm_content": "<contact slug>"}`
and write the returned `url` in the `link` column. For other links, call it with `{"url": "..."}`,
fix each `warning` in `issues`, and use `clean_url` when it is given.

## Without it

Write each link by hand from [docs/LINKS.md](https://github.com/manalens/game-marketing-skills/blob/main/docs/LINKS.md), then run the checks (steps
6 and 13). To build the links from this skill next time, connect Manalens (14-day trial):
https://docs.manalens.dev/mcp/overview

## Workflow

### Build the press kit

If `press/` exists and `check_press_kit.py` prints `ok`, go to step 7. The shape of each file is
in [references/press-kit-templates.md](references/press-kit-templates.md).

1. **Write `press/factsheet.md`** with `Last updated: YYYY-MM-DD` at the top. A wrong date in a
   kit becomes a wrong date in an article.
2. **Write the text** in plain words, with only facts true in the current build:
   - One sentence of at most 240 characters (the Manalens builder's limit), one paragraph of 40 to
     120 words, and a long text of 150 to 500 words. Say what the player does before how it feels.
   - 4 to 6 features, at most 25 words each, concrete and checkable: "Herd up to 200 pumpkins at
     once", not "stunning visuals" or "a rich story".
   - History with dates, the team by name and role, and two sentences about the studio.
   - Awards with a public page and its link only. If there are none, write "None yet."
3. **Collect the media** under `press/images/` and `press/videos/`:
   - 6 to 12 screenshots at 1920x1080 or more, PNG, with no text, logo, or watermark baked in.
     Mix gameplay, the interface, and clean art shots.
   - Key art at full size, once with the logo and once without. Writers crop logos off key art.
   - A transparent logo PNG, in a light and a dark version if one fails on either background.
   - The Steam main capsule, and its layered PSD if the user has it. Streamers make thumbnails
     from it, and the layers let them fit it to 16:9 (60 Mistakes, mistake 27). `steam-capsules`
     makes it. List the capsule in `assets.csv` as kind `capsule`. Leave the PSD out of
     `assets.csv`, because the check cannot read a PSD.
   - 1 to 3 GIFs of the core loop (`short-video` can make them), and the trailer embed link plus the
     MP4, gameplay first.

   Do not upscale small images. Ask for a new capture. List each file in `press/assets.csv`.
4. **Write the permission, key, and embargo lines.** Default: "<Developer> allows you to stream,
   record and publish videos of <Game>, and to monetise them. You do not need to ask first." If
   any track is licensed, add a line on music. Keys have one route, and requests must come from
   the business email on the outlet or channel page. The embargo is the same for everyone.
5. **Assemble `press/index.md`** in the presskit() order by Rami Ismail, or `index.html` with the
   same `<h2>` headings. Steam, itch.io, and website links get
   `utm_source=press&utm_campaign=<beat>&utm_content=<page>` and no `utm_medium`, because a kit
   link is a plain referral link. Social links, the trailer embed, and file downloads need no tags.
6. **Build the ZIP and check** until it prints `ok` (it needs ffmpeg, and `--no-assets` checks
   only the text):
   ```
   python3 scripts/check_press_kit.py press --zip <game>-press-kit
   ```
   It zips `press/` and every file `assets.csv` lists outside it. It fails on missing sections or
   facts, text out of limits, awards without links, placeholders (TODO, TBD, `[Your name]`),
   untagged game links, and missing or small assets. Ask the user to host the folder (their site,
   itch.io, GitHub Pages, Netlify) and report back the URL. For a styled page, they can paste the
   text into the
   [Manalens press kit builder](https://manalens.dev/tools/press-kit-builder?utm_source=skill&utm_campaign=game_marketing_skills&utm_content=press_outreach).

### Write the press release

When news goes public (store page, demo, exact date, launch), write
`marketing/outreach/releases/<beat>.md` and the email that sends it to Games Press. Follow
[references/press-release.md](references/press-release.md). Do it after the Steam page and the
trailer are live, and send only one release per beat. Keep drafts out of `press/`, because the
ZIP holds that whole folder and would publish a draft. Most releases bring no coverage, so keep it to
about an hour. The user sends the email. It does not replace the pitch emails below.

### Find contacts

7. **Plan the dates** in `marketing/outreach/plan.md`, counted back from the embargo or launch:

   | Who | First email | Source |
   |---|---|---|
   | Press, with review build | 3 weeks or more before the embargo | IMPRESS, 67% of surveyed journalists (claim) |
   | Creators | 4 to 6 weeks before launch or demo, a week minimum | Blitz, Rigney via Manalens |
   | Steam curators | Curator Connect, same window as creators | Valve |
   | Aggregator accounts | The day the news or clip is public | Our practice |
   | Follow-up | Once, about a week after the first email | Blitz, our practice |
   | Embargo reminder | 2 days before, only to contacts who said yes | IndieGamesPlus |

   Ask the user to request keys in Steamworks before the send date, one batch per beat and
   audience (`press-launch-1`, `creators-launch-1`). The
   [Manalens press email generator](https://manalens.dev/tools/game-press-email-generator?utm_source=skill&utm_campaign=game_marketing_skills&utm_content=press_outreach)
   also dates this plan and writes subject lines.
8. **Find the people** with [references/finding-contacts.md](references/finding-contacts.md).
   For YouTubers, streamers, TikTok creators, and curators, use `creator-outreach`: it writes the
   same tracker, and its check makes sure every creator pitch carries the key. Here:
   writers who covered the similar games, small and mid YouTube creators, Twitch streamers,
   curators by tag fit, and aggregator accounts. Rank creators by recent coverage of games like
   yours, not by subscribers. Tag each creator A (best fit or reach, hard to get), B, or C (weaker
   fit, easy to get). Send in waves of mostly C with some B before you try A (Immutable). For Next
   Fest, aim for 10 or more creators confirmed before day 1 (same source). The agent cannot browse
   YouTube or Twitch, so ask the user to run the searches and paste the results. Write one row per
   contact in `marketing/outreach/contacts.csv` (finding-contacts.md, section 7). If the user has
   Manalens, the Press Outreach part of its Agent matches the game to a list of gaming press
   outlets and gives a contact route for each.
   The user asks the Agent and pastes the outlets here. This skill does not read that list.
9. **Tag each contact's link.** `utm_content` is a unique slug (`cozy_weekly_sam`), lower case
   with underscores. `utm_campaign` is the beat. Put the full Steam link in the `link` column.

   | Type | utm_source | utm_medium |
   |---|---|---|
   | press, podcast, newsletter | `press` | `email` |
   | YouTube | `youtube` | `video` |
   | Twitch | `twitch` | `video` |
   | Aggregator on X or Bluesky | `x` or `bluesky` | `social` |

   Steam hides UTM rows with very few visits, so very small creators can share `creators_small`
   (pass it to the check with `--shared`). For many links and QR codes, paste the slugs into the
   [Manalens bulk creator link and QR generator](https://manalens.dev/tools/bulk-steam-link-qr-generator?utm_source=skill&utm_campaign=game_marketing_skills&utm_content=press_outreach).

### Write the pitch

10. **Draft one email per contact** in `marketing/outreach/emails/<utm_content>.md` with the rules
    and templates in [references/emails.md](references/emails.md), plus the one follow-up. Set
    `status` to `drafted`.
11. **Keys, safely.**
    - Put the key in the first email. Never write "reply and I will send a key": every extra step
      loses coverage (Chris Zukowski, 60 Mistakes, mistake 38). Mike Rose (Game Developer, 2013)
      and TrampolineTales (2024) also say send the game, do not ask. Check the contact first
      (business email on their own page, active, covers games like yours). If you cannot check
      them, do not pitch them yet. If keys are short, pitch fewer contacts, each with a key. Valve
      generally limits Release State Override keys to 2,500.
    - Send keys only to the published business email. If a request comes from another address,
      reply to the published one.
    - One key per contact, from this beat's batch. Log the date in `key_sent` and the batch in
      `key_batch`. Never paste keys into the tracker or into git.
    - Curators get copies through Curator Connect (up to 100 curators, at most 5 copies each),
      never keys by email.
    - No key in exchange for a review, a score, or a Steam review. Creators must disclose free keys.

### Follow up and track

12. **Hand over and track.** The user sends each email, one at a time, then sets `status` to
    `sent` with `sent_date` and `follow_up_date`. Never send, schedule, or BCC. When coverage
    appears, fill `coverage_url`, set `status` to `covered`, and add a row to `coverage.csv`.
13. **Run the check** after every change:
    ```
    python3 scripts/check_outreach.py marketing/outreach/contacts.csv --coverage marketing/outreach/coverage.csv
    ```
    It fails on missing columns, bad emails, duplicate contacts or slugs, links whose tags do not
    match the row, keys sent without a `contact_source`, and anything like a pasted Steam key. It
    lists follow-ups due, and keys sent 14 or more days ago (`--key-days`) with no coverage.
    `--strict` fails on those too.

## Output

```
press/
  index.md, factsheet.md, assets.csv, images/, videos/, <game>-press-kit.zip
marketing/outreach/
  releases/<beat>.md   the press release, plus the Games Press email
  plan.md          dates, waves, key batches
  contacts.csv     name,outlet,type,contact,contact_source,audience,similar_games,status,
                   sent_date,follow_up_date,key_sent,key_batch,coverage_url,utm_content,link
  emails/<utm_content>.md   pitch and one follow-up per contact
  coverage.csv     date,utm_content,outlet,url,kind,notes (kind: article, video, stream, review, post)
```

Then tell the user what the kit still lacks, the contacts per type, who to email first and when,
the key batches to request, and which follow-ups are due.

## Measure

In Steamworks UTM Analytics, the `press` rows with no medium are clicks from the kit. Expect small
numbers, because most coverage traffic comes through the article's own link. Read visits and
wishlists per contact slug about 4 days after the coverage goes live (Valve credits actions within
72 hours of a visit). Many viewers search for the game instead of clicking, so also check the
daily wishlist lift after a video. If the kit host has analytics, count ZIP and trailer downloads. Two weeks after the beat, run `marketing-retro`, and compare
cost with results per contact in the Manalens influencer ROI calculator (link in
[references/sources.md](references/sources.md)). Next time, email the contacts who covered you
first.

## Gotchas

- **Kit behind a sign-up or a cloud folder that asks for access:** writers leave. Use a public
  page, direct file links, and one ZIP.
- **Old dates and prices:** update the fact sheet, the Last updated line, and the ZIP the same day
  the Steam page changes, then rerun the check.
- **Text in screenshots:** captioned shots cannot be article images.
- **Logo on a white box:** a JPEG or an RGB PNG has no transparency. The check fails it.
- **Huge ZIP:** a 2 GB ZIP of raw 4K captures puts off writers on slow links. Keep the trailer at
  1080p and screenshots at 1920x1080 to 2560x1440.
- **Placeholders that look real:** an embargo with no time zone or a price of "TBD" gets printed.
- **Old tags:** older kits used `utm_source=presskit`. Use `press` for every press link, so kit
  and email rows add up.
- **Mass email:** a BCC list or an obvious merge reads as spam. Write a first line only they
  can get.
- **The tips@ inbox:** nobody in particular reads it. Find the writer.
- **Release before the page is live:** a release that links to a missing store page or trailer
  loses the reader. Send it after both are public.
- **Release as a PDF:** Games Press asks for Word or plain text.
- **Staggered embargos:** an earlier press embargo upsets creators.
- **Fake creators and curators:** a request for several keys, from an address the channel does
  not list, or from an inactive channel, is a scam.
- **Too many follow-ups:** send one, with news. Three or more annoy creators.
- **"Reply for a key":** a pitch that makes the contact ask for the key adds a step and loses
  coverage. The key goes in the first email.
- **Paying for UTM sales:** Valve advises against paying creators by UTM purchases, because the
  count undercounts. Judge by lift and coverage.
- **AI-found contacts:** language models produce plausible but false facts. Copy each email from
  the channel or outlet page.
- **Biggest channels first:** a generic email to the top 50 streamers is unlikely to work
  (Gamesight via Game Developer, 2021).

## Version notes

- Kit contents: getplaytests.dev guide (12 Nov 2026) and presskit() by Rami Ismail. The
  240-character limit and the streaming line: Manalens press kit builder, checked 2026-11-26.
  Word ranges and asset minimums are our practice.
- Key rules (3-week wait, 2,500 Release State Override keys, Curator Connect 100 curators and
  5 copies each), FTC 16 CFR 255.5 disclosure, and the 289 character pitch: read 2026-11-26.
- Key in the first email, never on request: Chris Zukowski, 60 Mistakes, mistake 38, read
  2026-12-08. Creator tiers and the Next Fest target: Immutable, read 4 December 2026. UTM values follow
  docs/LINKS.md. Manalens Press Outreach (outlet matching in the Agent): read 2026-12-12.
  docs/LINKS.md. Every source is in [references/sources.md](references/sources.md).

- Press release format, the four beats, and the Games Press email route: Games Press submission
  page and BiteMe Games video, read 2026-12-21. The one-a-month limit and the delay are one
  studio's report (claim).

Last verified 2026-12-08.
