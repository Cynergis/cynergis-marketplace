# Outlook Draft Builder

Ask Claude for one email or a whole list. Give the recipient, subject and body for each; Cc and Bcc are optional. Claude replies with one link per email. Click a link and Outlook for Mac opens a new message, already filled in. Review it and click Send.

**Examples**
- "Draft an Outlook email to sam@acme.com, subject 'Kickoff', body: …"
- "Create Outlook emails for everyone in this spreadsheet."

**Requirements**: Outlook for Mac set as the default mail app. Nothing is ever sent by Claude.

**Limits**
- Links open in Outlook's default sending account; switch it in the From field if needed.
- Bodies are plain text. Very long emails, or emails that must come from a specific account, are delivered instead as Outlook template files (`.emltpl`) to open with File → New → Mail From Template.
- No attachments; add them in Outlook before sending.

## Install

```
/plugin marketplace add Cynergis/cynergis-marketplace
/plugin install outlook-draft-builder@cynergis-marketplace
```
