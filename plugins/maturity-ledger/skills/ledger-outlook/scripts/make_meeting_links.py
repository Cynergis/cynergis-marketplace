#!/usr/bin/env python3
"""Turn a JSON list of meetings into Outlook on the web links that open a
new, filled-in meeting ready to review and send.

Usage:
    python3 make_meeting_links.py <meetings.json>

meetings.json is a list (or a single object) with these keys:
    attendees  (required)  string or list of addresses
    subject    (required)  string
    start      (required)  local date and time, e.g. "2026-11-23 10:00"
    end        (optional)  local date and time; or give duration_minutes
    duration_minutes (optional, default 30)
    timezone   (optional)  IANA name, e.g. "America/Toronto" (default: UTC)
    body       (optional)  plain text agenda/message; line breaks are kept
    location   (optional)  e.g. a room; leave empty if Teams will be added

Prints one JSON line per meeting:
    {"index", "attendees", "subject", "start_local", "end_local", "link", "length", "too_long"}
Exits non-zero, naming the meetings, if any are invalid.
"""
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import quote
from zoneinfo import ZoneInfo

BASE = "https://outlook.office.com/calendar/0/action/compose"
MAX_LEN = 6000


def as_list(value):
    if value is None or value == "":
        return []
    if isinstance(value, str):
        value = re.split(r"[;,]", value)
    return [v.strip() for v in value if v and v.strip()]


def parse_local(text, tz):
    text = text.strip().replace("T", " ")
    for fmt in ("%Y-%m-%d %H:%M", "%Y-%m-%d %H:%M:%S"):
        try:
            return datetime.strptime(text, fmt).replace(tzinfo=tz)
        except ValueError:
            pass
    raise ValueError(f"can't read date/time '{text}' (use YYYY-MM-DD HH:MM)")


def utc(dt):
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def build(item):
    missing = [k for k in ("attendees", "subject", "start") if not item.get(k)]
    if missing:
        raise ValueError(f"missing {', '.join(missing)}")
    tz = ZoneInfo(item.get("timezone") or "UTC")
    start = parse_local(item["start"], tz)
    if item.get("end"):
        end = parse_local(item["end"], tz)
    else:
        end = start + timedelta(minutes=int(item.get("duration_minutes") or 30))
    if end <= start:
        raise ValueError("end is not after start")
    attendees = as_list(item["attendees"])
    params = [
        ("rru", "addevent"),
        ("path", "/calendar/action/compose"),
        ("subject", item["subject"].strip()),
        ("to", ",".join(attendees)),
        ("startdt", utc(start)),
        ("enddt", utc(end)),
    ]
    if item.get("location"):
        params.append(("location", item["location"].strip()))
    if item.get("body"):
        params.append(("body", item["body"].replace("\r\n", "\n")))
    link = BASE + "?" + "&".join(f"{k}={quote(v, safe='')}" for k, v in params)
    return attendees, start, end, link


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    items = [data] if isinstance(data, dict) else data
    errors = []
    for i, item in enumerate(items, 1):
        try:
            attendees, start, end, link = build(item)
        except (ValueError, KeyError) as e:
            errors.append(f"meeting {i}: {e}")
            continue
        print(json.dumps({
            "index": i, "attendees": ", ".join(attendees),
            "subject": item["subject"].strip(),
            "start_local": start.strftime("%a %b %d, %Y %H:%M"),
            "end_local": end.strftime("%H:%M"),
            "link": link, "length": len(link), "too_long": len(link) > MAX_LEN,
        }, ensure_ascii=False))
    if errors:
        print("ERRORS: " + "; ".join(errors), file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
