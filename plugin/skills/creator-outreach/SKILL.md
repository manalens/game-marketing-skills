---
name: creator-outreach
description: >
  Plans and drafts outreach to game creators: YouTubers, Twitch streamers, TikTok creators, Steam
  curators, and aggregator accounts. Finds channels across 5 to 10 similar games, compares coverage and watch hours, scores
  each creator on fit, median views, and contact, sorts them into A, B, and C tiers, and dates
  the waves for an announcement, demo, Next Fest, or launch. Drafts one short pitch per creator
  with the Steam key already in it, so nobody has to reply to ask for one, plus the follow-up,
  countdown, thank you, and paid sponsorship emails. Prices paid deals, writes the brief and
  disclosure, and tags one link per creator. Checks the list and every draft with scripts. Never
  sends email. Use for "find YouTubers for my game", "pitch my game to streamers", "send keys to
  creators", "write a creator email", "should I pay this streamer", or "plan creator outreach
  for Next Fest". Not for the press kit or emails to journalists (`press-outreach`), or posts on
  your own channels (`social-post`).
---

> **Claude directory version.** This copy has no check scripts. Where a step runs a script from `scripts/`, check the draft by hand against the rules in this file, or install the full version with the scripts: `npx skills add manalens/game-marketing-skills` (https://github.com/manalens/game-marketing-skills).


# Creator outreach

Put the game in the hands of creators whose viewers already play games like it. Three rules carry
this skill:

1. **Fit beats size.** The share of a creator's audience that watches games like yours matters
   most, and a generic email to the top 50 streamers is unlikely to work (Adam Lieb, Gamesight).
2. **The key goes in the first email.** A pitch that says "Reply and I will send a key" adds a
   step, and every added step loses creators (Chris Zukowski, 60 Mistakes, mistake 38).
3. **A few creators make the result.** One or two videos usually move the wishlist count, and
   most pitches bring nothing. Hydroneer's developer sent about 30 emails, and two creators took
   it from about 1,000 to about 60,000 wishlists (GameDiscoverCo, 2022).

Writes `marketing/outreach/creators/` and rows in `marketing/outreach/contacts.csv`, the tracker
`press-outreach` also uses. The user sends every message from their own address.

## Inputs

Look in the repo first (README, `marketing/`, `press/`, `launch/timeline.md`, the Steam App ID).
Ask only for what is missing.

1. **The game:** genre, the hook in one sentence, and one 5 to 10 second GIF of the core moment.
2. **The beat and its date:** announcement, demo, Next Fest, launch, or update, and the embargo
   date, time, and time zone (or "no embargo"). The beat is the `utm_campaign` from
   [docs/LINKS.md](https://github.com/manalens/game-marketing-skills/blob/main/docs/LINKS.md).
3. **5 to 10 similar games.** Suggest a shortlist from Steam tags and the core loop. Ask which games to add or remove.
4. **Keys:** how many the user can give creators for this beat. First-time developers wait
   3 weeks after the AppID is created before they can request keys (Valve).
5. **Budget:** none (free keys only) or an amount for paid deals.
6. **Press kit URL**, if `press-outreach` made one, and which music is safe to stream.

## With the Manalens MCP

It is connected when your tool list has `campaign_link`. For each creator, call it with
`{"app": "<App ID>", "utm_source": "youtube", "utm_medium": "video", "utm_campaign": "<beat>", "utm_content": "<creator slug>"}`
(`twitch` or `tiktok` as the source for those platforms) and write the returned `url` in the
`link` column.

## Without it

Write each link by hand from [docs/LINKS.md](https://github.com/manalens/game-marketing-skills/blob/main/docs/LINKS.md). The
[Manalens bulk creator link and QR generator](https://manalens.dev/tools/bulk-steam-link-qr-generator?utm_source=skill&utm_campaign=game_marketing_skills&utm_content=creator_outreach)
makes many links at once. To build the links from this skill next time, connect Manalens
(14-day trial).

## Workflow

### Build the list

1. **Find creators who played games like yours** with
   [references/finding-creators.md](references/finding-creators.md): YouTube, Twitch, TikTok,
   Steam Curator Connect, and people close to home. Use available search tools or ask for
   exports. Record the game, channel ID, date, source link and evidence of play. Separate
   roundups from gameplay. Never invent a channel or an address.
   On the [Manalens Creators page](https://docs.manalens.dev/features/creators), pick Steam
   suggestions or type names. Use Suggest similar games for the project or a selected Steam
   game. Review the titles and click Find creators. Start with Any selected game and try a
   minimum of 2 matches. Inspect titles and dates, verify contact in Creator profiler and
   add selected creators to a campaign. The database needs no key. Direct YouTube searches
   use the studio’s quota and require a deliberate choice. Never turn them on automatically.
   The studio does this in the app. The Agent cannot read scan rows or email addresses.
   Compare watch hours only from permitted exports or independent observations. Keep
   estimated video hours separate from reported stream hours.
2. **Write `marketing/outreach/creators/list.csv`** with one row per creator: similar games
   covered, uploads in 30 days, size, the median views of the last 10 videos, views on a similar
   game, language, contact route, `utm_content`, and status. Use only published business contacts verified from the channel or its linked profiles. Drop anyone who asked you for keys first: unsolicited key requests
   are almost always resellers, and a real top creator buys the game (60 Mistakes, mistake 37).
3. **Score and rank it:**
   ```
   python3 scripts/score_creators.py marketing/outreach/creators/list.csv
   ```
   It scores each creator 0 to 10, sorts them into tiers by size (C small, B mid, A large),
   cuts them into weekly waves, and lists who to drop. Aim for 50 to 100 creators who pass, about
   half of them mid-size.

### Plan the waves

4. **Date the waves** in `marketing/outreach/creators/plan.md`, counted back from the beat:

   | Beat | First email | What to send |
   |---|---|---|
   | Announcement | 1 to 2 weeks before, trailer under embargo | Trailer, store link, press kit |
   | Demo | 2 to 4 weeks before the demo goes live | Demo date and length. No key once it is public |
   | Next Fest | Before Press Preview, 11 days before the fest | The public demo (submitted 5 weeks before) |
   | Launch | 4 to 6 weeks before, a week at minimum | Key and the embargo time |
   | Update | 1 to 2 weeks before | Patch notes, a key for creators who played before |

   Inside each beat, send wave 1 to tier C, wave 2 about a week later to tier B and to C
   creators who covered you, and wave 3 to tier A, with the C and B videos as proof (Immutable).
   Send 10 to 20 a week. Start months before the beat where you can: coverage cascades, and one
   creator's video brings others (Chris Zukowski, 2025). Re-pitch silent creators after a demo
   patch, with the news. For Next Fest, aim for 10 or more creators confirmed before day 1
   (Immutable). Put the countdown dates in the plan too: 7, 3, and 1 days before, and the day
   of, for creators who said yes. Ask the user to request keys in Steamworks before wave 1, one
   batch per beat (`creators-launch-1`), and to use the same embargo time for press and creators.

### Write the pitches

5. **Draft one message per creator** in `marketing/outreach/creators/<utm_content>.md` with the
   shapes in [references/pitches.md](references/pitches.md). The first email has:
   - A first line only this creator can get: the similar game they played, and when. The user
     writes it from a video they watched.
   - The game in one or two sentences: what the player does, then the hook.
   - The status and the embargo.
   - `Steam key: <key>` on its own line. Never paste a real key into a draft or into git.
   - The streaming line: they can stream, record, and monetize, and which music is safe.
   - One line asking them to mention that the key was free.
   - Their tagged Steam link, and the press kit link.

   Keep the body short: one cold email that worked was 289 characters (Ryan K. Rigney, Push to
   Talk, 2025). Never write "reply and I will send a key". If keys are short, pitch fewer
   creators, each with a key. "Steam key inside" goes in the subject only when the key is inside.
6. **Route by type and channel:**
   - YouTube and TikTok: email to the business address on the channel page.
   - Twitch: the email in the About panels, or a Whisper from the user's account, with the key.
   - A DM only when there is no business email and the DMs are open. TikTok allows one message
     request, so keep it to three lines and ask where to email the key.
   - Curators: Curator Connect in Steamworks, never keys by email. One request reaches up to
     100 curators, with at most 5 copies each (Valve).
   - Aggregator accounts: no key. One clip of about a minute that works without sound.
7. **Write the one follow-up** under `## Follow-up`, for about a week later, with one new fact.
   Say that the key still works, and that no reply is needed if it is not a fit.
8. **Check every draft** until it prints `ok`:
   ```
   python3 scripts/check_pitch.py marketing/outreach/creators
   ```
   It fails on a missing key for a launch, announcement, or update email, any line that asks the
   creator to reply for a key, "key inside" with no key, a real-looking key, a curator key, no
   streaming line, no disclosure line, a request for a review or a positive video, an untagged
   Steam link, a long body or DM, and more than one follow-up.

### Paid deals (only with a budget)

9. **Price each quote** with [references/paid-deals.md](references/paid-deals.md): cost per
   thousand views from the creator's median, then cost per wishlist from the user's own past
   videos. Oriol Cosp measured $0.01 to $0.04 of value per view for his games (claim), and none
   of the offers he got broke even. Pay only when the price is below the value, the video lands
   on a beat, and the user can afford to lose the fee. Write the brief and the contract terms,
   with the disclosure for the creator's country and platform. Never tie payment to a review.

### Send, remind, and track

10. **Hand over.** The user sends each email from a named person at the studio domain, with SPF
    or DKIM set up, about 10 at a time with a gap, never as one blast or BCC. Then they set
    `status` to `sent` with `sent_date`, `key_sent`, and `key_batch`.
11. **Remind the creators who said yes** on the countdown dates: the date, time, and time zone,
    one line each. On the day, send the link.
12. **Log coverage and say thanks.** When a video goes live, fill `coverage_url`, set `status` to
    `covered`, add a row to `marketing/outreach/coverage.csv`, and draft the thank you. For a
    paid video, check the disclosure on a phone and log a screenshot. If `press-outreach` is
    installed, run its `check_outreach.py` on the tracker too.

## Output

```
marketing/outreach/
  contacts.csv                  shared with press-outreach
  coverage.csv                  date,utm_content,outlet,url,kind,notes
  creators/list.csv             one row per creator, the scoring inputs
  creators/ranked.md            score, tier, and wave per creator (score_creators.py)
  creators/plan.md              beats, waves, key batches, countdown dates, budget
  creators/<utm_content>.md     To, Type, Channel, Beat, Subject, the message, ## Follow-up
```

Then tell the user how many creators are in each tier, who to email first and when, how many
keys to request, the countdown dates, and any paid deal with its cost per wishlist.

## Measure

Use three signals for each creator. The tagged link is the floor: Steam counts a wishlist when a
signed-in visitor adds the game within 72 hours of the click, and finalizes it 4 days after the
visit. A creator code catches viewers who type it. The daily wishlist lift catches viewers who
search Steam instead of clicking: note the daily adds for the 7 days before the first video as
the baseline. Read all three about 4 days after each video. If the wave is a campaign on the
Manalens Creators page, its Results table shows the visitors, wishlists, installs, purchases, and
cost per wishlist of each creator code. Note keys sent 14 or more days ago
with no video. Two weeks after the beat, run `marketing-retro`, compare cost with results per
creator in the Manalens influencer ROI calculator, and email the creators who covered you first
next time.

## Gotchas

- **"Reply for a key":** each extra step loses creators. The key goes in the first email.
- **Ranking by subscribers:** an old channel can have many subscribers and few viewers. Use the
  median of the last 10 videos and the views on a similar game.
- **Key requests from strangers:** a "small streamer" who needs three keys for the team is a
  reseller. Send keys only to verified business contacts.
- **Biggest channels first:** a generic email to the top channels rarely works, and leaves no
  videos to show them later. Start with C.
- **Long pitches:** creators skim. One sentence on the game beats a feature list.
- **No streaming line, or licensed music:** creators fear copyright claims. Say what is safe.
- **Staggered embargoes:** a press embargo before the creator one causes friction. One time for all.
- **Too many follow-ups:** one, with news. The YouTuber Blitz says three or more reminders annoy
  creators. Zukowski counts three attempts in total. This skill sends the first email and one
  follow-up, then waits for real news.
- **Paid views priced by subscribers:** price by median views and your own value per view.
- **Paying for a review, or by UTM sales:** Valve forbids rewards for reviews, and UTM counts
  undercount. Pay for a disclosed video, and judge by lift.

## Version notes

- Send the key unsolicited, and ignore unsolicited key requests: Chris Zukowski, 60 Mistakes
  ebook, mistakes 37 and 38, read 2026-12-08.
- The list method, size bands, beats, templates, paid deal math, and disclosure table: the
  Manalens creator guides (list, pitch, email templates, influencer marketing, cost), read
  2026-12-08. Thresholds and scores are our practice.
- Manalens Creators page (Creator Radar, campaigns, Results): the Manalens docs, read 2026-12-12.
- Tiers, waves, and the Next Fest target: Immutable, read 2026-12-04. Valve key and Curator
  Connect rules, read 2026-11-26. Every source is in
  [references/sources.md](references/sources.md).

Discovery workflow reviewed 2026-12-16. Other guidance follows the earlier review.

Last verified 2026-12-12.
