#!/usr/bin/env python3
"""Score and rank a creator list for the creator-outreach skill. Never contacts anyone.

Reads marketing/outreach/creators/list.csv (or the path you give), one row per creator:

  creator, platform, channel_url, similar_games, uploads_30d, subscribers, median_views,
  similar_game_views, language, contact_route, utm_content, status

  similar_games       how many of your 5 to 10 similar games the creator covered
  uploads_30d         videos or streams in the last 30 days
  subscribers         YouTube subscribers, Twitch followers, or TikTok followers
  median_views        median views of the last 10 videos (Twitch: average viewers)
  similar_game_views  views of their best recent video of a similar game (empty if none)
  contact_route       business_email, platform (Keymailer, Lurkit), dm, or none
  status              todo, pitched, key_sent, live, declined, skipped

Scores 0, 1, or 2 on five checks (our practice, from the Manalens creator list guide):

  genre fit       0 similar games: 0;  1: 1;  2 or more: 2
  recent uploads  0 in 30 days: 0;  1 to 3: 1;  4 or more (weekly): 2
  views per video median below 1% of subscribers: 0;  1% to 5%: 1;  5% or more: 2
  genre views     similar_game_views / median_views below 0.8: 0;  0.8 to 1.2: 1;  above 1.2: 2
  contact route   none: 0;  dm or platform: 1;  business_email: 2

Size band from subscribers: small under 10,000 (tier C), mid 10,000 to 100,000 (tier B),
large 100,000 to 1,000,000 and very large above (tier A).

Writes a ranked Markdown plan (--out, default marketing/outreach/creators/ranked.md): tier C
first, then B, then A, each by score, cut into weekly waves of --wave-size (default 15).
Rows with no contact route, no similar game, or a score under --min-score (default 4) go to
"Drop or check again".

Fails (exit 1) when a required column is missing, a number is not a whole number, a
utm_content is empty, not lower case with underscores, or used twice, or a status is unknown.
"""
import argparse
import csv
import re
import sys
from pathlib import Path

REQUIRED = ["creator", "platform", "channel_url", "similar_games", "uploads_30d", "subscribers",
            "median_views", "similar_game_views", "language", "contact_route", "utm_content", "status"]
ROUTES = {"business_email": 2, "platform": 1, "dm": 1, "none": 0}
STATUSES = {"todo", "pitched", "key_sent", "live", "declined", "skipped"}
SLUG = re.compile(r"^[a-z0-9]+(_[a-z0-9]+)*$")
NUMBERS = ["similar_games", "uploads_30d", "subscribers", "median_views"]


def band(subs):
    if subs < 10_000:
        return "small", "C"
    if subs < 100_000:
        return "mid", "B"
    if subs < 1_000_000:
        return "large", "A"
    return "very large", "A"


def score(row):
    games, uploads, subs, median = (row[k] for k in NUMBERS)
    genre = 0 if games == 0 else 1 if games == 1 else 2
    recent = 0 if uploads == 0 else 1 if uploads <= 3 else 2
    share = median / subs if subs else 0
    views = 0 if share < 0.01 else 1 if share < 0.05 else 2
    gv = row["similar_game_views"]
    if gv is None or not median:
        genre_views = 0
    else:
        ratio = gv / median
        genre_views = 0 if ratio < 0.8 else 1 if ratio <= 1.2 else 2
    contact = ROUTES[row["contact_route"]]
    return {"genre": genre, "recent": recent, "views": views, "genre_views": genre_views, "contact": contact}


