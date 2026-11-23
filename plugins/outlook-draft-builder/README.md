# Outlook Draft Builder

Ask Claude for emails or meeting invites, one or a whole list. Claude replies with one link per item. Click a link, review, send. Claude never sends anything.

## Emails

Give the recipient, subject and body (Cc and Bcc optional). Each link opens Outlook for Mac with a new message filled in.

- "Draft an Outlook email to sam@acme.com, subject 'Kickoff', body: …"
- "Create Outlook emails for everyone in this spreadsheet."

Requires Outlook for Mac as the default mail app. Emails open in Outlook's default sending account; switch the From field if needed. Bodies are plain text. Very long emails, or emails that must come from a specific account, come as Outlook template files (`.emltpl`) instead.

## Meetings

Give the attendees, subject, date and time (and optionally length, agenda, location). Each link opens Outlook on the web with a new meeting filled in; turn on Teams if needed and click Send.

- "Create a meeting invite for sam@acme.com and lee@acme.com tomorrow at 10 for 45 minutes, subject 'Scope review', agenda: …"

Requires a Microsoft 365 work account, signed in to outlook.office.com. Set recurrence in Outlook if needed.

## Limits

No attachments: add them in Outlook, or put a OneDrive/SharePoint link in the body.

## Install

```
/plugin marketplace add Cynergis/cynergis-marketplace
/plugin install outlook-draft-builder@cynergis-marketplace
```
