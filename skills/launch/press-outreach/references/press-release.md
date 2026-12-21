# Press release

A press release is a one-page text that states one piece of news. Writers and the Games Press
desk can copy facts from it, so they do not need to write back with questions. It costs 30 to 60
minutes. Most releases bring no coverage, but one can reach many outlets at once. The agent writes
the file. The user sends the email.

## When to send one

Each release needs news. Plan up to four per game, one per beat:

| Beat | `utm_campaign` | News | Trailer |
|---|---|---|---|
| Store page announce | `announce` | The Steam page is live, wishlist now | Announcement trailer |
| Demo | `demo` | The demo is playable | Demo trailer (optional) |
| Release date | `release_date` | The exact date is now public | Optional |
| Launch | `launch` | The game is out | Release trailer |

Tip: say only a window ("spring 2027") at the announce. Then the exact date is a second piece of
news to send later (BiteMe Games, 2026). Send the announce release the day the store page and the
trailer are public. Never send it before. A release that links to a page that is not live loses
the reader.

Other news (a big event, a sales number) can earn a release. It matters less than these four.

## Format

Save each draft as `marketing/outreach/releases/<beat>.md`. Never save it in `press/`: the kit ZIP
holds that whole folder, and a draft of later news would go public.

Write plain text or a Word document. Do not use PDF. Copy the layout of releases from publishers
of games like yours. It is a standard shape, so keep it simple.

1. **First line, in bold:** `FOR IMMEDIATE RELEASE`. This tells the desk they can post it at once.
   For news under embargo, write the date, time, and time zone instead (see Embargo).
2. **Title:** one line with the game, the news, and the hook. Write what happened, not a slogan.
3. **Dateline:** `City, Country, <date>`, then one sentence that gives the news and the game's
   hook. Write the date in full ("21 December 2026").
4. **Short description:** 2 to 4 sentences on what the player does. Use the 40 to 120 word text
   from `press/factsheet.md`.
5. **Key features:** 3 to 5 bullets, at most 25 words each, concrete and checkable.
6. **Quote from the developer:** optional. One or two sentences in the developer's own words.
   Never invent a quote. Ask the user to write or approve it.
7. **Availability and assets:** platform, release window or date, price or "To be announced",
   the Steam link, the trailer link, and the press kit link. Put the press kit link last so the
   writer can get screenshots, logos, and key art in one click.
8. **About the studio:** two sentences, with the website and socials.
9. **Press contact:** a name, the business email, and the Steam key request line from the kit.

Keep it to one page, or about 300 to 400 words. Every fact must match `press/factsheet.md`.
If the fact sheet and the release disagree, fix the fact sheet first.

## Links in the release

Use the same tags as the press kit: `utm_source=press`, `utm_campaign=<beat>` from the table,
`utm_content=press_release`, and no `utm_medium`. A link on a posted page is a plain referral link
(see `docs/LINKS.md`). Games Press can replace your Steam link or drop it. Treat the numbers as a
floor.

## Embargo

If the news is not for the public yet, show the date, time, and time zone in three places:
the email subject, the first line of the file in bold, and the file name. Games Press asks for it
in the subject line and in bold red text at the top. If there is no embargo, write
`FOR IMMEDIATE RELEASE` in the same three places, so nobody has to guess.

## Send it to Games Press

Games Press (gamespress.com) is a UK news site where games writers look for announcements,
screenshots, and trailers. It has run since 2000. A person reads each email, then builds the page.

1. Register on the site first, so the studio has a login. Games Press asks developers to do this.
2. Write a new email to `inbox@gamespress.com`. Do not reply to an old thread.
3. Subject: `FOR IMMEDIATE RELEASE: <Game>, <news in a few words>`.
4. Body: two lines. Say what is attached and give the press kit link.
5. Attach the release as a Word or plain text file. Add the key art as an image file. For large
   files, give a download link.
6. Send it from the studio's business address. The user sends it. The agent never sends it.

What to expect, from the Games Press site and one developer's account:

- Games Press says it posts only some of the releases it gets and does not guarantee a page.
- BiteMe Games reports one email release a month on the free route, and about half a day from
  sending to a live page. Games Press does not say this on its site, so check before you plan
  around it.
- The desk can take its images from your Steam page or your press kit instead of the files you
  attach. The kit link must always work.
- A paid tier (Games Press Elite) lets a studio upload and schedule releases itself. Most small
  studios do not need it.

## After it is live

1. Put the Games Press page URL in `marketing/outreach/coverage.csv` (kind `post`, outlet
   `Games Press`, `utm_content` `press_release`).
2. Reuse the release text as the base for pitch emails. Each pitch still needs its own first line
   for its writer (see `emails.md`).
3. Link the release page in the pitch. Use only a page that is live and public.

## Do not

- Do not pay a PR agency to send a release the user can write in an hour. An agency can add real
  value (contacts, a list service, writing), so compare the cost with what you need.
- Do not send a release with no news, or one release a week.
- Do not claim awards, numbers, or quotes you cannot link to.
- Do not send before the Steam page and the trailer are public.
- Do not attach a PDF.

## Checklist before the user sends it

- Store page and trailer are public, and every link opens.
- First line, subject, and file name agree on `FOR IMMEDIATE RELEASE` or the embargo.
- Dates, price, platforms, and the contact match `press/factsheet.md`.
- Press kit link works without a sign-up.
- The release has one date format and no placeholder text.
