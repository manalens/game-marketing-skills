#!/usr/bin/env python3
"""Check creator pitch drafts written by the creator-outreach skill. Never sends anything.

Reads every <utm_content>.md file in the folder you give (default marketing/outreach/creators),
except plan.md. Each file has To:, Type:, and Subject: lines, the first email, and an optional
"## Follow-up" section. Type is youtube, twitch, tiktok, curator, or aggregator.

Fails (exit 1) when:
  - To:, Type:, or Subject: is missing, or Type is unknown;
  - the first email to a youtube, twitch, or tiktok creator has no "<key>" placeholder line
    (the key goes in the first email, so the creator never has to ask: 60 Mistakes, mistake 38);
  - any part asks the creator to reply or ask for a key ("reply and I will send a key",
    "would you like a key", "let me know if you want a key", "request a key");
  - a real-looking Steam key (XXXXX-XXXXX-XXXXX) is pasted in;
  - a curator draft has a key (curators get copies through Curator Connect);
  - the first email to a youtube, twitch, or tiktok creator has no streaming permission line
    (stream or record, plus monetize) or no disclosure line (the key was free);
  - a store.steampowered.com link does not carry utm_content equal to the file name, or a
    youtube, twitch, or tiktok first email has no Steam link at all;
  - the first email body is over --max-chars characters (default 900);
  - there is more than one "## Follow-up" section.

Warns, without failing (unless --strict), when the first email body is over --warn-chars
characters (default 450). One cold email that worked was 289 characters.
"""
import argparse
import re
import sys
from pathlib import Path
from urllib.parse import parse_qs, urlparse

TYPES = {"youtube", "twitch", "tiktok", "curator", "aggregator"}
NEEDS_KEY = {"youtube", "twitch", "tiktok"}
STEAM_KEY = re.compile(r"\b[A-Z0-9]{5}-[A-Z0-9]{5}-[A-Z0-9]{5}\b")
KEY_LINE = re.compile(r"<key>", re.I)
ASKS_FOR_KEY = re.compile(
    r"reply\b[^.\n]{0,40}\bkey"
    r"|\b(?:would|do) you (?:like|want)\b[^.\n]{0,30}\bkey"
    r"|let me know if you(?:'d| would)? (?:like|want)\b[^.\n]{0,30}\bkey"
    r"|\b(?:request|ask for) a key"
    r"|\binterested in a key"
    r"|\bkey on request",
    re.I,
)
STREAM = re.compile(r"\b(?:stream|record)", re.I)
MONEY = re.compile(r"\bmoneti[sz]e|\bearn money|\bmake money", re.I)
DISCLOSE = re.compile(r"\bdisclos|\b(?:mention|say|note)\b[^.\n]{0,40}\bfree\b", re.I)
STEAM_LINK = re.compile(r"https?://store\.steampowered\.com/\S+", re.I)
HEADER = re.compile(r"^(To|Type|Subject):\s*(.*)$", re.M)


def check_file(path, max_chars, warn_chars):
    errs, warns = [], []
    text = path.read_text(encoding="utf-8")
    slug = path.stem
    head = dict((k.lower(), v.strip()) for k, v in HEADER.findall(text))
    for field in ("to", "type", "subject"):
        if not head.get(field):
            errs.append(f"no {field.capitalize()}: line")
    kind = head.get("type", "").lower()
    if kind and kind not in TYPES:
        errs.append(f"Type {kind} is not one of {', '.join(sorted(TYPES))}")

    parts = re.split(r"^## Follow-up\s*$", text, flags=re.M | re.I)
    if len(parts) > 2:
        errs.append("more than one follow-up: send one, with news")
    first = HEADER.sub("", parts[0]).strip()

    if STEAM_KEY.search(text):
        errs.append("a real-looking Steam key is pasted in: write <key>, and paste keys only into the email you send")
    m = ASKS_FOR_KEY.search(text)
    if m:
        errs.append(f'asks the creator to reply for a key ("{m.group(0)}"): put the key in the first email instead')
    if kind in NEEDS_KEY:
        if not KEY_LINE.search(first):
            errs.append("the first email has no <key> line: send the key with the pitch, do not make the creator ask")
        if not (STREAM.search(first) and MONEY.search(first)):
            errs.append("no streaming line: say they can stream, record, and monetize videos without asking")
        if not DISCLOSE.search(first):
            errs.append("no disclosure line: ask them to mention the key was free")
        if not STEAM_LINK.search(first):
            errs.append("no tagged Steam link in the first email")
    if kind == "curator" and KEY_LINE.search(text):
        errs.append("a curator draft has a key: curators get copies through Curator Connect")

    for link in STEAM_LINK.findall(text):
        tags = parse_qs(urlparse(link.rstrip(").,>")).query)
        if tags.get("utm_content", [""])[0] != slug:
            errs.append(f"Steam link without utm_content={slug}: {link}")

    n = len(first)
    if n > max_chars:
        errs.append(f"first email is {n} characters, over {max_chars}: cut it to the game, the key, and the link")
    elif n > warn_chars:
        warns.append(f"first email is {n} characters; one that worked was 289")
    return errs, warns


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("folder", nargs="?", default="marketing/outreach/creators", help="folder of <utm_content>.md drafts")
    p.add_argument("--max-chars", type=int, default=900, help="fail above this many characters in the first email (default 900)")
    p.add_argument("--warn-chars", type=int, default=450, help="warn above this many characters (default 450)")
    p.add_argument("--strict", action="store_true", help="fail on warnings too")
    args = p.parse_args()

    folder = Path(args.folder)
    files = sorted(f for f in folder.glob("*.md") if f.name != "plan.md") if folder.is_dir() else []
    if not files:
        sys.exit(f"no drafts found in {folder}")
    n_err = n_warn = 0
    for f in files:
        errs, warns = check_file(f, args.max_chars, args.warn_chars)
        for e in errs:
            print(f"{f.name}: {e}")
        for w in warns:
            print(f"{f.name}: warning: {w}")
        n_err += len(errs)
        n_warn += len(warns)
    if n_err or (args.strict and n_warn):
        print(f"\n{n_err} problem(s), {n_warn} warning(s) in {len(files)} draft(s)")
        sys.exit(1)
    print(f"ok: {len(files)} draft(s), {n_warn} warning(s)")


if __name__ == "__main__":
    main()
