---
name: ledger-close-out
description: This skill should be used when a consultant is closing a Maturity Ledger assessment or reporting on it: "review the gaps", "decide the gaps", "check readiness", "MVR note", "set the recommendations", "build the roadmap", "set the KPI baselines", "calibrate the scores", "write the assessment report", "prepare the readout", "clean gap export", or "compare with the last assessment".
---

# Close out an assessment in the Maturity Ledger

Follow the rules in `${CLAUDE_PLUGIN_ROOT}/skills/ledger-guide/SKILL.md` and the method in `${CLAUDE_PLUGIN_ROOT}/skills/ledger-guide/references/method.md`.

## 0. Check it is ready to close

Call `get_assessment_summary` and `get_engagement_journey`. Report: questions scored n/70, proposals still awaiting confirmation, follow-ups open, readiness evidence not received. If proposals await, offer to confirm them first (`ledger-process-session` step 5); a report on unconfirmed levels says so on every page.

## 1. Calibrate

Pick a sample for a second consultant: every L4 and L5, every domain's lowest question, and every Evidenced answer at a readiness threshold. Present it as a table with the observation and rationale; apply only the changes the reviewer confirms.

## 2. Decide the gaps (step: gaps)

1. `list_gaps` with `assessment_id`: each gap's lowest linked score, signal (Likely/Review), and any decision.
2. Present signalled gaps by domain: ID, title, signal, linked questions with levels, default impact, stage. Propose found Yes/No and impact with a one-line reason from the observations.
3. On the consultant's decisions, call `set_gap_finding` (found, impact, priority, notes adapted to what was heard, by role). For gaps that only matter after others close, record the dependency in notes.
4. Draw the found gaps as an inline dependency diagram (using `depends_on`) to support the gap review workshop (D11).

## 3. Readiness (step: readiness)

1. `get_assessment_summary` → `mvr.rows`; `list_kpis` → thresholds.
2. For each control show computed status and why (which linked question is below threshold or not Evidenced). M04 has no linked question: ask the consultant.
3. Apply overrides with `set_readiness_control` (`consultant_status`, `needed`, `owner`) only when the consultant decides.
4. Draft the readiness note (D18): one page, controls by dimension, each Passed/Failed/Unknown with what is needed, owner and date. Blocking controls (M01–M03) first. Verdict: ready to start/expand agent use, or not, and what unblocks it.

## 4. Recommendations and roadmap

1. `list_recommendations` for found gaps.
2. Propose for each R: priority, effort, horizon (3/6/9 months), owner role, expected change. Sequence by stage (Foundation → Pilot → Scale → Factory); validation before generation; respect `depends_on`.
3. After the roadmap workshop (D13), write the agreed values with `set_recommendation` (status Agreed).

## 5. Baselines

`list_kpis` with `assessment_id`. For each KPI in the profile, record what the evidence supports with `set_kpi_baseline` (baseline, date, target, notes on source). Mark figures that were stated, not measured, in notes. K7 is a guardrail: its target is "does not fall".

## 6. Report and readout

Build from Ledger data only:
- **Assessment report (D14)** as a doc: summary (overall and domain levels, the pattern across domains), readiness verdict, gap table (found gaps by impact), a page per domain (observations by role, level and why, gaps), future state and roadmap, measures and baseline, method. Wording rules in method.md.
- **Readout deck (D15)** as slides: the storyline and the decisions to take, 12–15 slides.
- **Clean gap export (D16)** as a sheet: gap, impact, priority, recommendation, horizon, owner, status.

Invites for the gap review, roadmap workshop, findings walkthroughs and readout, and the email that sends the report, go through `ledger-outlook`.

After the readout, record decisions in each `outcomes` record's `decision_taken`, mark deliverables delivered, and offer to set the assessment status to completed with `update_assessment`.

## Compare with an earlier assessment

`list_assessments` for the client, then `compare_assessments` (before, after). Report domain deltas, the questions that moved most (up and down), gaps closed, still open and new, in a short table and an inline chart of domain levels before vs after. Explain movement by the observations, not by the numbers alone.
