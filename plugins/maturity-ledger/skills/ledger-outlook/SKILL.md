---
name: ledger-outlook
description: This skill should be used when a consultant wants Maturity Ledger emails or meeting invites ready to open in Outlook, review and send themselves: "create the invites for the interviews", "send the invite for S03", "book the kickoff", "draft the evidence request email", "send the pre-reads", "chase the evidence", "email the follow-ups", "send the status note", "make Outlook drafts for the sessions", or any request to email or invite assessment stakeholders. It builds clickable Outlook links from Ledger data and logs each message in the Ledger. It never sends anything.
---

# Outlook emails and invites from the Maturity Ledger

There is no Outlook connector. This skill turns Ledger data into links: emails open as a filled-in new message in Outlook for Mac (`mailto:`), meetings open as a filled-in new meeting in Outlook on the web. The consultant reviews in Outlook and clicks Send. **Never send anything, and never claim a message was sent until the consultant says so.**

Follow the rules in `${CLAUDE_PLUGIN_ROOT}/skills/ledger-guide/SKILL.md`. Scripts are in `${CLAUDE_PLUGIN_ROOT}/skills/ledger-outlook/scripts/`.

## 1. Build the content from the Ledger

Pick the message type and read what it needs. Recipient addresses come only from `stakeholders` records (`email`) or from the consultant. Never invent an address; list anyone with no email and ask for it in one question.

| Message | Read | Recipients | Content |
|---|---|---|---|
| **Interview invite** (one per session) | `interview_sessions` (date, time, roles, attendees, questions), `stakeholders` with that session code, `list_questions` for the session's IDs | Stakeholders in the session; Cc the lead consultant if given | Subject `<Client or code name> AI-SDLC assessment – <code> <interview group>`; body: purpose (1–2 lines), topics in plain words (from the questions, not the IDs or anchors), what to bring (the session's evidence items), duration. Default 90 minutes unless the session says otherwise. |
| **Kickoff / readout / mid-point / workshop invite** | journey, `deliverables`, `stakeholders` | Sponsor and the audience named in the deliverable | Agenda from the deliverable's purpose. |
| **Session pre-read (D06)** | as for the invite | Same as the session | Half a page: why we are meeting, topics, what to bring. Send two working days ahead. |
| **Evidence request (D04)** | `evidence_items` not received | The client coordinator, or one email per owner role | Items grouped by owner role, readiness items first, each with "why it is asked"; a due date. |
| **Evidence chase** | `evidence_items` not received, `communications` for the first request | Same as the request | Short: what is still missing, readiness items flagged, new date. |
| **Follow-up chase** | `follow_ups` Open or Waiting | The stakeholder in `who_to_ask` | One email per person: each open item in plain words, the due date. |
| **Weekly status note (D09)** | journey, summary | Sponsor and coordinator | Built as in `ledger-journey`; no scores before the mid-point check. |

Write in the consultant's voice, short and plain, in English or French as the client works. Use the client's code name if the context items name one. Describe findings by role, never by name.

Show the drafts (recipients, subject, date and time, body) in one compact list and get a yes before building links. On a batch (e.g. all session invites), one approval covers the batch; list what it covers.

## 2. Build the links

**Emails:** write a JSON list to a scratch file, then run the script:
```json
[{"to": "a@client.com", "cc": "", "bcc": "", "subject": "…", "body": "Hi,\n\n…"}]
```
```bash
python3 "${CLAUDE_PLUGIN_ROOT}/skills/ledger-outlook/scripts/make_links.py" emails.json
```

**Meetings:** resolve dates to `YYYY-MM-DD HH:MM` in the consultant's time zone (from the session record or the conversation; ask only if unknown):
```json
[{"attendees": "a@client.com, b@client.com", "subject": "…", "start": "2026-12-08 10:00", "duration_minutes": 90, "timezone": "America/Toronto", "body": "…", "location": ""}]
```
```bash
python3 "${CLAUDE_PLUGIN_ROOT}/skills/ledger-outlook/scripts/make_meeting_links.py" meetings.json
```

Each script prints one JSON line per item with a `link`, and exits non-zero naming any invalid item. Fix and rerun. Copy each `link` exactly as printed; never hand-edit it. If `${CLAUDE_PLUGIN_ROOT}` is not set in the shell, use the skill's base directory shown when it loaded.

## 3. Show the links

A numbered list, one line each, recipients and subject as the link text:
```
1. [S01 Platform and security — Tue Dec 8, 10:00–11:30 — 3 attendees](https://outlook.office.com/calendar/0/action/compose?...)
2. [To: coordinator@client.com — Evidence request](mailto:…)
```
Then one line: "Click a link to open it in Outlook, add Teams if needed, review, then click Send. Tell me when they're sent and I'll update the Ledger."

Do not paste the bodies again; the consultant sees them in Outlook.

## 4. Log in the Ledger

- When the links are built, create one `communications` record per message: direction out, channel Email (or Meeting for invites), counterpart, subject, status **Draft**, related (session code, "Evidence request", follow-up question ID).
- When the consultant says a message was sent, update its record to status **Sent** with `sent_on`. For invites, also set the session's status to **Booked** and fill `meeting_link` if the consultant pastes the Teams link. For an evidence request or a chase, add the date to the relevant items' notes.
- When the consultant reports a reply, set the record to Replied and act on it (evidence received, follow-up closed) through the other skills.

## Fallbacks and troubleshooting

- **Long bodies** (`too_long: true`, e.g. a full evidence request), or a specific sending account needed: build an Outlook template instead with `make_emltpl.py emails.json <folder>`. Add `"from": "Name <address>"` to preset the account. Save the `.emltpl` files to `~/Downloads/Outlook Drafts/<YYYY-MM-DD_HHMM>/` on the Mac (write directly if the folder is connected; otherwise use `device_commit_files`, requesting access to `~/Downloads` if needed; if the Mac can't be reached, zip and send the files). The consultant opens each one by double-clicking it or with **File → New → Mail From Template**.
- **Sending account:** `mailto:` links use Outlook's default account. Say so once; the consultant can switch the From field.
- **Wrong mail app opens:** make Outlook the default (Outlook → Settings → General → Default email reader).
- **Meeting opens empty:** sign in to outlook.office.com, then click again. Meeting links need a Microsoft 365 work account. For recurrence (e.g. the Friday status call), say to set it in Outlook before sending.
- Never produce `.ics` files for invites: they import an event and cannot be sent to attendees.
