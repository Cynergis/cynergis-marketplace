---
name: ledger-journey
description: This skill should be used when a consultant asks where a Maturity Ledger assessment stands or what to do next: "where are we on the assessment", "what's next", "guide me through the engagement", "status of <client>", "who haven't we talked to", "plan the interviews", "schedule the sessions", "prepare session S03", "chase the evidence", "which follow-ups are open", "write the weekly status note", or "walk me through the Ledger".
---

# Navigate the journey in the Maturity Ledger

Follow the rules in `${CLAUDE_PLUGIN_ROOT}/skills/ledger-guide/SKILL.md`. The phases, steps, plan and deliverables are in `${CLAUDE_PLUGIN_ROOT}/skills/ledger-guide/references/journey.md`.

## Status ("where are we")

1. Call `get_engagement_journey` and `get_assessment_summary` for the assessment.
2. Work out the engagement week from the start date and today's date. Compare it with the plan: which phase should be running, which is running.
3. Answer in this shape, short:
   - **Week N of 8, phase X.** One line on whether the engagement is on plan.
   - **Steps:** a compact table of the 13 steps with progress (done / in progress / not started) and the detail line.
   - **Next step:** the journey's `next_step`, what it needs, and an offer to do it now.
   - **Watch:** at most three risks (e.g. readiness evidence not received by week 2, an interview group with nobody mapped, proposed levels waiting, follow-ups past due).
4. Where a visual helps, draw the 13 steps as an inline progress diagram.

## Guided mode ("guide me through")

Take the next step from the journey and do it with the consultant, one step at a time. After each step, read the journey again and offer the next. For steps owned by other skills, hand over: charter, outcomes, context, stakeholders, evidence request → `ledger-start`; scoring a held session → `ledger-process-session`; gaps, readiness, readout → `ledger-close-out`.

## Plan the interviews (step: schedule)

1. `list_records` kind `stakeholders` and `list_questions` for the assessment.
2. Group questions by `interview_group`. Draft one session per group (S01, S02…), readiness first: S01 Platform and security, S02 Sponsor and VPs. Keep a session to about 10–14 questions for 60–90 minutes; split larger groups.
3. Assign stakeholders to sessions by their interview group. Flag groups with nobody.
4. Present the draft schedule as a table (session, roles, attendees, question IDs, proposed week). After the consultant agrees, create `interview_sessions` records (status Planned, or Booked when dated) and update each stakeholder's `sessions` field.
5. Every question in the questionnaire should be covered by at least one session; list any that are not.
6. Once sessions have dates and attendees have emails, offer the Outlook invites for all of them in one batch (`ledger-outlook`). Sessions move to Booked when the consultant confirms the invites went out.

## Prepare a session

For a named session: read its `questions`, call `list_questions question_ids=[…]`, and draft:
- **Pre-read (D06):** half a page for interviewees: purpose, topics in plain words, what to bring.
- **Interview guide (D07):** questions in order, each with probes, evidence to ask for, red flags to listen for, and the anchor between L2 and L3 written as a contrast the consultant can hear. Readiness-linked questions first.
Deliver the guide as a doc artifact. Prepare the pre-read as an Outlook email to the attendees with `ledger-outlook`, two working days before the session.

## Evidence and follow-ups

- **Evidence:** list items not received, readiness items first, grouped by who should provide them. Prepare the chase as Outlook emails with `ledger-outlook`. When an item arrives, update it (`received: true`, `received_on`, `provided_by`, `location`) and say which questions it could move from Stated to Evidenced.
- **Follow-ups:** list Open and Waiting with due dates; flag overdue. When one is answered, set status Closed with outcome and closed_on, and offer to update the linked question's proposal.

## Weekly status note (D09)

One page from Ledger data: progress this week (sessions held, questions scored n/70, evidence received n/total), coverage (interview groups heard / not yet), what is still needed from the client (by owner, with dates), risks to the plan. No scores before the mid-point check. Prepare it as an Outlook email to the sponsor and coordinator with `ledger-outlook` (template file if the body is long).

For follow-ups, offer one chase email per person in `who_to_ask` with `ledger-outlook`.
