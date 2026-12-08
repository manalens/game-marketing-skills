---
name: creator-outreach
description: >
  Plans and drafts outreach to game creators: YouTubers, Twitch streamers, TikTok creators, Steam
  curators, and aggregator accounts. Finds creators who played games like yours, sorts them into
  A, B, and C tiers, dates the waves for a demo, Next Fest, or launch, and drafts one short pitch
  per creator with the Steam key already in it, so nobody has to reply to ask for one. Adds the
  streaming permission and disclosure lines, one tagged link per creator, and one follow-up.
  Checks every draft with a script and logs coverage. Never sends email. Use for "find YouTubers
  for my game", "pitch my game to streamers", "send keys to creators", "write a creator email",
  "who should cover my demo", or "plan creator outreach for Next Fest". Not for the press kit or
  emails to journalists (`press-outreach`), or posts on your own channels (`social-post`).
---

> **Claude directory version.** This copy has no check scripts. Where a step runs a script from `scripts/`, check the draft by hand against the rules in this file, or install the full version with the scripts: `npx skills add manalens/game-marketing-skills` (https://github.com/manalens/game-marketing-skills).


# Creator outreach

Put the game in the hands of creators whose viewers already play games like it. The rule this
skill is built on: send the key in the first email. A pitch that says "Would you like to cover my
game? Reply and I will send a key" adds a step, and every added step loses creators (Chris
Zukowski, 60 Mistakes, mistake 38). Write "Here is the game, and here is a Steam key", and stop.

Writes `marketing/outreach/creators/` and rows in `marketing/outreach/contacts.csv`, the same
tracker `press-outreach` uses. The user sends every email from their own address.

## Inputs

Look in the repo first (README, `marketing/`, `press/`, `launch/timeline.md`, the Steam App ID).
Ask only for what is missing.

