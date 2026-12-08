# Finding creators

The method comes from the Manalens creator list guide. The thresholds and scores are our practice,
not a published standard: change them after your first campaign. Sources are in
[sources.md](sources.md).

## 1. Start from similar games

Pick 5 to 10 games your players also play:

- The same core loop (a deckbuilder for a deckbuilder, not just "strategy").
- Released in the last 3 years, so the coverage is recent.
- At least one hit and one game most players never heard of. Hits show the big channels, small
  games show the creators who dig for indies.
- No game that is like yours only in art style.

Write each game down with its Steam tags. A creator who played two or more of them is a strong
lead. The
[Manalens Steam marketing snapshot](https://manalens.dev/tools/steam-marketing-snapshot?utm_source=skill&utm_campaign=game_marketing_skills&utm_content=creator_outreach)
takes the similar games from Steam and lists the creators who posted videos about them.

## 2. Where to search

Search by hand. YouTube's terms forbid scrapers and collecting personal data without consent, so
copy only the contact a creator chose to publish.

| Place | How |
|---|---|
| YouTube | Search each similar game with "gameplay", "demo", "first look", or "let's play". Filter by upload date. The business email is under "View email address" on the About page, if the owner added one |
| Twitch | Open each similar game's category on several days and hours. It shows who is live now, not last week. SullyGnome and TwitchTracker list channels by hours streamed per game |
| TikTok | Search the game names and "<genre> steam recommendations". Open Filters under More options. Check people who liked or commented on your own posts |
| Steam Curator Connect | Filter curators by tag, language, and OS. It shows YouTube and Twitch followers, and lists only curators active in the last 6 months |
| Close to home | People who follow or comment on your posts, speedrunners of similar games, local streamer meetups |
| Key platforms | Keymailer, Lurkit, and similar bring inbound requests. Treat each one as a lead, not a yes, and run the same checks |

The agent cannot browse these sites. Ask the user to run the searches and paste the results.

## 3. Read the numbers

- **Median views:** write down the views of the last 10 videos, sort them, take the middle one.
  Subscribers pile up over years, and one viral video lifts an average but not a median. On
  Twitch, use average viewers.
- **Genre views:** the views of their best recent video of a similar game.
- **Fit ratio:** genre views divided by the median. Near 1 is a good fit. Far below 1 means the
  audience leaves when the creator plays games like yours. Adam Lieb of Gamesight calls the share
  of a creator's audience that watches games like yours the number one metric.

Made-up example: a channel with 200,000 subscribers and a median of 9,000 views got 8,000 and
10,000 views on two similar games. Good fit. A channel with 40,000 subscribers and a median of
12,000 got 2,500 on its one similar game. Lower on the list, even with more views overall.

## 4. The list

Write `marketing/outreach/creators/list.csv`, one row per creator:

| Column | Example | Notes |
|---|---|---|
| creator | Jane Doe | The person, not the network |
| platform | youtube | youtube, twitch, tiktok, curator, or aggregator |
| channel_url | https://www.youtube.com/@example | |
| similar_games | 3 | How many of your similar games they covered |
| uploads_30d | 6 | Videos or streams in the last 30 days |
| subscribers | 40000 | Or followers |
| median_views | 12000 | Last 10 videos. Twitch: average viewers |
| similar_game_views | 14000 | Empty if none |
| language | English | A language your store page supports |
| contact_route | business_email | business_email, platform, dm, or none |
| utm_content | jane_doe | Unique, lower case with underscores |
| status | todo | todo, pitched, key_sent, live, declined, skipped |

Then run `python3 scripts/score_creators.py`. It scores each row 0 to 10:

| Check | 0 | 1 | 2 |
|---|---|---|---|
| Genre fit | No similar game | One | Two or more |
| Recent uploads (30 days) | None | 1 to 3 | 4 or more |
| Median views against size | Under 1% | 1% to 5% | 5% or more |
| Genre views against median | Under 0.8 | 0.8 to 1.2 | Over 1.2 |
| Contact route | None | DM or platform | Business email |

## 5. Size bands and tiers

| Band | Size | Tier | What to expect | Share of the list |
|---|---|---|---|---|
| Small | Under 10,000 | C | Reads their own email, often replies | About a third |
| Mid | 10,000 to 100,000 | B | Light filter, best fit for most indies | About half |
| Large | 100,000 to 1 million | A | Many pitches a day, can ask for a fee | A few, with clear fit |
| Very large | Over 1 million | A | Often managed, free keys often overlooked | One or two, with a strong hook |

Small creators grow: one with 5,000 subscribers today can have 50,000 at launch. Keep them on the
list after a quiet first video.

## 6. How many

List 50 to 100 creators who pass the checks, and pitch 10 to 20 a week. Expect most to stay
silent. Clara Sia, formerly of Devolver Digital, put the share of contacted streamers who make a
video at about 5% to 10% for a first-time developer (claim, via Game Marketing Intel, 2026). Add
new names every week while the demo is live, and keep declined creators with that status: a
creator who passed on the demo can want the launch build.

## 7. Who to drop

- No uploads in 60 days, or view counts that look suspiciously even.
- High views but few or generic comments.
- Covers every genre and never a game like yours.
- Only reachable through an address the channel page does not list.
- Asked you for keys first, or for several keys "for the team" or "for a giveaway".

## 8. Other languages

Over 60% of Steam users use Steam in a language other than English (Valve). Pitch creators in a
language only when your store page supports it, write to them in that language, and give each
language its own `utm_content` so you can compare.

## 9. Using AI on the list

AI can suggest search terms, group the creators you found, and draft first lines from notes you
wrote. It cannot find the people or their emails: language models produce plausible but false
facts. Open every channel yourself, and copy every address from the channel page.