def load(path):
    errs, rows = [], []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing = [c for c in REQUIRED if c not in (reader.fieldnames or [])]
        if missing:
            return [f"missing columns: {', '.join(missing)}"], []
        seen = set()
        for n, raw in enumerate(reader, start=2):
            row = {k: (v or "").strip() for k, v in raw.items() if k}
            where = f"row {n} ({row.get('creator') or 'no name'})"
            for k in NUMBERS:
                if not row[k].replace(",", "").isdigit():
                    errs.append(f"{where}: {k} must be a whole number, got '{row[k]}'")
                    row[k] = 0
                else:
                    row[k] = int(row[k].replace(",", ""))
            gv = row["similar_game_views"].replace(",", "")
            if gv and not gv.isdigit():
                errs.append(f"{where}: similar_game_views must be a whole number or empty")
            row["similar_game_views"] = int(gv) if gv.isdigit() else None
            row["contact_route"] = row["contact_route"].lower() or "none"
            if row["contact_route"] not in ROUTES:
                errs.append(f"{where}: contact_route must be one of {', '.join(ROUTES)}")
                row["contact_route"] = "none"
            if not SLUG.match(row["utm_content"]):
                errs.append(f"{where}: utm_content must be lower case with underscores")
            elif row["utm_content"] in seen:
                errs.append(f"{where}: utm_content {row['utm_content']} is used twice")
            seen.add(row["utm_content"])
            row["status"] = row["status"].lower() or "todo"
            if row["status"] not in STATUSES:
                errs.append(f"{where}: status must be one of {', '.join(sorted(STATUSES))}")
            rows.append(row)
    return errs, rows


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("csv", nargs="?", default="marketing/outreach/creators/list.csv", help="the creator list")
    p.add_argument("--out", default="marketing/outreach/creators/ranked.md", help="ranked plan to write")
    p.add_argument("--wave-size", type=int, default=15, help="creators per weekly wave (default 15)")
    p.add_argument("--min-score", type=int, default=4, help="drop rows below this score (default 4)")
    args = p.parse_args()

    if not Path(args.csv).is_file():
        sys.exit(f"no creator list at {args.csv}")
    errs, rows = load(args.csv)
    for e in errs:
        print(e)
    if errs:
        print(f"\n{len(errs)} problem(s) in {args.csv}")
        sys.exit(1)

    keep, drop = [], []
    for r in rows:
        r["checks"] = score(r)
        r["score"] = sum(r["checks"].values())
        r["band"], r["tier"] = band(r["subscribers"])
        if r["status"] in {"declined", "skipped", "live"}:
            continue
        reason = ("no published contact" if r["contact_route"] == "none"
                  else "no similar game covered" if r["similar_games"] == 0
                  else f"score {r['score']} under {args.min_score}" if r["score"] < args.min_score else None)
        (drop if reason else keep).append((r, reason))

    order = {"C": 0, "B": 1, "A": 2}
    keep.sort(key=lambda x: (order[x[0]["tier"]], -x[0]["score"], -x[0]["median_views"]))
    out = ["# Ranked creator list", "",
           f"From {args.csv}. Score 0 to 10 (genre fit, recent uploads, views per video, genre views, contact).",
           "Tiers by size: C small, B mid, A large. Pitch C first, then B, then A.", ""]
    for i in range(0, len(keep), args.wave_size):
        out += [f"## Wave {i // args.wave_size + 1}", "", "| Creator | Platform | Tier | Score | Median views | Genre views | Contact | utm_content |", "|---|---|---|---|---|---|---|---|"]
        for r, _ in keep[i:i + args.wave_size]:
            gv = f"{r['similar_game_views']:,}" if r["similar_game_views"] is not None else "none"
            out.append(f"| {r['creator']} | {r['platform']} | {r['tier']} ({r['band']}) | {r['score']} | {r['median_views']:,} | {gv} | {r['contact_route']} | {r['utm_content']} |")
        out.append("")
    if drop:
        out += ["## Drop or check again", "", "| Creator | Platform | Score | Why |", "|---|---|---|---|"]
        out += [f"| {r['creator']} | {r['platform']} | {r['score']} | {why} |" for r, why in drop]
        out.append("")
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text("\n".join(out), encoding="utf-8")
    tiers = {t: sum(1 for r, _ in keep if r["tier"] == t) for t in "CBA"}
    print(f"ok: {len(keep)} to pitch (C {tiers['C']}, B {tiers['B']}, A {tiers['A']}), {len(drop)} to drop or check, "
          f"{-(-len(keep) // args.wave_size) if keep else 0} wave(s); wrote {args.out}")


if __name__ == "__main__":
    main()
