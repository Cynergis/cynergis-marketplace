# The engagement journey

Read the live state with `get_engagement_journey`. The plan and deliverables below are the standard profile ("8-week standard engagement", "Standard deliverables"); a client may run another profile, so check `list_records` kinds `plan_tasks` and `deliverables` for the assessment itself.

## Phases

| Phase | Weeks | What it achieves |
|---|---|---|
| Mobilise | 1–2 | Charter, kickoff, outcomes, context, stakeholders, evidence request, readiness evidence requested |
| Plan | 2 | Mobilisation gate back to the senior leadership team |
| Interview | 2–4 | Sessions designed, booked, held and processed within two working days; mid-point check |
| Evidence | 5 | Stated answers checked against evidence; follow-ups closed; every level confirmed; MVR note confirmed |
| Analyse | 6 | Calibration, gap review workshop, gap decisions, baselines measured |
| Report | 7 | Report draft, roadmap workshop, findings walkthroughs |
| Readout | 8 | Final report, readout, decisions recorded, hand-over, close-out |

## The 13 guided steps (in order)

| Key | Step | Done when | Records / tools |
|---|---|---|---|
| charter | Draft the charter | Problem statement, audience, objective written (plus scope and success) | `update_assessment` |
| outcomes | Map the expected outcomes | Each outcome has who wants it, decision it enables, evidence needed, measure | `save_record` kind `outcomes` |
| plan | Set the start date and plan | Start date set (a Monday) | `update_assessment` |
| people | Load the stakeholders | Stakeholders mapped with interview group, interest, influence, stance | kind `stakeholders` |
| context | Fill the context | 26 context items answered with a source | kind `context_items` (update existing rows) |
| evidence | Request and collect evidence | Request sent and logged; items marked received with location | kinds `evidence_items`, `communications` |
| schedule | Schedule the interviews | Each session has date, roles, attendees, questions | kind `interview_sessions` |
| interviews | Hold the interviews | Sessions status Held, then Processed | kind `interview_sessions` |
| score | Score the questions | All questions have a confirmed level | `score_question` |
| followups | Close the follow-ups | No follow-up Open or Waiting | kind `follow_ups` |
| gaps | Decide the gaps | Every signalled gap decided | `list_gaps`, `set_gap_finding` |
| readiness | Check readiness | Every control Passed or Failed, with needed and owner | `set_readiness_control` |
| readout | Deliver the readout | Deliverables delivered | kind `deliverables` |

`next_step` in the journey is the first step whose progress is below 1. Steps can run in parallel; the order shows dependency, not a strict sequence.

## Interview groups

Platform and security · Sponsor and VPs · Tech leads · Developers · Product and requirements · Architecture · Quality and release · Value and spend · Governance and risk · People and change.

Each question carries an `interview_group` and `also_asked_of`. To design sessions: group questions by interview group, put the readiness questions (those with an `mvr_control`) in the first sessions (platform and security, then the sponsor), and list the question IDs in the session's `questions` field.

## Week-by-week plan (standard)

- **W1 Mobilise:** draft problem statement and objective; kickoff (D02); outcome mapping workshop (D03); sponsor confirms charter in writing (D01); agree working rules (client code name, storage, who scores); fill context; load stakeholders and find missing roles (D05); send evidence request (D04); announce the MVR note and ask for its evidence (D18).
- **W2:** design sessions; send invitations; interview guide per session (D07); pre-read two working days ahead (D06); readiness sessions first; sponsor and engineering leadership interviews; weekly status note every Friday to week 8 (D09); chase evidence; provisional MVR note (D18); mobilisation gate to SLT.
- **W3:** delivery teams (tech leads, developers), product and architecture; process each session within two working days (D08).
- **W4:** platform, security and risk; quality, release, finance and HR partners; mid-point check with the sponsor, no scores (D10).
- **W5 Evidence:** compare evidence with stated answers; observe one working session and walk through one pipeline; close follow-ups; confirm every level; confirm the MVR note.
- **W6 Analyse:** calibration by a second consultant; gap review workshop (D11); decide gaps; measure the baselines for week-1 outcomes.
- **W7 Report:** write current state and recommendations (D14 draft); roadmap workshop (D13); internal review; findings walkthroughs (D12).
- **W8 Readout:** finalise report and clean gap export (D14, D16); readout (D15); record decisions against the outcome map; agree next steps; close out (lessons learned; retain or delete client material as the contract requires).

## Deliverables (standard)

| Code | Deliverable | Format | Audience | Week |
|---|---|---|---|---|
| D01 | Engagement charter | 2 pages | Sponsor | 1 |
| D02 | Kickoff deck | ~8 slides | Sponsor and stakeholders | 1 |
| D03 | Outcome mapping workshop | Whiteboard, 60–90 min | Sponsor and decision makers | 1 |
| D04 | Evidence request | Email with list | Client coordinator | 1 |
| D05 | Stakeholder map | Interest × influence grid | Assessment team | 1 |
| D06 | Session pre-read | Half a page per session | Interviewees | 2 |
| D07 | Interview guide | 2 pages per session | Assessment team | 2 |
| D08 | Assessment record (the Ledger) | — | Assessment team | 1–8 |
| D09 | Weekly status note | 1 page | Sponsor and coordinator | 2–8 |
| D10 | Mid-point check | 4–5 slides | Sponsor | 4 |
| D11 | Gap review workshop | Whiteboard, 2 h | Assessment team | 6 |
| D12 | Findings walkthroughs | Report pages, 30 min each | Key stakeholders | 7 |
| D13 | Roadmap workshop | Whiteboard, 2 h | Decision makers, eng leads | 7 |
| D14 | Assessment report | Draft W7, final W8 | Sponsor and stakeholders | 7–8 |
| D15 | Readout deck | 12–15 slides | Sponsor and leadership | 8 |
| D16 | Clean gap export | Gap and recommendation sheet | Client coordinator | 8 |
| D17 | Point-of-view deck | Existing deck | Sponsor W1; all at readout | 1–8 |
| D18 | Readiness (MVR) note | 1 page | Sponsor, security, platform | 1–2 |

When drafting a deliverable, build it from Ledger data and produce it as the fitting artifact (doc for D01/D04/D06/D07/D09/D14/D18, slides for D02/D10/D15, sheet for D05/D16, whiteboard for D03/D11/D13).
