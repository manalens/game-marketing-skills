#!/usr/bin/env python3
"""Check an email signup form in a local HTML file, for the email-sequence skill.

Fails (exit 1) when the file has no form, no email field, more visible fields than
--max-fields (checkboxes do not count), a checkbox that is ticked by default, or no link to a privacy policy.
Warns when the button says only "Submit" or "Sign up", when no consent or opt-out text is
found, and when a Steam store link has no utm_source. With --app, also warns when no Steam
link to that app is on the page (the thank-you page or the form page needs one).

Exit codes: 0 pass (warnings allowed), 1 a check failed, 2 the file could not be read.
"""
import argparse
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

HIDDEN = {"hidden", "submit", "button", "reset", "image"}
GENERIC = {"submit", "sign up", "signup", "subscribe", "send", "ok", "go"}
CONSENT = re.compile(r"unsubscribe|opt[ -]?out|consent|privacy|any time|anytime", re.I)


class Form(HTMLParser):
    def __init__(self):
        super().__init__()
        self.forms = 0
        self.fields = []
        self.checked = []
        self.buttons = []
        self.links = []
        self.text = []
        self._button = None
        self._link = None

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if tag == "form":
            self.forms += 1
        elif tag in {"input", "select", "textarea"}:
            kind = a.get("type", "text").lower() if tag == "input" else tag
            if kind in {"submit", "button"} and a.get("value"):
                self.buttons.append(a["value"])
            if kind not in HIDDEN and kind != "checkbox":
                self.fields.append((kind, a.get("name", ""), a.get("id", "")))
            if kind == "checkbox" and "checked" in a:
                self.checked.append(a.get("name") or a.get("id") or "checkbox")
        elif tag == "button":
            self._button = []
        elif tag == "a":
            self._link = [a.get("href", ""), []]

    def handle_endtag(self, tag):
        if tag == "button" and self._button is not None:
            self.buttons.append(" ".join(self._button).strip())
            self._button = None
        elif tag == "a" and self._link is not None:
            self.links.append((self._link[0], " ".join(self._link[1]).strip()))
            self._link = None

    def handle_data(self, data):
        self.text.append(data)
        if self._button is not None:
            self._button.append(data.strip())
        if self._link is not None:
            self._link[1].append(data.strip())


def check(html, max_fields, app):
    form = Form()
    form.feed(html)
    fails, warns = [], []
    if not form.forms:
        fails.append("no <form> found")
    if not any(kind == "email" or "email" in (name + ident).lower() for kind, name, ident in form.fields):
        fails.append("no email field (type=email or a name with 'email')")
    if len(form.fields) > max_fields:
        fails.append(f"{len(form.fields)} visible fields, at most {max_fields}: " + ", ".join(n or k for k, n, _ in form.fields))
    for box in form.checked:
        fails.append(f"checkbox '{box}' is ticked by default; consent must be an active choice")
    if not any("privacy" in (href + text).lower() for href, text in form.links):
        fails.append("no link to a privacy policy")
    for label in form.buttons:
        if label.strip().lower() in GENERIC:
            warns.append(f"button says '{label}'; name the offer, for example 'Send me the demo key'")
    if not CONSENT.search(" ".join(form.text)):
        warns.append("no consent or opt-out text near the form (what they get, how often, unsubscribe any time)")
    steam = [href for href, _ in form.links if "store.steampowered.com/app/" in href]
    for href in steam:
        if "utm_source" not in parse_qs(urlsplit(href).query):
            warns.append(f"Steam link without utm_source: {href}")
    if app and not any(f"/app/{app}" in href for href in steam):
        warns.append(f"no Steam link to app {app}; add a tagged wishlist link to the page or the thank-you page")
    return fails, warns


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("html", help="the HTML file with the signup form")
    p.add_argument("--max-fields", type=int, default=2, help="most visible fields allowed (default 2: email and a name)")
    p.add_argument("--app", help="Steam App ID that the page links to with a wishlist link")
    args = p.parse_args()
    try:
        html = Path(args.html).read_text(encoding="utf-8")
    except OSError as error:
        print(f"cannot read {args.html}: {error}", file=sys.stderr)
        return 2
    fails, warns = check(html, args.max_fields, args.app)
    for line in fails:
        print(f"FAIL {line}")
    for line in warns:
        print(f"WARN {line}")
    print(f"check_signup.py: {len(fails)} failed, {len(warns)} warning(s)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
