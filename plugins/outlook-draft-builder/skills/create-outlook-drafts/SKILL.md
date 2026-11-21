---
name: create-outlook-drafts
description: >
  This skill should be used when the user asks to "create an email for Outlook",
  "draft these emails", "make Outlook drafts", "give me email links I can click",
  "prepare emails I can review and send", or gives one or more recipients, subjects
  and bodies and wants them ready to open in Outlook for Mac, review and send.
  Handles a single email or a list (pasted, or from a CSV/Excel file).
metadata:
  version: "0.2.0"
---

# Create Outlook drafts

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
