# Maturity Ledger plugin

Lets Claude (in Claude Desktop chat, Cowork or Claude Code) run an AI in the SDLC maturity assessment held in the **Maturity Ledger by Cynergis**: start it, walk the eight-week journey, process interviews into proposed scores, close out gaps, readiness and recommendations, and answer questions about the method and the tool.

## Requirements

The **Maturity Ledger by Cynergis** connector must be connected to the Claude account. All reads and writes go through it; the plugin keeps no local copy of assessment data.

## Install

From the private Cynergis marketplace (needs access to the Cynergis GitHub organization):

```
/plugin marketplace add Cynergis/cynergis-marketplace
/plugin install maturity-ledger@cynergis-marketplace
```

For Claude Code on its own (outside Claude Desktop/Cowork), add the Ledger's MCP server to Claude Code (`claude mcp add --transport http maturity-ledger <server URL>`), or add a `.mcp.json` to this plugin with that URL.

## Start with "Hi Ledger"

Address the plugin as **Ledger** ("Hi Ledger", "Ledger, where are we?", or `/ledger`). That activates this plugin for the conversation, shows your clients and where each active assessment stands, and offers the next actions. Assessment requests then stay with this plugin rather than other assessment or Outlook plugins.

## Skills

| Skill | Use it for |
|---|---|
| `ledger` | Entry point: "Hi Ledger". Takes ownership of the conversation, orients, routes |
| `ledger-guide` | How the Ledger and the method work, the tool map, the rules; answers questions and routes to the other skills |
| `ledger-start` | Create the assessment; charter, outcomes, context, stakeholders, evidence request |
| `ledger-journey` | Where things stand, what's next, guided mode, interview planning and preparation, evidence and follow-up chasing, weekly status note |
| `ledger-process-session` | Transcript or notes → proposed levels, follow-ups, evidence; consultant confirmation |
| `ledger-outlook` | Interview and workshop invites, pre-reads, evidence requests and chases, follow-up chases and status notes, built from Ledger data as links that open in Outlook to review and send; logged in the Ledger's communications |
| `ledger-close-out` | Calibration, gap decisions, readiness (MVR) note, recommendations and roadmap, KPI baselines, report, readout, comparison with an earlier assessment |

## Ground rules built in

- Claude writes proposed levels; only the consultant confirms levels.
- Evidenced only when the thing itself was seen.
- Nothing is ever sent: emails open in Outlook for Mac, invites in Outlook on the web (Microsoft 365 account), and the consultant clicks Send. Long emails fall back to Outlook template files.
- Deletions, access changes and bulk overwrites are confirmed first.
- Global library and template tools are admin-only and used only on explicit request.

## Try it

- "Hi Ledger"
- "Ledger, what can you see?"
- "Where are we on the Acme baseline assessment?"
- "Guide me through the next step."
- "Here is the transcript of S01 — process it."
- "Create the Outlook invites for all booked sessions."
- "Draft the evidence chase emails."
- "Decide the gaps with me and draft the readiness note."
