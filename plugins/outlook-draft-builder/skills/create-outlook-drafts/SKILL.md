---
name: create-outlook-drafts
description: >
  This skill should be used when the user asks to "create an email for Outlook",
  "draft these emails", "make Outlook drafts", "give me email links I can click",
  "prepare emails I can review and send", or gives one or more recipients, subjects
  and bodies and wants them ready to open in Outlook for Mac, review and send.
  Also used when the user asks to "create a meeting invite", "schedule a meeting
  in Outlook", "send an invite to…", "create an event with these attendees", or
  wants meeting links they can click to open a filled-in Outlook meeting.
  Handles a single email or meeting, or a list (pasted, or from a CSV/Excel file).
metadata:
  version: "0.3.0"
---

# Create Outlook drafts

Two kinds of output, both shown as clickable links in the chat:

- **Emails** (steps 1–4 below): `mailto:` links that open Outlook for Mac with a new message filled in.
- **Meetings** (section "Meetings" at the end): Outlook on the web links that open a new meeting filled in (attendees, subject, date and time, agenda). The user adds a Teams link if wanted and clicks Send.

If the user asks for an "event", "invite" or "meeting", follow **Meetings**. Never use `.ics` files for invites: they only import an event into a calendar and can't be sent.

Turn the emails the user describes into `mailto:` links. Clicking a link in the chat opens Outlook for Mac with a new message already filled in (To, Cc, Bcc, Subject, body). The user reviews it and clicks Send.

Never send anything. This skill only prepares emails; the user sends them from Outlook.

## 1. Collect the emails

For each email gather:

| Field | Required | Notes |
|---|---|---|
| to | yes | one or more addresses |
| subject | yes | |
| body | yes | plain text; keep the user's wording and line breaks |
| cc, bcc | no | |

- Accept a single email, a pasted list, or an attached CSV/Excel file (map its columns to the fields above; ask only if a required column can't be identified).
- If the user gives the gist instead of the body, draft the body, then show it and confirm before building the links.
- If any email is missing a required field, ask for it in one short question covering all gaps.
- Do not invent recipient addresses.
- If the user names a sending account: mailto links can't set it. Outlook uses its default account, and the user can switch it in the From field before sending. Say this once in a single line. If they need the account preset, use the fallback in step 4.

## 2. Build the links

1. Write the emails as a JSON list to a scratch file, e.g. `emails.json`:
   ```json
   [{"to": "a@x.com", "cc": "", "bcc": "", "subject": "Hello", "body": "Hi,\n\nThanks.\n\nJane"}]
   ```
2. Run the bundled script from this skill's `scripts/` folder (the skill's base directory is shown when it loads):
   ```bash
   python3 "<skill-dir>/scripts/make_links.py" emails.json
   ```
   It prints one JSON line per email with `to`, `cc`, `subject`, `link` and `too_long`, and exits non-zero naming any email that is missing a field. Fix and rerun if it reports errors.
3. Copy each `link` value exactly as printed. Never hand-edit or re-encode it.

## 3. Show the links

Reply with a numbered list, one line per email. Use the recipient and subject as the link text, and the printed `link` as the target:

```
1. [To: a@x.com — Hello](mailto:a@x.com?subject=Hello&body=...)
2. [To: b@y.com, Cc: c@z.com — Follow-up](mailto:b@y.com?cc=...)
```

Then one line: "Click a link to open the email in Outlook, review it, then click Send."

Do not paste the full bodies back unless the user asks; they will see them in Outlook.

If a link doesn't open Outlook (Apple Mail or nothing opens), tell the user to make Outlook the default mail app: in Outlook, **Outlook → Settings → General → Default email reader**, or in Apple Mail, **Mail → Settings → General → Default email reader**.

## 4. Fallback: Outlook template file

Use this only when an email's link is `too_long` (long bodies can be cut off), when the user needs a specific sending account preset, or when they ask for a file:

1. Add `"from": "Name <address>"` if needed, then run:
   ```bash
   python3 "<skill-dir>/scripts/make_emltpl.py" emails.json "<output-folder>"
   ```
   This writes one `.emltpl` file per email (Outlook for Mac's template format), with the body as rich text.
2. Save the files to a folder on the user's Mac, e.g. `~/Downloads/Outlook Drafts/<YYYY-MM-DD_HHMM>/`. Write there directly if the folder is connected; otherwise copy with `device_commit_files` (requesting access to `~/Downloads` if needed); if the Mac can't be reached, zip the files and send the zip.
3. Tell the user to open each file in Outlook with **File → New → Mail From Template**, or by double-clicking it in Finder, then review and send.

## Meetings

Clicking a meeting link opens Outlook on the web (outlook.office.com) with a new meeting filled in. The user turns on Teams if wanted, reviews, and clicks Send. Never send anything.

### Collect the meetings

| Field | Required | Notes |
|---|---|---|
| attendees | yes | one or more addresses |
| subject | yes | |
| start | yes | local date and time; resolve "tomorrow 10am" etc. to `YYYY-MM-DD HH:MM` using today's date |
| end or duration_minutes | no | default 30 minutes |
| timezone | no | IANA name; use the user's time zone (from the conversation or system context). Ask only if unknown |
| body | no | agenda or message; plain text, line breaks kept |
| location | no | a room or address; leave empty when the meeting will be on Teams |

Ask once, in one short question, for anything required that is missing. Confirm the resolved date and time in the reply (e.g. "Mon Nov 23, 10:00–10:30").

### Build and show the links

1. Write the meetings as a JSON list to a scratch file, e.g. `meetings.json`:
   ```json
   [{"attendees": "a@x.com, b@y.com", "subject": "Kickoff", "start": "2026-11-23 10:00", "duration_minutes": 30, "timezone": "America/Toronto", "body": "Agenda:\n- Scope\n- Next steps"}]
   ```
2. Run:
   ```bash
   python3 "<skill-dir>/scripts/make_meeting_links.py" meetings.json
   ```
   It prints one JSON line per meeting with `attendees`, `subject`, `start_local`, `end_local` and `link`, and exits non-zero naming any invalid meeting (missing field, unreadable date, end before start). Fix and rerun.
3. Copy each `link` exactly as printed. Never hand-edit or re-encode it.
4. Reply with a numbered list, one line per meeting:
   ```
   1. [Kickoff — Mon Nov 23, 10:00–10:30 — a@x.com, b@y.com](https://outlook.office.com/calendar/0/action/compose?...)
   ```
   Then one line: "Click a link to open the meeting in Outlook, turn on Teams if needed, review, then click Send."

If a link opens Outlook but the fields are empty, the user is probably signed out: tell them to sign in to outlook.office.com and click the link again.

Meeting links need a Microsoft 365 work or school account (outlook.office.com). Recurring meetings aren't supported by the link; tell the user to set the recurrence in Outlook before sending.
