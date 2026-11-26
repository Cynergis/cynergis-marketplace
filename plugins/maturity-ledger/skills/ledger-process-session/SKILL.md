---
name: ledger-process-session
description: This skill should be used when a consultant has interview material to turn into scores in the Maturity Ledger: "process the interview", "process session S03", "the transcript is in", "score the session", "propose levels from these notes", "confirm the proposed levels", "review the evidence we received", or "log the follow-ups from the interview". Accepts a transcript, notes, a recording summary or an evidence document.
---

# Process a session into the Maturity Ledger

Follow the rules in `${CLAUDE_PLUGIN_ROOT}/skills/ledger-guide/SKILL.md` and the scoring method in `${CLAUDE_PLUGIN_ROOT}/skills/ledger-guide/references/method.md`. Claude proposes; the consultant confirms.

## 1. Gather

1. Identify the session code. `list_records` kind `interview_sessions`: read its `questions`, roles and attendees. If the material covers questions outside the session's list, score those too and say so.
2. `list_questions` with `assessment_id` and `question_ids`: anchors, probes, red flags, evidence to request, MVR link, and any existing answer.
3. Read the transcript or notes in full before proposing anything.

## 2. Propose

For each question:
1. Find what was said or shown that bears on it. Note the role who said it.
2. Propose the highest level whose anchor is fully met; between anchors, take the lower; on conflicting roles, the lower, with both recorded.
3. Quote any red flag heard.
4. Basis: Evidenced only when the thing itself was shown in the session (screen share, configuration, log); otherwise Stated.
5. If an existing confirmed level differs, do not overwrite it: propose and flag the difference.
6. If nothing usable was said, propose nothing; create a follow-up.

Write each proposal with `score_question`: `proposed_level`, `basis`, `observation` (by role, quote ≤ 25 words), `rationale` (why this level, why not the next one), `source` (session code and date).

## 3. Follow-ups and evidence

- For each gap in the answers, create a `follow_ups` record: what is missing, question ID, source session, who to ask (role), due date (default five working days), status Open.
- For each document promised in the session, find the matching `evidence_items` row and add a note "Promised in S0x by <role>"; create a new item only if none matches.

## 4. Present for confirmation

Show one table:

| Q | Proposed | Basis | Quote (role) | Why not one level up |
|---|---|---|---|---|
| EC4 | L2 | Stated | "Agents run in the IDE with our own tokens" (platform lead) | No per-task sandbox (L3 anchor) |

Below it: follow-ups created, evidence promised, red flags heard, and any readiness control now likely to fail. Ask the consultant to confirm or change each, or to confirm a named set.

## 5. Confirm

For each question the consultant addressed, call `score_question` with `level` (and the corrected basis or rationale if they changed it). Then list back the IDs and levels confirmed. Leave unaddressed proposals as proposals.

## 6. Close the session

Set the session record's status to Processed and fill `attended`. Call `get_assessment_summary` and report in two lines: questions scored n/70, proposals awaiting, any domain level now set, MVR controls changed. Offer the next session or the next journey step.

## Processing evidence

When the input is an evidence document rather than an interview: map it to the questions it supports (use each question's `evidence_to_request`), mark the evidence item received with its location, and propose basis Evidenced (and a level change if the evidence contradicts the stated answer) for confirmation, with the evidence cited in the observation.
