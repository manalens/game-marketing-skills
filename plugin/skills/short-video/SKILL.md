---
name: short-video
description: >
  Writes and cuts short vertical videos for an indie game on YouTube Shorts, TikTok, and
  Instagram Reels. Writes the hook for the first 3 seconds, the beats, on-screen text, title,
  description, pinned comment with a tagged link, and a weekly plan across the Caption, Mechanic,
  and Conflict formats. Then cuts the footage with ffmpeg into 9:16, 4:5, 16:9, and GIF files with
  hook text, an end card, speed-up, and normalized loudness. Use for "write a Short for my game",
  "TikTok ideas for my indie game", "hooks for my gameplay clip", "devlog Short script", "cut a
  vertical clip for Shorts/TikTok/Reels", "make a GIF for Reddit", "add hook text to my clip",
  "turn my trailer into a 9:16 video", or "crop my footage for Instagram". Not for finding
  stories in the git log (`devlog-from-git`), picking subreddits and writing the Reddit post
  (`reddit-post`), or planning the trailer (`trailer-plan`).
---

> **Claude directory version.** This copy has no check scripts. Where a step runs a script from `scripts/`, check the draft by hand against the rules in this file, or install the full version with the scripts: `npx skills add manalens/game-marketing-skills` (https://github.com/manalens/game-marketing-skills).


# Short video

Turn a game and some footage into short vertical videos that a stranger watches past the first
3 seconds. The skill writes the script to `marketing/shorts/<post-id>.md`, cuts the files into
`marketing/clips/`, and appends rows to `marketing/posts.csv`.

Short-form video is the cheapest channel a new indie game has. A channel with no subscribers can
still reach a large audience, because the feed tests every video on strangers first. What decides
it is the first 1.5 to 3 seconds. Views are not wishlists, though. Links in Shorts descriptions and
comments are not clickable, and TikTok and Reels allow only a bio link. So most viewers who want
the game search its name on Steam later. The game, the hook, and the name on screen all matter.
Volume matters too: post often, reuse footage, and expect most posts to do little.

Two scripts are in `scripts/`, both Python 3 with the standard library only. `check_short.py`
checks a script file. `clip_cut.py` cuts the footage and calls `ffmpeg` and `ffprobe`. Linux is
the platform we test on. On macOS and Windows, add `--font` if font auto-detection fails. Hook
and end card text use the ffmpeg `drawtext` filter, so no image editor is needed. Some builds
leave the filter out, such as the default Homebrew ffmpeg on macOS. The script then stops early
and says so. Install a build with it, or use `--end-card` with an image and no text.

## Inputs

Find these in the repo first (README, store page text, `marketing/`, press kit). Ask only for
what is missing.

1. **The game in one line:** "You are a <who>. You <verb> <what>." The loop or the fantasy.
2. **What makes it different:** 1 to 3 things a stranger gets in 3 seconds (a mechanic, an art
   style, an odd premise).
3. **Footage:** clip paths, or a list of moments the user can record. Check `marketing/`,
   `videos/`, `footage/`, and `trailer/` for `.mp4`, `.mov`, or `.mkv` files first, and offer
   what you find. Ask what is in the current build or demo. Our practice: 10 to 20 clips of 5 to
   20 seconds each (a big hit, a strange mechanic, a close escape, a funny failure), with one line
   per clip on what happens and how long it is. Rank them by how fast a stranger gets them with
   sound off. Post the top three first and keep the rest for the next two weeks. For moments the
   user can stage (a character close-up, a tall level, a long fall), suggest recording them
   vertically in the game: a 9:16 capture fills the screen with nothing cut.
4. **In and out points:** seconds (`12.5`) or `m:ss` (`1:02.5`). If the user has none, suggest
   them (step 10).
5. **Platforms:** which of Shorts, TikTok, Reels, Reddit, and X. This decides the shapes.
6. **The link target:** Steam app page, demo, itch.io page, or site. Before a store page exists,
   point to the demo.
7. **End card:** an image (`press/`, `marketing/`, store capsule art) or a short line plus a short
   URL. Use the redirect from `docs/LINKS.md` ("Short links"), not a long UTM link.
8. **Do-not-say list:** dates, prices, spoilers, names, features that changed. Ask the user once
   and save it to `marketing/rules.md` if the file is missing, one item per line as
   ``- `word or phrase` `` (the check script reads that shape), with the reason after it.

## The three formats

| Format | What it is | Effort | When it works |
|---|---|---|---|
| **Caption** | Real footage plus one caption that states the loop or the fantasy ("You are a cat. You have a boat. Deliver the mail."). | About 1 hour | Trailer cuts and montages. The floor of the weekly mix. |
| **Mechanic** | The mechanic is the hook. It is on screen and working in the first 3 seconds, with no title card before it. | About 2 hours | Anything satisfying or unusual to watch: a puzzle, a physics moment, a before and after. |
| **Conflict** | "In my game about <loop>, <problem>." Then show the problem, then the fix, or ask the viewer to choose. | About 3 hours | Bugs, design problems, and cut ideas. The strongest format for solo devs, because it is a story with a person behind it. Use `devlog-from-git` to find true ones. |

Series formats sit on top: a numbered "Update #N" (one visible change a day), a recurring bit
("funny bug reports pt N", "why did I add X?"), or a fixed premise repeated with new content.
A viewer who likes one finds the next.

Read [references/hooks.md](references/hooks.md) for hook templates by format.

## AI help and AI labels

AI can write the words: hooks, captions, titles, scripts, and cut lists. The footage stays real
gameplay from the build. Each platform's rule, read 2026-11-26 (sources in
[references/sources.md](references/sources.md)):

