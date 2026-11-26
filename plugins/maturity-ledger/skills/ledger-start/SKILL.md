---
name: ledger-start
description: This skill should be used when a consultant wants to start or set up an AI in the SDLC maturity assessment in the Maturity Ledger: "start a new assessment in the Ledger", "set up the assessment for <client>", "create the baseline assessment", "reassess <client>", "fill the charter", "map the outcomes", "fill the context", "load the stakeholders", "set the start date", or "get me started with the Ledger".
---

# Start an assessment in the Maturity Ledger

Follow the rules in `${CLAUDE_PLUGIN_ROOT}/skills/ledger-guide/SKILL.md`. Field keys are in `${CLAUDE_PLUGIN_ROOT}/skills/ledger-guide/references/records.md`.

## 1. Locate or create

1. Call `list_organizations`. Find the client. If it is not there, say that only an app admin can create a client (`create_organization`) and stop unless the user is one and asks.
2. If the client already has an assessment for this period, show it and ask whether to continue it or create a new one. Never create a duplicate silently.
3. If the client is split into organizations or teams (`manage_team` action `list_units`), ask at which level the assessment lives.
4. For a reassessment, offer `copy_from_assessment_id` (copies stakeholders, context and charter) and `carry_scores_as_proposals: true` (earlier levels arrive as proposals to confirm, never as confirmed levels).
5. Ask for name, period label and start date in one question, then call `create_assessment`. Check the start date is a Monday and the period label matches it; propose a correction if not.

## 2. Charter (step: charter)

Draft the charter with the consultant, then write it with `update_assessment`:
- `problem_statement`: the problem the sponsor wants solved, in the sponsor's terms, two or three sentences.
- `audience`: who the assessment is for and who will act on it.
- `objective`: what the assessment will establish, plus key results.
- `in_scope` / `out_of_scope`: teams, repositories, SDLC phases; justify each exclusion.
- `success_definition`: what the sponsor will be able to decide at the readout.

Example problem statement: "Developers in the claims platform teams use code assistants daily, but leadership cannot say whether delivery is faster or safer, and security has not approved agent use beyond the editor. The sponsor needs a basis to decide whether to fund an agent pilot in Q2."

If the fields hold placeholder or test text, point it out and offer to replace it. Ask before overwriting non-empty text.

## 3. Outcomes (step: outcomes)

For each expected outcome, create a record of kind `outcomes` with outcome, who wants it, the decision it enables, evidence needed, domains, who to hear from, and the measure. Link measures to the KPI tree where they fit (`list_kpis`). Aim for three to five outcomes. Example: outcome "Know whether agents can run safely on developer workstations" → decision "approve or defer the agent pilot" → evidence "sandbox configuration, access review" → domains "EC, GG" → measure "M01–M03 status".

## 4. Context (step: context)

Call `list_records` kind `context_items`. The rows are pre-filled; update each by `id` with `answer` and `source` (kickoff, a document, a person by role). Fill from what the consultant pastes or attaches (kickoff notes, org chart, licence reports). Leave unknowns empty and list them as questions for the kickoff or the coordinator.

## 5. Stakeholders (step: people)

From a pasted list, org chart or spreadsheet, create one `stakeholders` record per person with role, team, interview group, interest, influence and stance (Unknown if not given), and the domains they can speak to. Then check coverage against the ten interview groups and say which groups have nobody. Readiness needs Platform and security and Sponsor and VPs covered first.

## 6. Evidence request (step: evidence)

1. `list_records` kind `evidence_items`: show the pre-filled list, flag the ones with `readiness: true`.
2. Draft the evidence request email (deliverable D04) grouped by owner role, readiness items first, each with "why it is asked".
3. Prepare it as an Outlook email with `ledger-outlook` (it logs the `communications` record as Draft, then Sent once the consultant confirms). Offer the kickoff invite (D02) the same way.

## 7. Finish

Call `get_engagement_journey` and show the step progress and the next step. Offer the next action (usually designing the interview sessions with `ledger-journey`).
