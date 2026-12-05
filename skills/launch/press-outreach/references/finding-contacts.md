# Finding the right people

## 1. Start from similar games

Pick 5 to 10 games your players also play: same genre, similar size, released in the last few
years. Steam's "More like this" on your page and on the closest hit are good places to look. A
writer or creator who covered two or more of them is a strong lead. One who covered none is a cold
contact, however big. The
[Manalens Steam marketing snapshot](https://manalens.dev/tools/steam-marketing-snapshot?utm_source=skill&utm_campaign=game_marketing_skills&utm_content=press_outreach)
takes the similar games from Steam and lists the creators who posted videos about them.

## 2. Press: writers, not inboxes

- Search `"<similar game>" review`, `"<similar game>" preview`, and the outlet names you know.
  Note the byline, not just the site.
- Find the writer's own published contact: the outlet's staff page, their own site, or the email
  in their social bio. A `tips@` inbox is the last resort.
- Small and niche sites, newsletters, and podcasts in your genre often answer more than large
  sites. Add them.
- Note in `similar_games` which games they covered, with the link, for the email's first line.

## 3. YouTube creators

- Search YouTube by hand for each similar game with `gameplay`, `first look`, `demo`, or
  `let's play`. Filter by upload date to find channels active now. Do not scrape YouTube. Its
  terms forbid it.
- Keep a channel that uploads regularly, plays games like yours, and has real views and comments.
- Small and mid creators who play the genre are the main list. They answer more often, and their
  viewers came for that genre. Gamesight's Adam Lieb told Game Developer (30 Aug 2021) that a
  generic email to the top 50 streamers is unlikely to work, and that the share of a creator's
  audience that watches games like yours matters most. Hydroneer's developer sent about 30
  emails. Two creators with about 1.5 to 2 million subscribers each picked it up, and wishlists
  went from about 1,000 to about 60,000 by release (GameDiscoverCo, 27 Jun 2022). One mid-size
  creator can be the first domino: a single video pulled other creators in (HTMAG, Aug 2025).
- Take the business email from the channel's About page ("View email address"). YouTube shows it
  only if the owner added one (YouTube Help, Business Inquiry Emails). Write in `contact_source`
  where you found it.

### Using AI on the list

An AI tool can suggest search terms and comparable games, and sort the list you built by genre,
size, platform, and recent coverage. It cannot find the people or their emails. Language models
produce "plausible but false statements" (OpenAI, 5 Sep 2025), so a channel or email that looks
right can be fake. Open every channel yourself, and copy every email from the channel or outlet
page (Manalens practice).

## 4. Twitch streamers

- On SullyGnome (sullygnome.com), open each similar game's page. It lists the channels that
  streamed it, with hours streamed and average viewers. Pick channels with several hours on the
  game, not one test stream.
- Many streamers have no public email. Look in the About panels. If there is none, send a Whisper
  from your own Twitch account, and log the channel URL as `contact`.
- Record average viewers as `audience`, not followers.

## 5. Steam curators and aggregator accounts

- Curators: use Curator Connect in Steamworks. Steam sends the copy, so there is no key to leak or
  resell. Pick curators by tags and language fit, not follower count alone (Valve says the same).
- Aggregator accounts repost indie games on X and Bluesky (for example IndieGameJoe, Indie Games
  Hub) and can bring real wishlists. They want one polished clip, about a minute, that makes sense
  without sound. IndieGameJoe has said he skips games that look unpolished or are hard to
  understand from the trailer (HTMAG, May 2026). Pitch them by their published contact, with the
  clip. `utm_source` is the platform (`x`, `bluesky`).

## 6. Who to drop

- No activity in months, or view counts that are suspiciously even.
- Never covers games like yours (only one AAA series, only Minecraft).
- Only reachable through a free email that the channel page does not list.
- Asked you for several keys "for the team" or "for giveaways".

## 7. What to write in the tracker

| Column | Example | Notes |
|---|---|---|
| name | Sam Writer | The writer or creator, not the site |
| outlet | Cozy Weekly | Site, channel, or account |
| type | press | press, youtube, twitch, curator, aggregator, podcast, newsletter |
| contact | sam@cozyweekly.net | Email, or an https link for a Twitch page or contact form |
| contact_source | cozyweekly.net/about | Where the email is published. Required before a key |
| audience | 85k subscribers | Subscribers, average viewers, or monthly readers, with the unit |
| similar_games | Ooblets; Moonstone Island | Semicolons inside the field |
| status | todo | todo, drafted, sent, followed-up, replied, declined, covered, no-reply, skipped (we chose not to pitch, but `declined` means they said no) |
| sent_date | 2026-11-10 | YYYY-MM-DD |
| follow_up_date | 2026-11-17 | About a week after sent |
| key_sent | 2026-11-10 | Date, or empty. Never the key itself |
| key_batch | press-launch-1 | The Steamworks batch the key came from |
| coverage_url | https://... | Filled when it goes live |
| utm_content | cozy_weekly_sam | Unique contact slug, lower case with underscores |
| link | https://store.steampowered.com/app/... | The tagged link in this contact's email |