| Content | YouTube | TikTok | Instagram Reels (Meta) |
|---|---|---|---|
| Real gameplay footage | No label ("gameplay footage from video games") | No label unless AI altered it | No label if footage and audio are real |
| AI help with script, title, thumbnail, caption | No label | No label for text | No label for text |
| Realistic AI scene, image, or video | Label required | Label required | Label required (photorealistic video) |
| Realistic AI voice or audio | Label for a generated voice of a real person saying what they did not say, and for AI music that is the main focus | Label required | Label required (realistic-sounding audio) |
| Non-realistic AI animation | No label | Label encouraged | Not named in the policy |

- **Where:** YouTube, under AI use in the Attributes section at upload. TikTok, the
  AI-generated content setting under More options before posting. Instagram, Meta's
  AI-disclosure tool.
- **Reach:** YouTube says a disclosure alone does not limit audience or earnings. TikTok says
  the setting does not affect distribution for posts that follow its Community Guidelines.
- **Skipping it:** Meta can apply penalties. YouTube can add a label, remove content, or suspend
  the channel from the Partner Program for creators who keep skipping. TikTok labels its own AI
  effects and C2PA-tagged files itself, and an automatic label cannot be removed.
- A voice clone of the developer for dubs needs no YouTube label. A generated voice of someone
  else saying things they did not say does.

## With the Manalens MCP

It is connected when your tool list has `campaign_link`. Any Manalens
API key or OAuth connection can call them.

- **Steam links:** call `campaign_link` with
  `{"app": "<App ID>", "utm_source": "youtube", "utm_medium": "social", "utm_campaign": "devlog", "utm_content": "<post ID>"}`.
  Write the returned `url` in the `link` column of `marketing/posts.csv`.
- **Other links** (itch.io, your site): call `campaign_link` with `{"url": "..."}`. Fix each
  `warning` in `issues`, and use `clean_url` when it is given.

## Without it

