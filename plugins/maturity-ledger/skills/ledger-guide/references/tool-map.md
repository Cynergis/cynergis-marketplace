# Tool map (Maturity Ledger by Cynergis connector)

Tools are named by their short name. In Claude Desktop and Cowork the full name is prefixed with the connector (e.g. `mcp__Maturity_Ledger_by_Cynergis__list_organizations`). If the tools are deferred, load the ones the task needs in one tool search.

## Read

| Tool | Use it to | Key arguments |
|---|---|---|
| `list_organizations` | See clients, organizations, teams, assessments, your role. Always first. | — |
| `list_assessments` | A client's assessments over time, with overall and domain levels | `org_id` (client id) |
| `get_assessment_summary` | Overall and domain levels, scored count, evidenced share, MVR verdict and controls, gap signals, phase levels, heat map | `assessment_id` |
| `get_engagement_journey` | Phase, steps, next step, people, sessions, evidence, communications | `assessment_id` |
| `list_questions` | Anchors, probes, evidence, red flags, MVR link; with `assessment_id`, the current answer | `domain`, `delivery_phase`, `only_unscored`, `question_ids` |
| `list_gaps` | Gap library and recommendations; with `assessment_id`, signal and decision | `domain`, `only_found` |
| `list_recommendations` | R1–R3 per found gap with priority, horizon, owner, status | `assessment_id`, `gap_id`, `include_not_found` |
| `list_kpis` | KPI tree, MVR controls with thresholds, domains; with `assessment_id`, baselines | `assessment_id` |
| `list_records` | Records of one kind plus their editable fields | `assessment_id`, `kind` |
| `list_settings` | Profiles, questionnaires, plans, deliverable sets, gap libraries; a client's defaults | `org_id` |
| `compare_assessments` | Deltas between two assessments: domain levels, questions up/down, gaps closed/open/new | `before_assessment_id`, `after_assessment_id` |
| `assessment_access` (list) | Who can access an assessment and your role | `assessment_id`, `action: list` |
| `manage_team` (list_units) | Organizations and teams under a client | `action: list_units`, `client_id` |

## Write (assessment work)

| Tool | Use it to | Notes |
|---|---|---|
| `create_assessment` | New assessment for a client, optionally at unit/team level | `org_id`, `name`; `period_label`, `start_date` (a Monday), `profile_id`, `unit_id`/`team_id`; `copy_from_assessment_id` + `carry_scores_as_proposals` for a reassessment. Plan, deliverables and evidence list are pre-filled. |
| `update_assessment` | Name, period, status, start date, charter fields | Charter fields: `problem_statement`, `audience`, `in_scope`, `out_of_scope`, `success_definition`, `objective`. Status: planned, in_progress, completed, archived. |
| `save_record` | Create (no `id`) or update (with `id`) a record | `kind`, `fields` object using keys from `list_records`. Dates YYYY-MM-DD. |
| `delete_record` | Delete one record | Confirm with the user first. |
| `score_question` | Record an answer | Only provided fields change. `proposed_level` for Claude's suggestion; `level` only after confirmation; `level: null` clears. |
| `set_gap_finding` | Decide a gap | `gap_id` (e.g. `UO-1`), `found` Yes/No, `impact` High/Medium/Low, `priority`, `already_activated`, `notes` |
| `set_recommendation` | Plan one recommendation | `rec_id` like `UO-1.2`; effort, horizon, owner, status, priority, expected_change, notes |
| `set_readiness_control` | Override an MVR control | `control_id` (M01–M13), `consultant_status` Passed/Failed/Unknown or null for computed, `needed`, `owner` |
| `set_kpi_baseline` | Baseline and target for K0–K9 | `kpi_id`, `baseline`, `baseline_date`, `target`, `notes` |
| `assessment_access` (grant/revoke) | Share an assessment | Leads only. Grant to `email`, `team_id` or whole org (`type: org`). Confirm before revoking. |
| `manage_team` | Create units/teams, add members | Client/organization/team admins only. |
| `update_client_settings` | A client's name and default questionnaire/plan/deliverables | Client owner/admin. |

## Admin only (global settings: confirm before use)

`create_organization`, `add_organization_member`, `manage_access` (groups, assign_client), `save_profile`, `save_question`, `delete_question`, `save_gap`, `delete_gap`, `link_question_gap`, `save_template`, `save_template_item`. These change templates used by every client. Use only on an explicit request about the library or templates.

## Call patterns

- **Orient:** `list_organizations` → `get_engagement_journey` → `get_assessment_summary`.
- **Fill a record kind:** `list_records` (fields + existing rows) → `save_record` per row → `list_records` to confirm.
- **Score a session:** `list_records interview_sessions` (questions for the session) → `list_questions question_ids=[…]` → `score_question` with `proposed_level` → present → `score_question` with `level` for confirmed IDs.
- **Close out:** `get_assessment_summary` → `list_gaps assessment_id` → `set_gap_finding` → `list_recommendations` → `set_recommendation` → `list_kpis assessment_id` → `set_kpi_baseline`.
- **Reassess:** `create_assessment copy_from_assessment_id=… carry_scores_as_proposals=true` → confirm or change each carried proposal → `compare_assessments`.

## Error handling

- A permission error means the user's role on that assessment or client is too low: say which role is needed, and who can grant it (an assessment lead, or a client owner/admin).
- A validation error on `save_record` usually means a wrong field key or option: call `list_records` for the kind and retry once with the right key.
- Do not retry a write that may have succeeded; read back first.
