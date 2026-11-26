#!/usr/bin/env python3
"""Turn a JSON list of emails into mailto: links that open in Outlook for Mac.

Usage:
    python3 make_links.py <emails.json>

emails.json is a list (or a single object) with these keys:
    to       (required)  string or list of addresses
    subject  (required)  string
    body     (required)  plain text; line breaks are kept
    cc, bcc  (optional)  string or list of addresses

Prints one JSON line per email:
    {"index", "to", "cc", "subject", "link", "length", "too_long"}
too_long is true when the link exceeds MAX_LEN characters; such links may be
cut off by the mail app, so offer a .emltpl file for that email instead
(make_emltpl.py). Exits non-zero, naming the emails, if any are missing a
required field.
"""
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

MAX_LEN = 2000


def as_list(value):
    if value is None or value == "":
        return []
    if isinstance(value, str):
        value = re.split(r"[;,]", value)
    return [v.strip() for v in value if v and v.strip()]


def enc(text):
    return quote(text, safe="")


def build(item):
    missing = [k for k in ("to", "subject", "body") if not item.get(k)]
    if missing:
        raise ValueError(f"missing {', '.join(missing)}")
    to = as_list(item["to"])
    cc = as_list(item.get("cc"))
    bcc = as_list(item.get("bcc"))
    body = item["body"].replace("\r\n", "\n")  # %0A line breaks: tested in Outlook for Mac
    params = []
    if cc:
        params.append("cc=" + enc(",".join(cc)))
    if bcc:
        params.append("bcc=" + enc(",".join(bcc)))
    params.append("subject=" + enc(item["subject"].strip()))
    params.append("body=" + enc(body))
    link = "mailto:" + quote(",".join(to), safe="@,+") + "?" + "&".join(params)
    return to, cc, link


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    items = [data] if isinstance(data, dict) else data
    errors = []
    for i, item in enumerate(items, 1):
        try:
            to, cc, link = build(item)
        except ValueError as e:
            errors.append(f"email {i}: {e}")
            continue
        print(json.dumps({
            "index": i, "to": ", ".join(to), "cc": ", ".join(cc),
            "subject": item["subject"].strip(), "link": link,
            "length": len(link), "too_long": len(link) > MAX_LEN,
        }, ensure_ascii=False))
    if errors:
        print("ERRORS: " + "; ".join(errors), file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