1. **The game:** genre, the hook in one sentence, and one 5 to 10 second GIF of the core moment.
2. **The beat and its date:** demo, Next Fest, or launch, and the embargo date, time, and time
   zone (or "no embargo"). The beat is the `utm_campaign` from [docs/LINKS.md](https://github.com/manalens/game-marketing-skills/blob/main/docs/LINKS.md).
3. **5 to 10 similar games.** Ask the user if the README does not name them.
4. **Keys:** how many the user can give to creators for this beat. First-time developers wait
   3 weeks after the AppID is created before they can request keys (Valve).
5. **Press kit URL**, if `press-outreach` made one. A creator email works without it.
6. **Music rights:** can creators use the soundtrack in videos? If any track is licensed, ask.

## With the Manalens MCP

It is connected when your tool list has `campaign_link`. For each creator, call it with
`{"app": "<App ID>", "utm_source": "youtube", "utm_medium": "video", "utm_campaign": "<beat>", "utm_content": "<creator slug>"}`
(use `twitch` or `tiktok` as the source for those platforms) and write the returned `url` in the
`link` column.

## Without it

Write each link by hand from [docs/LINKS.md](https://github.com/manalens/game-marketing-skills/blob/main/docs/LINKS.md). The
[Manalens bulk creator link and QR generator](https://manalens.dev/tools/bulk-steam-link-qr-generator?utm_source=skill&utm_campaign=game_marketing_skills&utm_content=creator_outreach)
makes many links at once. To build the links from this skill next time, connect Manalens
(14-day trial).

## Workflow

### Plan the waves

1. **Date the waves** in `marketing/outreach/creators/plan.md`, counted back from the beat:

   | Wave | When | Who |
   |---|---|---|
   | 1 | 4 to 6 weeks before, a week at minimum | C tier: good fit, smaller channels |
   | 2 | About a week after wave 1 | B tier, plus C creators who covered you |
   | 3 | 1 to 2 weeks before | A tier: best fit or biggest reach |
   | Follow-up | About a week after each email | Once, with news |
   | Countdown | 7, 3, and 1 days before, and the day of | Creators who said yes |

   Start with C, because they answer more often, and their videos give you clips to show A
   creators (Immutable). For Next Fest, aim for 10 or more creators confirmed before day 1
   (Immutable). Ask the user to request keys in Steamworks before wave 1, one batch per beat
   (`creators-demo-1`, `creators-launch-1`).

### Find creators

2. **Find creators who played games like yours** with
   [references/finding-creators.md](references/finding-creators.md). Rank by recent videos of
   similar games, not by subscribers. The agent cannot browse YouTube, Twitch, or TikTok, so ask
   the user to run the searches and paste the results.
3. **Check each one before you write.** The channel uploads now, plays your genre, and lists a
   business email (or, on Twitch, can get a Whisper). Write where you found the address in
   `contact_source`. Drop anyone who asked you for keys first: unsolicited key requests are
   almost always resellers, and a real top creator buys the game (60 Mistakes, mistake 37).
4. **Write one row per creator** in `marketing/outreach/contacts.csv` with the columns of
   `press-outreach` (name, outlet, type, contact, contact_source, audience, similar_games,
   status, sent_date, follow_up_date, key_sent, key_batch, coverage_url, utm_content, link).
   `type` is `youtube`, `twitch`, `tiktok`, `curator`, or `aggregator`. Add the tier in `audience`
   (`C, 4k subs, 900 avg views`).
5. **Tag each creator's link.** `utm_content` is a unique slug (`cozy_pip_plays`). Steam hides
   UTM rows with very few visits, so very small creators can share `creators_small`.

### Write the pitch

6. **Draft one email per creator** in `marketing/outreach/creators/<utm_content>.md` with the
   shape in [references/pitches.md](references/pitches.md). Each first email has:
   - A first line only this creator can get: the similar game they played, and when.
   - The game in one sentence: genre, then the hook.
   - The date and the embargo, if any.
   - `Steam key: <key>` on its own line. Never paste a real key into a draft or into git.
   - The streaming line: they can stream, record, and earn money from videos, with no need to ask.
   - One line asking them to say the key was free. Never ask for a positive video in return.
   - Their tagged Steam link, and the press kit link if there is one.

   Keep the body short. One cold email that worked was 289 characters (Ryan K. Rigney, Push to
   Talk, 2025). Never write "reply and I will send a key", "would you like a key", or "let me
   know if you want a key". If keys are short, email fewer creators, each with a key.
7. **Route by type:**
   - YouTube and TikTok: email to the business address on the channel page.
   - Twitch: the email in the About panels, or a Whisper from the user's own account.
   - Curators: Curator Connect in Steamworks, which sends a copy with no key to leak. One request
     reaches up to 100 curators, with at most 5 copies each (Valve). Never email keys to curators.
   - Aggregator accounts: no key. Send one clip of about a minute that makes sense without sound.
8. **Write the one follow-up** under `## Follow-up` in the same file, for about a week later,
   with one new fact (a trailer, a date, a demo update). The key in the first email still works,
   so say so. Never send a third email without real news.
9. **Run the check** until it prints `ok`:
   ```
   python3 scripts/check_pitch.py marketing/outreach/creators
   ```
   It fails on a first email with no `<key>` line (except curators and aggregators), any line
   that asks the creator to reply for a key, something like a real Steam key, no streaming line,
   no disclosure line, a Steam link without this file's `utm_content`, a body over 900
   characters, and more than one follow-up. It warns when a body is over 450 characters.

### Hand over and track

10. **Hand over.** The user sends each email, one at a time, and sets `status` to `sent` with
    `sent_date`, `key_sent`, and `key_batch`. Never send, schedule, or BCC.
11. **Remind the creators who said yes** on the countdown dates in step 1, with the date, time,
    and time zone. One line each. On the day, send the link.
12. **Log coverage.** When a video goes live, fill `coverage_url`, set `status` to `covered`,
    and add a row to `marketing/outreach/coverage.csv`. If `press-outreach` is installed, run its
    `check_outreach.py` on the tracker too.

## Output

```
marketing/outreach/
  contacts.csv                  shared with press-outreach
  coverage.csv                  date,utm_content,outlet,url,kind,notes
  creators/plan.md              waves, dates, key batches, countdown dates
  creators/<utm_content>.md     To, Type, Subject, the first email, ## Follow-up
```

Then tell the user how many creators are in each tier, who to email first and when, how many
keys to request, and the dates of the countdown reminders.

## Measure

In Steamworks UTM Analytics, read visits and wishlists per creator slug about 4 days after the
video goes live (Valve counts actions within 72 hours of a visit). Many viewers search for the
game instead of clicking, so also read the daily wishlist lift on the day after each video. Note
keys sent 14 or more days ago with no video. Two weeks after the beat, run `marketing-retro`, and
email the creators who covered you first next time.

## Gotchas

- **"Reply for a key":** each extra step loses creators. The key goes in the first email.
- **Key requests from strangers:** a "small streamer" who needs three keys for the team is a
  reseller. Send keys only to addresses you found yourself on the channel page.
- **Biggest channels first:** a generic email to the top 50 streamers rarely works, and leaves you
  no clips to show them later. Start with C.
- **Long pitches:** creators skim. One sentence on the game beats a feature list.
- **No streaming line:** creators worry about copyright claims, mostly on music. Say what is safe.
- **Curator keys by email:** use Curator Connect. Steam tracks the copy, and nothing can leak.
- **Too many follow-ups:** one, with news. The countdown reminders go only to creators who said yes.
- **Paying by UTM sales:** Valve advises against it, because UTM counts undercount. Judge by
  wishlist lift and coverage.

## Version notes

- Send the key unsolicited, and ignore unsolicited key requests: Chris Zukowski, 60 Mistakes
  ebook, mistakes 37 and 38, read 2026-12-08.
- Tiers, waves, and the Next Fest target of 10 creators: Immutable, read 2026-12-04. The
  289 character pitch: Ryan K. Rigney, Push to Talk, 11 Jul 2025. Key rules (3-week wait,
  Curator Connect): Valve, read 2026-11-26. Every source is in
  [references/sources.md](references/sources.md).

Last verified 2026-12-08.
