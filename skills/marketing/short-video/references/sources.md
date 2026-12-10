# Sources

Methods in this skill are written in our own words from these sources. Numbers are the creators'
own reports and were not checked independently.

- GuuchanDev, "How to Get Ahead of 96% of Game Devs (Using Shorts)": the Caption, Mechanic and
  Conflict formats; say "my game" early; no spoken call to action. https://www.youtube.com/watch?v=20TQ7-q2x04
- Dev Dream Pod with Blake Gocey, guest Tim Bee, "First Time Dev Drops Marketing Secrets" (Aug 2026):
  hook first, open and close loops, views are not wishlists.
  https://www.youtube.com/watch?v=HyUCpljXfVE
- Jerbob (YouTube, @Jerbob): Shorts as one running story about one game; problem and mystery
  titles such as "pumpkins broke my game." and "there's a PROBLEM with the evil route in my game...".
- Bite Me Games (YouTube, @BiteMeGames): marketing is volume and repetition, "more shots on goal";
  reuse trailers and clips for each beat.
- Indie Game Joe via 80.lv (Aug 2026): about 1.5 seconds to hook; real gameplay over cinematics.
  https://80.lv/articles/the-secrets-to-viral-success-in-game-marketing-according-to-indie-game-joe
- How To Market A Game (Chris Zukowski), "How to go viral on TikTok": explain the hook within
  3 seconds; measure Steam traffic after the spike. https://howtomarketagame.com/2022/02/14/how-to-go-viral-on-tiktok/
- PastLifeRPG and Pixel_Formation (YouTube): one fixed series format repeated with new content.
- The authors' own marketing notes for their cozy game: the weekly mix, the scoring test, the
  do-not-say list, the TikTok warm-up.
- How To Market A Game, "Wishlist inflation is real, but they are still important" (Oct 2026):
  total wishlists still predict sales; 30-day velocity predicts no better.
  https://howtomarketagame.com/2026/10/13/wishlist-inflation-is-real-but-they-are-still-important/
- Flockbay blog, "YouTube Shorts for games" and "TikTok for indie games" (both updated
  28 Oct 2026, read 2026-12-10): a 9:16 crop of 1080p keeps about 607 px, so fit gameplay over a
  blurred copy; capture staged moments vertically; post the same clip on different days per
  platform; the "Every enemy you kill becomes a turret" hook shape. Flockbay sells a game-making
  tool with a clip cutter. https://flockbay.com/blog/youtube-shorts-for-games/ and
  https://flockbay.com/blog/tiktok-for-indie-games/
- Steamworks documentation, UTM Analytics (read 2026-12-10): conversions count within 72 hours of
  the click, are final after 4 days, and only for visitors logged into Steam in that browser.
  https://partner.steamgames.com/doc/marketing/utm_analytics
- Marc Brysbaert, "How many words do we read per minute? A review and meta-analysis of reading
  rate", Journal of Memory and Language 109 (2019): silent reading of English non-fiction averages
  238 words a minute, about 4 a second. Basis for hooks of 8 words or fewer (about 2 seconds).
  https://doi.org/10.1016/j.jml.2019.104047
- YouTube Help, Edit video settings (read 27 November 2026): titles have a limit of 100
  characters. YouTube publishes no point where it cuts a title; feeds on phones show less.
  Our practice: under 60 characters, with the hook in the first 40.
  https://support.google.com/youtube/answer/57404
- YouTube Help, links in Shorts: https://support.google.com/youtube/answer/13748639
- Manalens blog: TikTok vs Shorts vs Reels for games; from TikTok views to Steam wishlists
  (Nov 2026), https://manalens.dev/blog?utm_source=skill&utm_campaign=game_marketing_skills&utm_content=short_video

Platform rules and data added from the manalens.dev AI marketing guides, each source read
2026-11-26:

- YouTube Help, Disclosing use of GenAI content: what needs a label, where to set it, no reach
  penalty. https://support.google.com/youtube/answer/14328491?hl=en
- YouTube Help, Upload YouTube Shorts: square or vertical, up to 3 minutes, up to 15 at once.
  https://support.google.com/youtube/answer/12779649?hl=en
- TikTok Support, AI-generated content: when the label is required, automatic labels, no reach
  penalty. https://www.tiktok.com/support/faq_detail?id=7636670084747893268
- Meta Transparency Center, Misinformation policy (version of 7 April 2025): disclose
  photorealistic video and realistic audio made or altered digitally.
  https://transparency.meta.com/policies/community-standards/misinformation/
- Meta Transparency Center, Labeling AI Content (updated 19 February 2025): "AI info" labels.
  https://transparency.meta.com/governance/tracking-impact/labeling-ai-content
- Colin and Samir, interview with Adam Mosseri (10 June 2024): sends per reach; original
  creators over reposts. https://www.youtube.com/watch?v=HDzhA_UFrnA
- GDC, State of the Game Industry, November 2026: opposition to generative AI in player-facing
  work; 76% negative among QA and community support staff.
  https://gdconf.com/state-of-the-game-industry-november-2026/
- Steamworks documentation, Content Survey: the game must match its marketing.
  https://partner.steamgames.com/doc/gettingstarted/contentsurvey
- Our practice items (clip count and ranking, two-hook tests, 3 to 5 Shorts per devlog, boost
  only organic winners) come from the same guides and are marked as practice in SKILL.md.

Sources for cutting the files with `scripts/clip_cut.py`:

- YouTube Help, Upload YouTube Shorts (read 2026-11-26): a square or vertical video of up to
  3 minutes. The 10 to 60 second aim in the Workflow is a habit for holding viewers, not a
  platform limit. https://support.google.com/youtube/answer/12779649
- Shapes: 9:16 1080x1920, 4:5 1080x1350, and 16:9 1920x1080 are the common upload sizes for
  Shorts, TikTok, Reels, Reddit, X, YouTube, and Bluesky. Recheck if a platform changes its feed
  crop.
- Safe area: the top 14% and the bottom 35% of a 9:16 frame come from Meta's Reels ad safe zone,
  the only published number. The right 16% is a rule of thumb from the visible buttons.
- Loudness: -14 LUFS integrated, -1.5 dBTP, with the ffmpeg one-pass `loudnorm` filter. Measured
  result on test clips was -14.0 to -14.1 LUFS.
- Tested with ffmpeg 6.1.1 and Python 3.13 on Linux.
