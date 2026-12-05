#!/usr/bin/env python3
"""Check drafted game marketing emails, for the email-sequence skill.

Reads one or more email drafts (Markdown or plain text). Each draft starts with a
"Subject:" line. Several drafts can share one file when separated by a line "---".

Fails (exit 1) when a draft has no subject, a subject longer than --max-subject
characters, no unsubscribe text, or no postal address placeholder or line
(a line that starts with "Address:" or contains "{postal_address}").
Warns when a Steam store link has no utm_source or no utm_medium=email, when a draft
has more than one distinct link target besides unsubscribe and privacy links, when the
subject is in ALL CAPS or has more than one "!", and when the body is over --max-words.

Exit codes: 0 pass (warnings allowed), 1 a check failed, 2 the file could not be read.
"""
import argparse
import re
import sys
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

URL = re.compile(r"https?://[^\s)\]>\"']+")
UNSUB = re.compile(r"unsubscribe|opt[ -]?out|\{unsubscribe", re.I)
ADDRESS = re.compile(r"^\s*address:|\{postal_address\}", re.I | re.M)
ADMIN = re.compile(r"unsubscribe|privacy|preferences|\{", re.I)


def split_drafts(text):
    parts = [p.strip() for p in re.split(r"^-{3,}\s*$", text, flags=re.M)]
    return [p for p in parts if p]


def check_draft(draft, max_subject, max_words):
    fails, warns = [], []
    m = re.search(r"^\s*subject:\s*(.*)$", draft, re.I | re.M)
    subject = m.group(1).strip() if m else ""
    if not subject:
        fails.append("no 'Subject:' line")
    else:
        if len(subject) > max_subject:
            fails.append(f"subject is {len(subject)} characters, at most {max_subject}: {subject}")
        letters = [c for c in subject if c.isalpha()]
        if len(letters) > 3 and all(c.isupper() for c in letters):
            warns.append("subject is in ALL CAPS; spam filters and players dislike it")
        if subject.count("!") > 1:
            warns.append("subject has more than one '!'")
    if not UNSUB.search(draft):
        fails.append("no unsubscribe text or {unsubscribe} placeholder")
    if not ADDRESS.search(draft):
        fails.append("no postal address ('Address:' line or {postal_address} placeholder)")
    links = URL.findall(draft)
    targets = set()
    for href in links:
        if ADMIN.search(href):
            continue
        parts = urlsplit(href)
        targets.add(parts.netloc + parts.path.rstrip("/"))
        if "store.steampowered.com/app/" in href:
            query = parse_qs(parts.query)
            if "utm_source" not in query:
                warns.append(f"Steam link without utm_source: {href}")
            if query.get("utm_medium", [""])[0] != "email":
                warns.append(f"Steam link without utm_medium=email: {href}")
    if len(targets) > 1:
        warns.append(f"{len(targets)} different link targets; one ask per email works best: " + ", ".join(sorted(targets)))
    body = re.sub(r"^\s*subject:.*$", "", draft, flags=re.I | re.M)
    words = len(re.findall(r"[A-Za-z0-9']+", URL.sub("", body)))
    if words > max_words:
        warns.append(f"body is {words} words, over {max_words}; cut it or split it into two emails")
    return subject, fails, warns


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("files", nargs="+", help="email draft files (Markdown or text)")
    p.add_argument("--max-subject", type=int, default=60, help="longest subject allowed in characters (default 60)")
    p.add_argument("--max-words", type=int, default=400, help="body length that triggers a warning (default 400)")
    args = p.parse_args()
    total_fails = total_warns = drafts = 0
    for name in args.files:
        try:
            text = Path(name).read_text(encoding="utf-8")
        except OSError as error:
            print(f"cannot read {name}: {error}", file=sys.stderr)
            return 2
        for i, draft in enumerate(split_drafts(text), 1):
            drafts += 1
            subject, fails, warns = check_draft(draft, args.max_subject, args.max_words)
            label = f"{name} #{i} ({subject[:40] or 'no subject'})"
            for line in fails:
                print(f"FAIL {label}: {line}")
            for line in warns:
                print(f"WARN {label}: {line}")
            total_fails += len(fails)
            total_warns += len(warns)
    print(f"check_email.py: {drafts} draft(s), {total_fails} failed, {total_warns} warning(s)")
    return 1 if total_fails else 0


if __name__ == "__main__":
    sys.exit(main())
