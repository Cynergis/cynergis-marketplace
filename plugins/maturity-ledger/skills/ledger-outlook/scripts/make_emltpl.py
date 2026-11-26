#!/usr/bin/env python3
"""Build Outlook for Mac templates (.emltpl) from a JSON list of emails.

Usage:
    python3 make_emltpl.py <emails.json> <output_dir>

emails.json is a list (or a single object) with these keys:
    to       (required)  string or list of addresses
    subject  (required)  string
    body     (required)  plain text; blank lines start new paragraphs
    cc, bcc  (optional)  string or list of addresses
    from     (optional)  "Name <address>" or address; must be an account set up in Outlook

Opening a .emltpl in Outlook for Mac creates a new, editable message with these
fields filled in; saving or closing it puts it in that account's Drafts folder.

Prints one JSON line per file written: {"index", "subject", "to", "path"}.
"""
import json
import re
import sys
from email.message import EmailMessage
from html import escape
from pathlib import Path


def as_list(value):
    if value is None or value == "":
        return []
    if isinstance(value, str):
        value = re.split(r"[;,]", value)
    return [v.strip() for v in value if v and v.strip()]


def to_html(body):
    paragraphs = re.split(r"\n\s*\n", body.strip())
    parts = ["<p>" + escape(p).replace("\n", "<br>") + "</p>" for p in paragraphs]
    return (
        '<html><head><meta charset="utf-8"></head>'
        '<body style="font-family:Aptos,Calibri,Helvetica,sans-serif;font-size:12pt">'
        + "".join(parts)
        + "</body></html>"
    )


def slug(text, limit=40):
    s = re.sub(r"[^A-Za-z0-9]+", "-", text).strip("-").lower()
    return (s[:limit].rstrip("-")) or "email"


def build(item):
    missing = [k for k in ("to", "subject", "body") if not item.get(k)]
    if missing:
        raise ValueError(f"missing {', '.join(missing)}")
    msg = EmailMessage()
    if item.get("from"):
        msg["From"] = item["from"].strip()
    msg["To"] = ", ".join(as_list(item["to"]))
    if as_list(item.get("cc")):
        msg["Cc"] = ", ".join(as_list(item["cc"]))
    if as_list(item.get("bcc")):
        msg["Bcc"] = ", ".join(as_list(item["bcc"]))
    msg["Subject"] = item["subject"].strip()
    msg["X-Unsent"] = "1"
    body = item["body"].replace("\r\n", "\n")
    msg.set_content(body)
    msg.add_alternative(to_html(body), subtype="html")
    return msg


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    items = [data] if isinstance(data, dict) else data
    out = Path(sys.argv[2]).expanduser()
    out.mkdir(parents=True, exist_ok=True)
    errors = []
    width = max(2, len(str(len(items))))
    for i, item in enumerate(items, 1):
        try:
            msg = build(item)
        except ValueError as e:
            errors.append(f"email {i}: {e}")
            continue
        path = out / f"{i:0{width}d}-{slug(item['subject'])}.emltpl"
        path.write_bytes(bytes(msg))
        print(json.dumps({"index": i, "subject": item["subject"], "to": msg["To"], "path": str(path)}))
    if errors:
        print("ERRORS: " + "; ".join(errors), file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