Write each link by hand from [docs/LINKS.md](https://github.com/manalens/game-marketing-skills/blob/main/docs/LINKS.md), then run the check script
(step 9). To build tagged Steam links in the browser, use the
[Steam UTM link builder](https://manalens.dev/tools/steam-utm-builder?utm_source=skill&utm_campaign=game_marketing_skills&utm_content=short_video).
To build the links from this skill next time, connect Manalens (14-day trial):
https://docs.manalens.dev/mcp/overview

## Workflow

### Write the script

1. **Collect inputs** (above). If `marketing/shorts/README.md` does not exist, write the one-line
   pitch and the 1 to 3 differences at its top.
2. **Pick the format and the moment.** One idea per Short. The best moment goes first: no logo,
   no intro, no slow pan.
3. **Write 5 hooks** for the idea, using different templates from `references/hooks.md`. Score
   each 1 to 5 on: true in the build, clear with sound off, opens a question, says it is a game.
   Keep the best. If no hook scores 4 or more, drop the idea. A weak hook means no video. A hook
   is 8 words or fewer: adults read about 238 words a minute (Brysbaert, 2019), about 4 a
   second, so 8 words take about 2 seconds and fit the 3-second window with the action visible.
4. **Write the script** as a beat table (see Output). Rules:
   - 0 to 3 s: the hook line on screen, and the thing it talks about already visible.
   - Say "my game" early in the first line, for Caption and Conflict. Viewers who do not want a
     game leave at once, which costs less than a swipe halfway through.
   - Open a loop in the hook and close it in the last line, not the second. Do not answer your
     own question early.
   - One short line of on-screen text per beat, about 6 words at a time. Assume sound is off.
     Captions carry the story.
   - Keep music and game sound. Use the game's own soundtrack where you can (see Gotchas). A
     voiceover is optional and must be the developer's own voice.
   - Length 10 to 60 seconds. 15 to 30 is the usual sweet spot. A longer "how this mechanic
     works" explainer (about 1 minute) has worked for some games on TikTok. Test it against short
     clips rather than ruling it out.
   - End on a frame that loops back to the start when possible.
   - End with the game name on screen for the last 1 to 2 seconds, and "Wishlist on Steam" or
     "search <name> on Steam". Most wishlists from short video come from people who search later.
   - Our practice: test two hooks on the same clip on different days, each with its own post
     ID, and keep the winner. Never use a hook the clip does not prove.
   - A spoken or on-screen call to action in the middle of the clip is a test, not a rule. Some
     makers found clips without one held viewers longer. Others credit a clear ending CTA for
     their wishlists. Alternate and compare in `marketing-retro`.
5. **Write the post text.** The title is under 60 characters with the hook in the first 40, often
   the hook itself. YouTube allows 100 but cuts long titles on phones. On TikTok and Reels, the
   first caption line plays this part. The description is one sentence that starts with the game's
   name, then 3 to 5 hashtags such as `#indiegame #gamedev` plus genre tags. Shorts show up in
   YouTube search, so use the plain genre words people type ("roguelike", "cozy farming game"). The pinned comment names the game
   and where to find it. Make one post ID per platform (`YYYY-MM-DD-<platform>-<slug>`) with
   [docs/LINKS.md](https://github.com/manalens/game-marketing-skills/blob/main/docs/LINKS.md). Links are not clickable in Shorts descriptions or
   comments, so also:
   - **YouTube:** set the Short's "related video" to a long video (a trailer or devlog) whose
     description has the tagged link at the top. Keep the tagged link first in the channel's
     profile links. Our practice: cut 3 to 5 Shorts from each devlog, each pointing to it.
   - **TikTok and Reels:** the bio link is the only link. TikTok bio links need 1,000 followers or
     a business account. Put the game name in the caption, so people can search for it on a PC.
   See [TikTok vs Shorts vs Reels for games](https://manalens.dev/blog/tiktok-vs-youtube-shorts-vs-reels-for-games?utm_source=skill&utm_campaign=game_marketing_skills&utm_content=short_video)
   for how each platform handles links.
6. **Check against `marketing/rules.md`:** no banned words, no spoilers, nothing that is not in
   the build the viewer can play.
7. **Plan the week** when asked. A default mix is 7 a week: 2 Conflict, 2 Mechanic, 2 Caption, and
   1 series. Fewer is fine: 2 a week, kept up, beats 7 a week for one week. Cross-post each Short
   to YouTube Shorts, TikTok, and Reels (same file, no watermark), on different days, a day or two
   apart. Then a jump in wishlists or Steam searches the next day points to one platform (see
   Measure). Our practice: lead with the clip that fits each platform best. A striking look on
   Reels, a surprising moment on TikTok, and on Shorts a clip that leads to a longer video.
8. **TikTok specifics** (see [references/tiktok.md](references/tiktok.md)): warm the account up,
   post from the phone, use original or allowed sounds, re-cut rather than repost, and turn on the
   "Your brand" disclosure.
9. **Run the check:** `python3 scripts/check_short.py marketing/shorts/<post-id>.md` from this
   skill's folder (or the repo copy). It fails on a hook over 8 words, a title of 60 characters
   or more, a missing link, a missing post ID, or a script over 60 seconds.

### Cut the files

10. **Pick the in and out points.** Suggest a cut where the hook is on screen within the first 1.5
    to 3 seconds: the mechanic, the surprise, or the problem. Cut out logos, title cards, menus,
    and slow intros. Aim for 10 to 60 seconds for vertical video and about 1 minute for X. Keep
    Reddit clips to about 30 seconds. If the user is unsure, get the file length with `ffprobe`.
    Then propose two or three in and out pairs, with one line on what each shows. Output: the
    chosen `--start` and `--end`.
11. **Choose shapes per platform.** Output: the `--shape` list.

    | Platform | Shape | Notes |
    |---|---|---|
    | YouTube Shorts, TikTok, Instagram Reels | `9x16` (1080x1920) | One file for all three. |
    | Reddit, X feed | `4x5` (1080x1350) | Takes more feed height than 16:9. |
    | Reddit, X, YouTube, Bluesky | `16x9` (1920x1080) | Safe default for desktop. Use MP4, not GIF, on Bluesky. |
    | Reddit (GIF subs), Discord, press kit, Steam page | `gif` | Silent, looping, small. A press kit also wants 3 to 5 GIFs and 60 to 90 s of raw gameplay with no text or music (`--mute`, no `--hook`). |

12. **Choose the fit.** For 16:9 gameplay going to `9x16`, use `--fit blur`: the whole picture
    sits full width on a blurred copy of itself, with room for the hook above it. A 9:16 crop of a
    1920x1080 frame keeps a strip about 607 px wide, about a third of the picture, and usually cuts
    the HUD, the UI text, and most of the scene. Use `--fit crop` (the script's default) only when
    the action fills the middle third, such as a close-up, or for footage recorded vertically. If
    the action is off center, move the window with `--crop-x PX` (left edge, in source pixels).
13. **Run the script.** The hook text is the Hook section of the script file. The files are drafts
    and stay local. Example for one Short and its Reddit versions:

    ```bash
    python3 skills/marketing/short-video/scripts/clip_cut.py footage/run3.mp4 \
      --start 41.2 --end 58 --shape 9x16 4x5 16x9 gif --fit blur \
      --hook "This boat can fly. Hold jump." \
      --end-text "Wishlist on Steam" --end-url "yourgame.com/s/fly" \
      --speed 1.15 --out-dir marketing/clips --name 2026-11-26-yt-boat-fly
    ```

    Useful flags: `--hook-seconds 3`, `--end-card art.png`, `--end-seconds 3`, `--mute`,
    `--font path.ttf`, `--text-scale 0.9`, `--gif-width 720`, `--gif-max-mb 8`, `--fps 30`.
    Add `--dry-run` to print the ffmpeg commands without running them. Run `--help` for all.

    The script trims, forces a constant frame rate, and crops or blur-fits. It draws the hook in
    the safe area (on 9:16, out of the right edge, the top 14%, and the bottom 35%). It draws the
    end card over the last seconds and applies the speed to video and audio. It normalizes the
    audio to about -14 LUFS with the music kept. The GIF uses a generated palette, loops forever,
    and shrinks (width and frame rate) until it is under `--gif-max-mb`.
14. **Look at it.** Grab one frame from the hook and one from the end card. Show them to the user,
    or ask the user to watch the files:

    ```bash
    ffmpeg -v error -ss 1 -i marketing/clips/<name>-9x16.mp4 -frames:v 1 /tmp/hook.png
    ffmpeg -v error -sseof -1 -i marketing/clips/<name>-9x16.mp4 -frames:v 1 /tmp/end.png
    ```

    Check that the hook is readable, not cut, and not over the action.
15. **Verify.** Run this and confirm each file has the right size, a duration near the expected
    one, `h264` plus `aac` for video (no audio if `--mute`), and `gif` for the GIF:

    ```bash
    for f in marketing/clips/<name>-*; do
      echo "$f: $(ffprobe -v error -show_entries stream=codec_name,width,height:format=duration -of csv=p=0 "$f" | tr '\n' ' ')"
    done
    ```

### Hand off

16. **Hand off.** Tell the user which file goes where. The user posts it, with the AI label on
    when the table above says so. Never upload or post. Ask the user to report back with the post
    URLs. Add one row per post to `marketing/posts.csv` (see `docs/LINKS.md`) with `url` left
    empty. The user replies to comments. AI can group a week of comments into questions, bug
    reports, and requests, and the common questions become the next Short. In GDC's November 2026
    survey, QA and community support staff were the most negative about generative AI (76%).

## Output

The script, `marketing/shorts/<post-id>.md`:

```markdown
# <title>

- Post IDs: 2026-11-26-yt-conflict-pumpkins, 2026-11-26-tt-conflict-pumpkins, 2026-11-26-ig-conflict-pumpkins
- Format: conflict
- Length: 24 s
- Footage: clips/pumpkin-bug.mp4 (0:03 to 0:11), clips/pumpkin-fixed.mp4

## Hook (0 to 3 s)
My farming game's pumpkins started eating the farmer.

## Beats
| Time | On screen | Text |
|---|---|---|
| 0-3 s | Pumpkin swallows the farmer | My farming game's pumpkins started eating the farmer. |
| 3-12 s | Three more times, from different angles | It only happened at night. |
| 12-20 s | The collision box drawn in red, too big | The pumpkin's hitbox was the size of a house. |
| 20-24 s | Farmer walks past a normal pumpkin | Now they only eat seeds. |

## Post text
- Title: the pumpkins in my game started eating the farmer
- Description: A bug in my cozy farming game, Pumpkin Patch. #indiegame #gamedev #cozygames
- Pinned comment: The game is Pumpkin Patch. Search it on Steam, or see the related video.
- Related video: the trailer (its description has the tagged link)
- End card (last 2 s): PUMPKIN PATCH, Wishlist on Steam
- Profile link: tagged link with utm_content=2026-11-yt-profile (see docs/LINKS.md)
```

The clips, in `--out-dir` (default: current folder), named `<name>-<shape>.<ext>`:

```
marketing/clips/2026-11-26-yt-boat-fly-9x16.mp4   1080x1920  H.264 + AAC 48 kHz, 30 fps
marketing/clips/2026-11-26-yt-boat-fly-4x5.mp4    1080x1350
marketing/clips/2026-11-26-yt-boat-fly-16x9.mp4   1920x1080
marketing/clips/2026-11-26-yt-boat-fly-gif.gif    720 px wide, 15 fps, loops
```

`clip_cut.py` prints one line per file: path, size, duration, audio or not, and MB. It exits 1 if
any shape failed, and 2 on bad arguments.

## Measure

Each post ID is the `utm_content` of its link (docs/LINKS.md). Name each clip after its post ID
(`--name <post-id>`). One clip posted to three platforms gets three post IDs with the same date
and slug. The end card URL is the short redirect that forwards to the tagged store link for that
post ID.

Because most viewers cannot click, UTM rows catch only part of the effect. Steam counts a
wishlist or purchase for a tagged link only if it happens within 72 hours of the click, in the same
browser, while the viewer is logged into Steam there. Most social apps open links in their own
browser, where few people are logged in, and anyone who later searches the game in the Steam
client is not counted. Also watch daily
wishlists and Steam search traffic on the days after a post spikes. A week after posting, read for
each post ID: views, average view duration (or percent viewed), and store visits and wishlists by
`utm_content` in Steamworks UTM Analytics. Note which hook and which shape held viewers. Then run
`marketing-retro`, which reads `marketing/posts.csv`, to compare formats by average view duration
and by visits and wishlists per 1,000 views. Expect a wide range: reported cases run from under 1
to about 18 wishlists per 1,000 views. After 5 or more posts per format, keep the best two
formats. A clip that holds viewers but does not spread is worth one faster re-cut before you drop
it. On Reels, also read sends per reach (shares divided by reach). Instagram's head Adam Mosseri
named it one of the most important numbers in June 2024, above likes and watch time. Boost (Spark
Ads or Meta ads) only a post that already did well on its own, with its own tagged link (our
practice). Method: [from TikTok views to Steam wishlists](https://manalens.dev/blog/tiktok-short-form-video-to-steam-wishlists?utm_source=skill&utm_campaign=game_marketing_skills&utm_content=short_video).

## Gotchas

- **Hook is true today, false tomorrow:** games change daily. Check each claim in the current
  build before each post, and never promise a feature that is not in what the viewer can play.
  Valve's Content Survey says you promise Steam that the game matches your marketing.
- **Title card first:** a logo or a title before the action loses most viewers. Put the game name
  in the description, not in the first seconds.
- **Text under the platform UI:** on all three apps, buttons cover the right edge, and the
  caption, channel name, and progress bar cover the bottom 20%. Keep text in the upper middle.
  `clip_cut.py` keeps its text out of those areas. Do not move key action or text there with
  `--crop-x` either. Check a frame before posting.
- **Same clip, different hooks:** reusing footage is fine. Posting the identical file twice on the
  same platform is not. TikTok's guidelines (Sep 2026) keep reused material without anything new
  out of the For You feed. Re-cut: new hook, new order, new length.
- **Reposted clips on Reels:** Mosseri said Instagram wants more value to go to original
  creators than to accounts that repost. Post your own captured footage.
- **New TikTok account gets zero views:** a fresh account that posts at once can be treated as a
  bot. Ask the user to use it normally for about a week first, and post from the phone.
- **Links in Shorts do nothing:** description and comment URLs are not clickable on YouTube
  Shorts. Use the related video and the channel profile link, and show the game name on screen.
- **Reddit feeds usually autoplay muted:** there, the hook must work as text and picture alone.
  Never rely on voice for the first seconds. Shorts, TikTok, and Reels viewers often have sound
  on, so keep the music.
- **Music:** use your own or licensed music only. A Short over 60 seconds with any active
  copyright claim is blocked worldwide. TikTok business accounts can only use the Commercial Music
  Library. On YouTube, tracks from the Shorts audio library are cleared for Shorts. Stock or
  game-licensed tracks do not always cover social posts, so check the license.
  If the license asks for it, credit the composer in the description. Platform music libraries
  are added in the app, not by the script. The game's own soundtrack avoids all of these problems.
- **AI voiceover or AI footage without the label:** a realistic AI narrator over real gameplay
  still needs the label on TikTok and Reels. Record the developer's voice or use on-screen text.
- **Text too long:** the script wraps and shrinks the font. Keep the hook to 8 words or fewer
  (step 3) and later lines to about 6. Split the line or shorten it.
- **GIF too big:** sites cap GIF uploads and the caps change. Check the current limit on the
  upload page, then set `--gif-max-mb` under it. Long or busy clips (particles, water, camera
  pans) grow fast. Cut to 3 to 8 seconds, or post MP4 instead.
- **Variable frame rate footage from OBS or phone captures:** audio drifts or frames stutter. The
  script forces a constant rate (`--fps 30`). If sync is still off, set OBS to constant frame rate,
  or record to MKV and remux. The variable frame rate warning is a hint, not a full check.
- **Speed:** above about 1.3, the music sounds wrong. Use `--mute` and add music in the app, or
  keep the speed low.
- **No font found:** add `--font /path/to/Bold.ttf`. On Linux, install `fonts-dejavu-core`.
- **`ffmpeg` missing or without `drawtext`:** install a full build (`brew install ffmpeg`,
  `apt install ffmpeg`, `winget install ffmpeg`).

## Version notes

- Hook window, format effort, and the 7-a-week mix come from creators' own reports (see
  [references/sources.md](references/sources.md)). Treat them as methods to test, not laws.
- YouTube Shorts can be square or vertical, up to 3 minutes (since Oct 2024). Up to 15 can be
  uploaded at once from a computer (YouTube Help, Upload YouTube Shorts, read 2026-11-26:
  https://support.google.com/youtube/answer/12779649). The 10 to 60 second aim is a habit for
  holding viewers, not a platform limit. Shorts links are not clickable (since Aug 2023, YouTube
  Help).
- TikTok bio links need 1,000 followers or a business account. Business accounts get only the
  Commercial Music Library (TikTok help, as of Nov 2026).
- AI label rules, all read 2026-11-26: YouTube Help, Disclosing use of GenAI content. TikTok
  Support, AI-generated content. Meta Misinformation policy (7 April 2025).
- Shapes: 9:16 1080x1920, 4:5 1080x1350, 16:9 1920x1080. These are the common upload sizes for
  the platforms above. Recheck if a platform changes its feed crop.
- Safe area: 9:16 keeps text out of the right 16%, the top 14%, and the bottom 35%. The top and
  bottom come from Meta's Reels ad safe zone, the only published number. The right edge is a rule
  of thumb from the visible buttons. Recheck when a platform redesigns its player.
- Steam UTM Analytics counts a conversion within 72 hours of the click, and the numbers are final
  4 days after the visit (Steamworks documentation, UTM Analytics, read 2026-12-10).
- Loudness: -14 LUFS integrated, -1.5 dBTP, one-pass `loudnorm`. Measured result on test clips
  was -14.0 to -14.1 LUFS.
- `clip_cut.py` was tested with ffmpeg 6.1.1 and Python 3.13 on Linux.

Last verified 2026-12-10.
