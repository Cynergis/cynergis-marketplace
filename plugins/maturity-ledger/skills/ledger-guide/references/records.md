# Engagement record kinds and fields

Keys as `save_record` expects them. Always confirm with `list_records` (it returns the live field list), because a profile can change them.

## stakeholders
`name`, `role`, `team`, `email`, `interview_group` (Platform and security · Sponsor and VPs · Tech leads · Developers · Product and requirements · Architecture · Quality and release · Value and spend · Governance and risk · People and change), `interest` (High/Medium/Low), `influence` (High/Medium/Low), `stance` (Supportive/Neutral/Sceptical/Unknown), `domains` (codes they can speak to, e.g. "GG, EC"), `sessions` (session codes), `involvement`, `looking_for`, `notes`.

Example: `{"name":"<name>","role":"Platform engineering lead","team":"Developer platform","interview_group":"Platform and security","interest":"High","influence":"High","stance":"Supportive","domains":"EC, GG, DF","sessions":"S01"}`

## interview_sessions
`code` (S01, S02…), `session_date`, `session_time`, `format`, `lead`, `roles`, `attendees`, `questions` (comma-separated question IDs), `meeting_link`, `attended`, `status` (Planned/Booked/Held/Processed/Cancelled), `notes`.

## follow_ups
`what_missing`, `question_id`, `source_session`, `who_to_ask`, `channel`, `owner`, `raised_on`, `due`, `status` (Open/Waiting/Closed), `outcome`, `closed_on`.

## evidence_items
`label`, `domains`, `readiness` (true if needed for MVR), `received` (true/false), `provided_by`, `received_on`, `location` (link or place), `source_session`, `why`, `notes`. The standard profile pre-fills 23 items; update them rather than creating duplicates.

## context_items
`item`, `answer`, `source`, `notes`. The standard profile pre-fills 26 items (teams and repositories in scope, developers in scope, AI tools, weekly use, licences, spend, budget owner, sponsor, languages, code age, regulated data, AI policy, release frequency, review wait, rework rate, sponsor's aim, idea-to-spec path, workstation and isolation, who validates, client time, words to use and avoid, AI committee, kickoff commitments, who receives sponsor material). Update the existing rows by `id`.

## outcomes
`outcome`, `who_wants_it`, `decision`, `evidence_needed`, `domains`, `who_to_hear`, `measure`, `baseline`, `addressed_by` (gap IDs), `decision_taken`.

## communications
`direction` (out/in), `sent_on`, `counterpart`, `subject`, `channel` (Email/Teams/Meeting/Call/Shared drive/Other), `status` (Draft/Sent/Awaiting reply/Replied/Received/Done), `link`, `related` (session, evidence or follow-up), `notes`. Log every evidence request, chase, pre-read and status note sent.

## plan_tasks and deliverables
Pre-filled from the profile. Call `list_records` for their fields; update status, owner and dates as work progresses rather than creating new rows.
