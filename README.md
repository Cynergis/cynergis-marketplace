# Cynergis Marketplace

Claude plugins built by [Cynergis.ai](https://cynergis.ai).

## Install

This repo is private: you need access to the Cynergis GitHub organization, and GitHub credentials on your machine (for example `gh auth login`).

In Claude Code:

```
/plugin marketplace add Cynergis/cynergis-marketplace
/plugin install outlook-draft-builder@cynergis-marketplace
```

## Plugins

| Plugin | What it does |
|---|---|
| [outlook-draft-builder](plugins/outlook-draft-builder) | Turns one email or a list of emails into links that open each one in Outlook for Mac, filled in and ready to review and send. |

## Adding a plugin

1. Put the plugin in `plugins/<plugin-name>/` (with its `.claude-plugin/plugin.json`).
2. Add an entry to `.claude-plugin/marketplace.json`.
3. Run `claude plugin validate .` before pushing.
