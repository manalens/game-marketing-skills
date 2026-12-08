# Paid creator deals

Start with free keys, and pay only when the numbers work. Most creator views of a successful game
are unpaid: Nick Lombardi estimated that only about 2% of all views of Clair Obscur:
Expedition 33 around launch were sponsored (claim, 2025). Every number below is one source's
estimate. Sources are in [sources.md](sources.md).

## 1. Price a quote

```
cost per thousand views = fee / (expected views / 1,000)
cost per wishlist       = cost per thousand views / wishlists per 1,000 views
value of the views      = expected views x value per view
```

- **Expected views:** the creator's median views of the last 10 videos, not their best video.
- **Wishlists per 1,000 views:** from your own past videos. Take the wishlist lift on the day of an
  organic video, divided by its views in the first days.
- **Value per view:** Oriol Cosp measured $0.01 to $0.04 per view from organic coverage of his own
  games (claim, 2025). None of the sponsorship offers he got broke even at $0.03 per view.

Example with made-up inputs: a $400 fee for a channel with a median of 10,000 views is $40 per
thousand views. At $0.03 per view, the views are worth about $300, so the deal loses about $100
unless it brings other creators or Steam visibility.

Published rates for scale, not a price list: Lombardi estimated $59 per thousand views on YouTube
Shorts and $423 on Twitch for one AAA-adjacent campaign (2025). Xsolla put small influencer rates
at $200 to $500 a placement (2021).

A study of top Twitch streamers in 2021 found that sponsored streams had a median return of about
minus 95% for most games. Lesser-known games from small publishers were the exception
(Morozov and Huang, via Kellogg Insight, 2024).

## 2. When a deal is worth it

- The creator covered games like yours, and those videos got views near their median.
- The price per expected view is below your own value per view.
- The video lands on a beat: demo launch, Next Fest, or launch week.
- No other creator video, sale, or festival lands in the same 3 days, so you can measure it.
- You can afford to lose the whole fee.

## 3. Deal shapes

| Shape | When |
|---|---|
| Flat fee for one video | A creator whose past videos of similar games you checked |
| Per hour streamed, with a cap | Twitch streams (Cosp) |
| Per view, at your own value per view | Creators who accept a performance deal |
| Revenue share or pay on completion | Platforms such as Lurkit Quests or Dare Drop |

Sources disagree on when to pay. Xsolla says pay after the work is done. Cosp suggests paying
upfront and giving up editorial control. Pick one and write it into the deal. When Cosp offered
45 fitting streamers half of the expected value, 6 replied: 1 accepted, and 1 offered to play for
free. Expect few yeses, and start with creators who already played your demo.

## 4. The brief

- The key or demo link, and the embargo date and time with a time zone.
- The creator's own tagged Steam link and creator code.
- Two or three facts about the game, not a script.
- The disclosure words for their country and the platform label to switch on.
- A contact for bugs during recording, and which music is safe to stream.

## 5. The contract terms

| Term | What to write |
|---|---|
| Deliverables | Format, length, platform, and number of posts |
| Dates | Go-live window and embargo time |
| Disclosure | The exact label and the platform setting |
| Payment | Flat, per hour with a cap, or per view, and when you pay |
| Tracking | Tagged link in the description or panel, code said on stream |
| Editorial freedom | The creator says what they think. No review required |
| Reuse | Whether you may clip the video for your own posts or ads |

Never tie payment to a review, a score, or a positive tone. Valve forbids asking for Steam reviews
in exchange for money, games, or other rewards.

## 6. Disclosure

A free key counts, not only money. Check each paid or keyed video yourself.

| Rule maker | What it asks |
|---|---|
| FTC (US) | Free products are a material connection. Disclose in words viewers understand, hard to miss, in audio and video when the claim is in both, and repeat it during a live stream. A platform label alone may not be enough |
| CMA (UK) | Gifts are labelled as ads even with no duty to post. Use ad, advert, or advertising, not #gifted or #sponsored |
| ASA (UK) | When you paid and had control (a script, a post time, an approval), it is an ad. "#ad" at the very start. "Sponsored" alone is not enough, and brands share responsibility |
| YouTube | Paid promotion setting, which adds a label at the start |
| Twitch | Branded Content tool for content made for something of value, goods included |
| TikTok | Commercial content disclosure, shown as Paid partnership |

The FTC orders in the Warner Bros. (2016), Machinima (2016), and CSGO Lotto (2017) cases all
required the same structure, which a small studio can copy: a signed acknowledgment of the
disclosure duty, a check of each video before payment, a second check later, and a way to hold
payment on a miss. This is not legal advice.

## 7. Monitoring routine

1. Send the one page disclosure duty with the brief, and keep the creator's written yes.
2. Check the video before it goes public, if the contract allows: the label is in the video, not
   only in the description.
3. After it goes live, open it on a phone. Check the platform label, the first caption line, and
   the first seconds.
4. Log the link, the date, and a screenshot in `marketing/outreach/coverage.csv`.
5. Ask for a fix on any miss, and hold payment until it is fixed if the contract says so.
6. Look again about a month after the last payment.
