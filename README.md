# Cynergis Marketplace

Claude plugins built by [Cynergis.ai](https://cynergis.ai).

## Install

This repo is private: you need access to the Cynergis GitHub organization, and GitHub credentials on your machine (for example `gh auth login`).

In Claude Code:

```
/plugin marketplace add Cynergis/cynergis-marketplace
/plugin install outlook-draft-builder@cynergis-marketplace
/plugin install maturity-ledger@cynergis-marketplace
```

## Plugins

| Plugin | What it does |
|---|---|
| [maturity-ledger](plugins/maturity-ledger) | Runs AI in the SDLC maturity assessments in the Maturity Ledger by Cynergis: say "Hi Ledger" to start. Needs the Maturity Ledger by Cynergis connector. |
| [outlook-draft-builder](plugins/outlook-draft-builder) | Turns emails and meeting invites into links that open them in Outlook, filled in and ready to review and send. |

## Adding a plugin

1. Put the plugin in `plugins/<plugin-name>/` (with its `.claude-plugin/plugin.json`).
2. Add an entry to `.claude-plugin/marketplace.json`.
3. Run `claude plugin validate .` before pushing.
