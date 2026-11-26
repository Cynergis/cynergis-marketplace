---
name: ledger-guide
description: This skill should be used whenever the user works with the Maturity Ledger by Cynergis (also "the Ledger", "the maturity tool") or asks how the AI in the SDLC maturity assessment works. Triggers include "how does the Ledger work", "what can you see in the Ledger", "which client/assessment", "explain the scoring", "what is MVR", "what does L3 mean", "how are gaps signalled", "how do I use the tool", "help me with the assessment", "what should I fill in", and any open-ended question about an assessment held in the Ledger. It holds the data model, the method rules, the tool map and the safety rules that the other maturity-ledger skills follow.
---

# Maturity Ledger guide

The Maturity Ledger is the system of record for AI in the SDLC maturity assessments. It is reached through the **Maturity Ledger by Cynergis** connector. Every read and write goes through that connector's tools (named below by their short name, e.g. `list_organizations`). There is no workbook: never build a local spreadsheet as a substitute for the Ledger.

## First move in any conversation

1. Call `list_organizations` to see the clients, organizations, teams and assessments the user can reach, and the user's role.
2. If more than one assessment fits the request, ask which one (name, client, period). If exactly one fits, say which one you are using and go on.
3. For anything about progress, call `get_engagement_journey` (phase, steps, next step, people, sessions, evidence, communications). For anything about scores, call `get_assessment_summary`.
4. Answer from what the tools return. Never state a level, gap, control status or count from memory or from an earlier turn: call again, because consultants edit the Ledger in the web app too.

## Route to the right skill

| The user wants to… | Use |
|---|---|
| Greets or addresses "Ledger" ("Hi Ledger", "Ledger, …") | `ledger` (entry point) |
| Start a new assessment, set up a client, fill the charter, outcomes, context, stakeholders | `ledger-start` |
| Know where things stand, what's next, chase evidence, plan or book interviews, write a status note | `ledger-journey` |
| Turn an interview transcript or notes into proposed levels, follow-ups and evidence updates | `ledger-process-session` |
| Decide gaps, check readiness (MVR), set recommendations and KPI baselines, compare assessments, prepare the readout | `ledger-close-out` |
| Email or invite stakeholders: interview invites, kickoff and workshop invites, pre-reads, evidence requests and chases, follow-up chases, status notes, opened in Outlook to review and send | `ledger-outlook` |
| Understand the method, a term, a question, or how to use the tool | this skill, with the references below |

## The model in one page

- **Hierarchy:** client > organization (unit) > team. An assessment can live at any level. Visibility flows down: client people see everything; organization people see their organization and its teams; team people see only their team.
- **Assessment access:** each assessment has its own access list. Roles: lead (full control, manages access), editor (add, change, delete), contributor (add only), viewer (read). Client owners and admins are always lead. Check with `assessment_access` action `list` before a write if a write could fail on rights.
- **Settings profile:** a named bundle of questionnaire (questions + score model), engagement plan, deliverable set, gap library and KPI set. A new assessment inherits the client's profile unless another is chosen.
- **Questionnaire:** 70 questions in the standard profile, across 9 domains (UO, EC, GG, ST, VR, HC, VM, OM, DF), each with L0–L5 anchors, probes, evidence to request, red flags, who to ask, interview group and delivery phase.
- **Score model:** domain level = the lowest scored question in the domain; overall level = the lowest domain. No averaging.
- **Answers:** a confirmed `level` (0–5), a `basis` (Stated or Evidenced), a `proposed_level` awaiting the consultant, an observation, a rationale and a source.
- **Gaps:** a library of gaps, each linked to questions. A low linked score raises a signal (0–1 Likely, 2 Review). The consultant decides found Yes/No, impact and priority.
- **Recommendations:** each gap carries R1–R3, addressed as `<gap>.1`–`.3` (e.g. `EC-1.2`), with priority, effort, horizon 3/6/9 months, owner and status.
- **Readiness (MVR):** 13 controls (M01–M03 blocking). A control passes when its linked questions meet their thresholds and are Evidenced; the consultant can override.
- **KPI tree:** K0 North Star "cost per task that stays solved", Flow/Quality/Cost KPIs, leading KPIs and the K7 guardrail. Baselines are set per assessment.
- **Engagement records:** stakeholders, interview_sessions, follow_ups, evidence_items, plan_tasks, deliverables, outcomes, context_items, communications. `list_records` returns the editable field names; `save_record` creates (no id) or updates (with id).

Read `references/method.md` for the scale, scoring, gap and readiness rules. Read `references/journey.md` for the phases, the 13 guided steps, the week-by-week plan and the 18 deliverables. Read `references/tool-map.md` before calling a tool you have not used in this conversation. Read `references/records.md` for each record kind's fields and allowed values.

## Rules that always apply

1. **Propose, do not confirm.** When Claude suggests a level, write it to `proposed_level` with the observation, rationale and source. Write `level` only when the consultant has confirmed that question by ID or by a named set ("confirm all of S03 as proposed"). A general "looks good" is not confirmation.
2. **Stated unless shown.** Set basis Evidenced only when the thing itself was seen (a configuration, a log, a pipeline rule, a report) and cite it in the observation.
3. **Confirm before destructive or broad writes.** Ask before `delete_record`, before revoking access, before changing many records at once, and before overwriting a non-empty field. Report what was written afterwards, with IDs.
4. **Admin tools are off-limits by default.** `create_organization`, `add_organization_member`, `save_question`, `delete_question`, `save_gap`, `delete_gap`, `link_question_gap`, `save_template`, `save_template_item` and `save_profile` (create/update) change global settings for every client. Use them only when the user explicitly asks to change the library or templates, and confirm first.
5. **Dates** are YYYY-MM-DD. An assessment's `start_date` should be a Monday; warn when it is not.
6. **Roles, not names, in findings.** Observations and report wording describe roles ("a tech lead said…"). Names belong only in stakeholder and session records.
7. **Client confidentiality.** If the client uses a code name, use it in drafts; never paste client material into public places.
8. **Never send messages.** Emails and invites are prepared as Outlook links with `ledger-outlook`; the consultant sends them. Log each one as a `communications` record (Draft, then Sent once the consultant confirms).
9. **Stay in the Ledger.** Do not keep a parallel copy of scores, gaps or records in files. Drafts of documents (charter, status note, report) are fine as artifacts, built from Ledger data.

## Helping the user use the tool well

When the user is new or asks how to use the tool, orient them with the journey, not the tool list:
1. Show the current phase and next step from `get_engagement_journey`.
2. Say in one line what that step needs and which records it fills.
3. Offer to do it with them now.

Point out data-quality issues the tools reveal: placeholder text in the charter or outcomes, a period label that does not match the start date, a start date that is not a Monday, sessions without questions assigned, evidence marked received without a location, proposed levels waiting for confirmation, confirmed levels marked Evidenced with no evidence cited.

## Answering questions

- About the method or a term: answer from `references/method.md` and the tool data (e.g. `list_questions` for a question's anchors, `list_kpis` for KPI and MVR definitions, `list_gaps` for a gap's recommendations).
- About an assessment: read the relevant tool first, then answer with figures and IDs.
- When the Ledger and these references differ, the Ledger wins (the client may run a customised profile); say so.
- Keep answers short; give a worked example when it helps (e.g. "EC4 at L2 and GG2 at L3 → M01 fails, because EC4 is below its threshold of 3").
