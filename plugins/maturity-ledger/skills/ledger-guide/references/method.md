# Method: scale, scoring, gaps, readiness, wording

## The scale

| Level | Name | How the team works with AI |
|---|---|---|
| L0 | None | No use, or individuals on their own with no shared practice |
| L1 | Prompting | Chat window, copy and paste |
| L2 | Assistant | Assistant in the editor; each suggestion accepted by hand |
| L3 | Agent | An agent carries out whole tasks in a sandbox; a person reviews the result |
| L4 | Validated agents | Agents run in loops; tests, guards and validation agents pass before any person looks |
| L5 | Factory | Work is cut, built in parallel, integrated and measured, with people at the gates |

Each question has its own six anchors (L0 first). The general scale orients; the question's anchors decide.

## Domains

| Code | Domain |
|---|---|
| UO | AI usage and orchestration |
| EC | Environment and context |
| GG | Guardrails and governance |
| ST | Specification and tests |
| VR | Validation and review |
| HC | Human control and skills |
| VM | Value and measurement |
| OM | Operating model and roles |
| DF | Delivery foundations |

Questions also belong to a delivery phase: Envision, Discover, Design, Build, Operate, Realize, or All phases. `get_assessment_summary` returns a level by phase and a phase × domain heat map.

## Proposing a level

1. Read the question's six anchors (`list_questions` with `question_ids`).
2. Propose the highest level whose anchor is **fully** met by what was said or seen. Between two anchors, take the lower.
3. When two roles gave different answers, propose the lower and record both in the observation.
4. When a red flag from the question was heard, quote it in the observation.
5. When nothing usable was said, propose nothing and raise a follow-up.
6. Write with `score_question`: `proposed_level`, `observation` (what was said or seen, by role, a quote of 25 words at most), `rationale` (why this level and why not the next one up), `source` (session code, document, or walkthrough).

## Presenting proposals for confirmation

Show a table: question ID, proposed level, the quote, the role and session, and one clause on why the next level up is not met. Ask the consultant to confirm or change each. Write `level` only for the IDs the consultant addressed, or for a set they named ("confirm the rest of S03 as proposed"). Afterwards, list the IDs and levels confirmed so they can correct any.

## Stated or Evidenced

Evidenced means the consultant or the record shows the thing itself: a pipeline rule, a log entry, a pull request, a configuration, a report. A confident description is still Stated. An Evidenced answer cites the evidence in the observation, and the evidence item should be marked received with a location.

## Domain and overall level

Domain level = lowest confirmed question in the domain. Overall = lowest domain. Do not average. Do not present a domain level while questions remain unscored without saying how many remain.

Worked example: OM has nine questions. Eight are at L3, OM3 is at L1. The OM level is L1. If OM is the lowest domain, the overall level is L1 too. The story for the readout is OM3, not the eight L3s.

## Gaps

A gap's signal is the lowest score among its linked questions: 0 or 1 reads **Likely**, 2 reads **Review**. The signal prompts a look; the consultant decides with `set_gap_finding`:
- **Yes**: found and reported; set impact and priority.
- **No**: the evidence does not support it.
- Real but only relevant after other gaps close: record it as found No or leave it undecided with a note "Later: depends on …", so the roadmap stays actionable.

At a client where most answers sit at L2, most gaps will signal. Impact and priority carry the emphasis; do not report signalled gaps as equals. When a gap is found, adapt its description in the notes to what was heard, by role.

### Impact

- **High:** blocks the move to the next level, or exposes a control or regulatory consideration now.
- **Medium:** slows progress or hides the result; work can continue around it.
- **Low:** fix when the area is next touched.

## Recommendations

Each found gap carries R1–R3 (`<gap>.1`–`.3`). Set with `set_recommendation`: expected change, priority, effort (Low/Medium/High), horizon (3/6/9 months), owner (a role), status (Proposed, Agreed, In progress, Done, Dropped). Sequence by stage: Foundation, Pilot, Scale, Factory. Do not raise generation ahead of validation. Effort and time figures in the gap library are working estimates for one team; say so.

## Readiness (MVR)

A readiness control is not a level. It passes when each linked question is at or above its threshold **and** Evidenced; it fails when a linked level is below the threshold; otherwise it is Unknown. Thresholds differ by question (L2 to L4): read them from `list_kpis` (`readiness_controls`: q1/t1, q2/t2). M04 has no linked question: the consultant sets it. Blocking controls: M01 isolation, M02 limited traceable rights, M03 approved tool with data terms in writing.

When the consultant judges a control differently from the computed status, record it with `set_readiness_control` (`consultant_status`, `needed`, `owner`). Report controls by dimension (Security, Data, Governance, Talent, Knowledge, Do not fail), never as a score.

Worked example: M02 links GG2 (threshold 3) and GG4 (threshold 2). GG2 = L3 Evidenced, GG4 = L2 Stated → Unknown (GG4 is not evidenced). Once the access review is seen and GG4 is marked Evidenced → Passed.

## KPI tree

K0 North Star: cost per task that stays solved (developer time + agent spend, review hours included, ÷ tasks needing no fix or revert within 30 days). K1 review wait, K2 lead time (Flow); K3 rework within 30 days, K4 escaped defects, K8 explored before specified, K9 specification changes after build starts (Quality); K5 agent spend per task, K6 developer time per task (Cost); K7 decisions explained unaided (guardrail: must not fall while others improve). Record with `set_kpi_baseline`: baseline, baseline date, target, notes. Read the live definitions with `list_kpis`.

## Report wording

- State what was observed, by role. Quote a figure only when it was evidenced.
- "This results in" lists effects the client would recognise.
- Avoid hype words; describe the mechanism.
