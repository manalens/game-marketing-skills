---
name: social-post
description: >
  Writes X (Twitter), Bluesky and Threads posts for an indie game: a GIF or short clip with one
  line of text, alt text, a reply with the tagged link, and a weekly plan around game dev hashtag
  days such as #ScreenshotSaturday. Adapts one idea per platform (length limits, link handling,
  hashtags). Use for "tweet about my game", "Bluesky post for my devlog", "what to post for
  Screenshot Saturday", "social media plan for my indie game". Drafts only; never posts. Not for
  vertical video scripts for Shorts, TikTok or Reels (`short-video`) or Reddit (`reddit-post`).
---

> **Claude directory version.** This copy has no check scripts. Where a step runs a script from `scripts/`, check the draft by hand against the rules in this file, or install the full version with the scripts: `npx skills add manalens/game-marketing-skills` (https://github.com/manalens/game-marketing-skills).


# Social post

X, Bluesky and Threads reward a moving picture and one line. A GIF of the game doing something
odd or satisfying, with a sentence that says what it is, beats a feature list or a press-release
tone. These feeds move fast, so volume matters: post often, reuse clips, and expect most posts to
do little and a few to do a lot.

Writes `marketing/social/<YYYY-MM-DD>.md` (the week's posts) and appends to `marketing/posts.csv`.

## Inputs

1. **The game in one line** and what makes it different (see `short-video`; reuse its notes).
2. **Media:** GIFs and short clips. Make them with `short-video` (16:9 or 4:5 for these feeds; a GIF
   for the reply chain).
3. **Accounts:** which platforms the user is on, and the handles.
4. **Link target:** Steam page, demo or site.
5. **`marketing/rules.md`:** the do-not-say list.

## With the Manalens MCP

It is connected when your tool list has `campaign_link`. Any Manalens
API key or OAuth connection can call them.

- **Steam links:** call `campaign_link` with
  `{"app": "<App ID>", "utm_source": "bluesky", "utm_medium": "social", "utm_campaign": "screenshot_saturday", "utm_content": "<post ID>"}`.
  Write the returned `url` in the post and in the `link` column of `marketing/posts.csv`.
- **Other links** (itch.io, your site): call `campaign_link` with `{"url": "..."}`. Fix each
  `warning` in `issues`, and use `clean_url` when it is given.

## Without it

Write each link by hand from [docs/LINKS.md](https://github.com/manalens/game-marketing-skills/blob/main/docs/LINKS.md), then run the check script
(Workflow step 6). To build tagged Steam links in the browser, use the
[Steam UTM link builder](https://manalens.dev/tools/steam-utm-builder?utm_source=skill&utm_campaign=game_marketing_skills&utm_content=social_post).
To build the links from this skill next time, connect Manalens (14-day trial):
https://docs.manalens.dev/mcp/overview

## Workflow

1. **Pick the week's ideas.** One idea per post: a mechanic, a before and after, a bug, a piece of
   art, a question, a milestone. Pull from `devlog-from-git` and from clips already made for
   Shorts. [references/post-ideas.md](references/post-ideas.md) lists ideas with the public
   evidence for each; fill most of the week from "Ideas with evidence" and test one idea from
   "Ideas to test".
2. **Write the post** for each platform. Shared rules:
   - First line: what is happening in the clip, said like a person. "My cat delivers the mail by
     boat. Today she learned to steer by the wind." Not "Introducing our new wind system!"
   - Say it is your game, and its name, in the text. People often look it up later on a PC.
   - Media in the first post, always. Attach the file natively; do not post a YouTube link.
   - Alt text on every image and GIF: one sentence describing what moves on screen, in the order
     a player sees it, with no marketing words. Bluesky gives each of up to 4 images its own alt
     text. If AI drafts it, check it against the clip and delete anything it guessed. Our
     practice: keep it under 300 characters.
   - **Link placement on X is a test.** X says links are not deboosted, but link posts still
     tend to get fewer reactions, and many devs put the link in the first reply. Alternate and
     compare wishlists in `marketing-retro`. On Bluesky and Threads, a link in the post is fine.
   - 1 or 2 hashtags at most. On X they no longer help reach, but day tags such as
     #ScreenshotSaturday still gather devs who reply. On Bluesky, put keywords like "gamedev",
     "indiedev" and your engine in the text and the alt text: custom feeds read both.
   - What travels on X: a feeling (funny, creepy, cute, satisfying) and clips of about a minute
     cut from the trailer, strongest moment first. Post clips of trailers, not whole trailers.
   - End with nothing, or a real question. No "please RT".
3. **Fit each platform's limits** (characters, media, link handling) from `references/platforms.md`.
   Write one version per platform; do not cross-post identical text with `@` handles that only
   exist on one network. On X, never post the same or "substantially similar" text again, on
   one account or several: X's automation rules forbid it. Change the first line and the clip.
4. **Plan the week** around the hashtag days in [references/platforms.md](references/platforms.md)
   (for example a GIF on Saturday). A sustainable default: one post a day on your main platform,
   cross-posted to the others the same day. Bluesky feeds are chronological, so repost your best
   post a few hours later and again on another day. Use the repost button, not a new copy, and
   keep it rare: Bluesky's guidelines ban repeated posts that disrupt normal conversations.
   Pin the best post of the month. Our practice for hooks: test two first lines on one clip as
   separate posts on different days, each with its own post ID, and mark AI-drafted versions in
   `marketing/posts.csv` so `marketing-retro` can compare them.

   **Count down to every big beat** (the announcement, the launch, a big sale). One post on the
   day surprises followers, and most miss it. Post 7, 3, and 1 days before, on the day, and
   3 days after. If there is a discount, post again 1 day and 8 hours before it ends (Chris
   Zukowski, 60 Mistakes, mistake 32). Each post is new: a different clip and first line, with
   the date and time in the text, and its own post ID. Use the same dates in Discord and for
   Steam events, and match the email dates from `email-sequence`.
5. **Tag links:** each platform gets its own post ID (`x`, `bs`, `th` codes in
   [docs/LINKS.md](https://github.com/manalens/game-marketing-skills/blob/main/docs/LINKS.md)) and `utm_source` (`x`, `bluesky`, `threads`).
6. **Check:**

   ```bash
   python3 <skill>/scripts/check_social.py marketing/social/<date>.md
   ```

   It fails on a post over the platform limit, a missing alt text, a missing post ID, or more
   than 2 hashtags. It notes X posts with the link in the main post (fine for the link test).
   Then check by hand: every feature, date, and price is true in the current build. Valve's
   Content Survey says you promise Steam that the game matches your marketing. Read each post
   aloud and delete any line you would not say to a player.
7. **Hand off.** The user posts by hand or with a scheduler, and replies in the first hour. On X,
   the user is responsible for what any connected tool does. Pick a scheduler that uses X's API:
   X says scripting the website may mean permanent suspension, and it bans automatic posts about
   trending topics. The user writes every reply. AI may sort mentions into questions, bug
   reports, and praise (our practice: answer questions first, log bugs with the post link). For
   tools and timing, see [scheduling social posts for games](https://manalens.dev/blog/schedule-social-posts-for-games?utm_source=skill&utm_campaign=game_marketing_skills&utm_content=social_post).

## Output

`marketing/social/<YYYY-MM-DD>.md`, one block per post:

```markdown
## Sat 28 Nov: wind steering (GIF)

### x
- Post ID: 2026-11-28-x-wind-steering
- Media: clips/wind-steering.gif
- Alt: A small boat turns as its sail fills with wind at sunset.
- Text: My cat steers her mail boat by the wind now. Took three tries to make it feel right. #ScreenshotSaturday
- Reply: Wishlist it here: <tagged link>

### bluesky
- Post ID: 2026-11-28-bs-wind-steering
- Media: clips/wind-steering.gif
- Alt: A small boat turns as its sail fills with wind at sunset.
- Text: My cat steers her mail boat by the wind now. Took three tries to make it feel right. <tagged link> #ScreenshotSaturday
```

## Measure

Each post ID is the `utm_content` of its link (docs/LINKS.md). `marketing-retro` compares
platforms and post types by visits and wishlists. Expect small numbers: in one informal survey X
sent well under 2% of a game's traffic, and a reported median was about 7 wishlists per 1,000
video views on X (one creator's posts). In April 2021, 9 developers posting #ScreenshotSaturday
to thousands of followers got 5 wishlists in total, and about 90% of the visitors were not
logged in to Steam (How To Market A Game). Judge over 4 weeks, by wishlists per hour of work,
not likes, and drop the platform that brings the fewest. More:
[social posts that bring wishlists](https://manalens.dev/blog/social-posts-that-bring-wishlists?utm_source=skill&utm_campaign=game_marketing_skills&utm_content=social_post).

## Gotchas

- **Untested link placement on X:** do not assume either way. Run a few weeks with the link in
  the reply and a few with it in the post, then compare wishlists, not likes.
- **GIF on Bluesky:** some reports say an uploaded .gif shows only its first frame. Upload an MP4
  loop instead (`short-video`, `clip_cut.py --shape 16x9` or `4x5`). MP4 also looks better on X.
- **Same text everywhere:** each network has its own tone. Bluesky and Threads read as more casual
  and conversational than X.
- **Posting at 3 a.m. for the audience:** post when you can reply in the first hour; replies
  matter more than the minute you post.
- **AI-sounding copy:** in GDC's November 2026 survey, 55% of game professionals said
  generative AI hurts the industry, and many of them are on X and Bluesky. Edit every draft into
  your own voice, and never present generated footage as gameplay (X's manipulated media
  policy targets deceptive fabricated media).
- **Paid posts and fake reach:** Bluesky requires paid or sponsored posts to say so. Your own
  game on your own account is plainly yours; a creator you pay must label it. Bluesky also bans
  faking engagement, so no bought likes and no bot-run follow trains.
- **AI video or voice on Threads:** Meta labels AI content it detects on Threads, and its policy
  requires the AI-disclosure tool for photorealistic video or realistic audio made or altered
  digitally. Real gameplay with real sound does not match that wording.
- **One post on launch day:** followers miss it in a fast feed. Count down to the day, and post a
  last-chance reminder before a discount ends.
- **Only promotion:** reply to other devs, share their work, join the hashtag threads. An account
  that only posts its own game grows slowly everywhere.

## Version notes

Character limits, media limits and how each feed treats links change often. Keep the numbers in
`references/platforms.md`, with a date on each. The countdown dates: Chris Zukowski, 60 Mistakes
ebook, mistake 32, read 2026-12-08.

Last verified 2026-12-08.
