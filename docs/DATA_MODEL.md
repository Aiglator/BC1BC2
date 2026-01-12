## Modèle de données (Option A)

### Tables principales
- users(id, email, password_hash, name, role_global, org_id, mfa_secret, created_at, updated_at)
- organizations(id, name, plan, created_at)
- teams(id, org_id, name, created_at)
- team_members(id, team_id, user_id, role_team, created_at)
- projects(id, org_id, name, context, client, dates_json, version_label, status, mode_jury, created_by, created_at, updated_at)
- project_members(id, project_id, user_id, role_project[admin/editor/view/export], invited_by, invitation_token, accepted_at)
- attachments(id, project_id, section, filename, path, mime, encrypted, created_by, created_at)
- audit_logs(id, project_id, user_id, action, entity, entity_id, diff_json, created_at)
- templates(id, org_id, name, type, payload_json, created_at)
- versions(id, project_id, number, snapshot_json, exported_files_json, created_at)

### BC1
- bc1_qqoqccp(id, project_id, why, what, who, when, where, how, how_much, coherence_score, updated_at)
- bc1_pestel(id, project_id, political_json, economic_json, social_json, tech_json, environmental_json, legal_json, radar_scores_json, updated_at)
- bc1_swot(id, project_id, strengths_json, weaknesses_json, opportunities_json, threats_json, auto_decisions_json, updated_at)

### Utilisateurs & besoins
- personas(id, project_id, kind[primary/secondary], data_json, updated_at)
- journeys(id, project_id, steps_json, frictions_json, requirements_links_json, updated_at)

### Objectifs/KPI
- objectives(id, project_id, type[main/secondary], smart_json, coherence_score, updated_at)
- kpis(id, objective_id, name, target, unit, current, status, updated_at)

### Périmètre
- scope_items(id, project_id, name, in_out, moscow, linked_objective_id, updated_at)

### Gouvernance
- stakeholders(id, project_id, name, role, influence, interest, channel, updated_at)
- raci_entries(id, project_id, deliverable, responsible, accountable, consulted_json, informed_json, updated_at)
- committees(id, project_id, name, cadence, members_json, next_dates_json, updated_at)
- decisions(id, project_id, title, description, date, attachments_json, updated_at)

### Planification
- wbs_items(id, project_id, parent_id, title, effort, owner, status, updated_at)
- tasks(id, wbs_id, start_date, end_date, dependency_id, progress, updated_at)
- reports(id, project_id, week, done, todo, blockers, decisions_json, auto_generated, updated_at)

### Risques / RAID
- risks(id, project_id, title, probability, impact, score, prevention, fallback, owner, status, linked_pestel_json, linked_tasks_json, threshold_ref, updated_at)
- raid_entries(id, project_id, type[R/A/I/D], description, owner, status, updated_at)

### Changements / Qualité / Livraison / RETEX
- changes(id, project_id, change_type, pdca_json, impact_time, impact_budget, impact_scope, decision_id, updated_at)
- quality_checklists(id, project_id, item, status, evidence_json, updated_at)
- deliveries(id, project_id, plan_json, docs_json, handover_json, locked_at, updated_at)
- retex(id, project_id, objectives_results_json, learnings_json, roadmap_v2_json, updated_at)

### Relations clés
- organizations 1—N users, teams, projects.
- projects 1—N project_members, attachments, audit_logs, versions, modules (BC1/BC2).
- objectives 1—N kpis. wbs_items 1—N tasks (parent/child via parent_id). risks linked to pestel/tasks via JSON arrays.
- roles : user has global role + role par projet (project_members).

### Index et contraintes
- Index sur project_id pour toutes les tables de module.
- Index composés : (project_id, score) pour risques, (project_id, week) pour reports, (project_id, moscow) pour scope_items.
- Unicité : (project_id, user_id) sur project_members; (project_id, week) sur reports; (project_id, name) sur templates.
