# Creator pitches

All examples use a made-up game, Pumpkin Patch. Write each message fresh for its creator. Never
send. The user sends from their own address. The parts and lead times come from the Manalens
creator email templates guide, which cites the YouTuber Blitz, Adam Lieb of Gamesight, Ryan K.
Rigney, and Daniel DiIorio (see [sources.md](sources.md)).

## 1. File shape

One file per creator: `marketing/outreach/creators/<utm_content>.md`. `check_pitch.py` reads the
header lines.

```
To: pip@pipplays.example
Type: youtube
Channel: email
Beat: launch
Subject: Pumpkin Patch: your Moonstone Island run, but the crops walk away (Steam key inside)

<the first email>

## Follow-up

<the one follow-up, for about a week later>
```

- `Type`: `youtube`, `twitch`, `tiktok`, `curator`, or `aggregator`.
- `Channel`: `email` (the default) or `dm`.
- `Beat`: `announce`, `demo`, `nextfest`, `launch`, `update`, or `paid`. A key is required for
  `announce`, `launch`, and `update`. A public demo needs none.

## 2. The parts of a first email

| Part | What to write |
|---|---|
| Subject | Game name, then the genre or the hook. "Steam key inside" only when the key is inside |
| First line | Why this creator: a game they played and when. You write it, from a video you watched |
| Hook | What the player does, in one or two sentences. Assume they know nothing about the game |
| Status | Demo, preview build, or release date, and the embargo time or "no embargo" |
| Key | `Steam key: <key>` on its own line, one unique key per creator |
| Permissions | They can stream, record, and monetize videos. Which music is safe |
| Disclosure | Please mention that the key was free |
| Links | The full tagged Steam link (not a word with a link), the press kit, the trailer |
| Sign-off | Name, role, studio, one reply address |

Keep the body near 289 characters, the length of one cold email that worked (Rigney, 2025).

## 3. First email with a key (launch, announcement, or update)

```
To: pip@pipplays.example
Type: youtube
Beat: launch
Subject: Pumpkin Patch: your Moonstone Island run, but the crops walk away (Steam key inside)

Hi Pip,

Your Moonstone Island series last month is why I am writing. Pumpkin Patch is a cozy farming
game where your pumpkins grow legs at night, and you herd them to market before sunrise.

Status: out on Steam on 12 March. Embargo: none, post whenever you like.
Steam key: <key>

You can stream, record, and monetize videos. The music is ours and safe. Please mention that
the key was free.

Steam: https://store.steampowered.com/app/000000/?utm_source=youtube&utm_medium=video&utm_campaign=launch&utm_content=pip_plays
Press kit with GIFs: <press kit URL>

Thanks,
Ana, designer at Gourd Games
```

What it does not say: "Would you like a key?", "Reply if you are interested", or "Let me know
and I will send one". The key is already there.

## 4. Demo or Next Fest email (no key)

A public demo needs no key. Say how long the demo is and where it ends, so the creator can plan
one video. Valve starts Press Preview 11 days before each Next Fest, and the demo must be
submitted for review 5 weeks before the fest to be live for it.

```
To: pip@pipplays.example
Type: youtube
Beat: nextfest
Subject: Pumpkin Patch demo: 40 minutes of cozy farming, live for Next Fest

Hi Pip, the free Pumpkin Patch demo is live on Steam now, through Next Fest. Anyone can play it,
no key needed. It covers the first three nights, about 40 minutes, and ends at the first market
day. You can stream, record, and monetize videos.

Demo: https://store.steampowered.com/app/000000/?utm_source=youtube&utm_medium=video&utm_campaign=nextfest&utm_content=pip_plays

Ana, Gourd Games
```

## 5. Direct message

Use email when the channel lists one. A DM is for a creator with no business email whose DMs are
open. TikTok allows one message request to a person who does not follow you, and no second try
if they ignore it, so keep it short. Ask where to send the key, then send the full email.

```
To: https://www.tiktok.com/@cozypip
Type: tiktok
Channel: dm
Hi! I make Pumpkin Patch, a cozy farming game (Steam, 12 March). You posted about Moonstone
Island, so I think it fits. Where can I email you a Steam key?
```

On Twitch, a Whisper from the user's own account goes to the verified channel, so it can carry
the key: "You streamed Moonstone Island, so here is a key: <key>".

## 6. The one follow-up

About a week after the first email, in the same thread, with one new fact and an easy way out:

```
Subject: Re: <first subject>

Hi Pip, one update: the launch trailer is out (<YouTube URL>). The key in my first email still
works. If the game is not a fit for your channel, no reply is needed.
Ana
```

## 7. Countdown and embargo reminders

Only to creators who said yes or activated the key. One line each, on the dates in `plan.md`:

- 7 days before: "Pumpkin Patch launches in a week, on 12 March at 17:00 UTC."
- 3 days before: "Three days to go. The embargo lifts on 10 March at 17:00 UTC, the same time
  for every creator and outlet."
- 1 day before: "Tomorrow at 17:00 UTC. Thank you for playing."
- The day of: "Pumpkin Patch is out now. Your key still works: <tagged link>."

## 8. Thank you after coverage

Within a few days of the video. Name one moment from it, say where you shared it, and keep any
offer optional. For a giveaway, ask how many keys they need before you send any.

```
Hi Pip, thank you for the Pumpkin Patch video. The pumpkin stampede on night three made our
whole team laugh. We shared it in our Steam news and on Discord, with credit. If you want the
May update early, tell me.
Ana
```

## 9. Paid sponsorship enquiry

Ask for the rate, the dates, and the audience. State the disclosure in the first email. Never
tie payment to a review or a positive opinion. Price the reply with
[paid-deals.md](paid-deals.md) before you agree.

```
To: pip@pipplays.example
Type: youtube
Beat: paid
Subject: Paid sponsorship enquiry: Pumpkin Patch (cozy farming)

Hi Pip, we want to sponsor one video on Pumpkin Patch, out on Steam on 12 March. Your viewers
watch cozy farming games, which is why we ask you. Please send your rate for one dedicated video
and your free dates in March. What we ask: an honest video, the paid promotion label, and our
tracked link in the description. What we do not ask: a good opinion or a Steam review.

Steam: https://store.steampowered.com/app/000000/?utm_source=youtube&utm_medium=video&utm_campaign=launch&utm_content=pip_plays
Ana, Gourd Games
```

## 10. Reply to a key request from someone you do not know

Never send a key to an address you did not find on the channel. Unsolicited requests are mostly
resellers (60 Mistakes, mistake 37). If the channel looks real, ask once:

```
Hi, thanks for your interest in Pumpkin Patch. We check each request: please write again from
the business email on your channel's About page, and link one recent video. Then I will send
one key.
```

## 11. AI drafts

An AI tool can draft the hook and the facts from your press kit. You write the first line, from
a video you watched, and you send each email. Give it only facts and these rules:

```
Write 3 versions of a cold email to [creator name], who posted a video of
[similar game] on [date]. Use only these facts: [game], [genre], [hook],
[release date], [tagged Steam link], [my note on their video]. Rules: body
under 300 characters, one sentence on the game, a line "Steam key: <key>",
a line that they can stream and monetize, a line asking them to mention the
key was free. No hype words, no claims I did not give you.
```
