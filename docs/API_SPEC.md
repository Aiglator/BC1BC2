## Spécification API REST (Option A Web)

Base path : `/api`

### Auth & Utilisateurs
- POST /auth/register — créer compte (email, password, org option).
- POST /auth/login — retourne tokens (access httpOnly, refresh).
- POST /auth/logout — invalider refresh.
- POST /auth/refresh — renouveler access.
- POST /auth/forgot, POST /auth/reset — réinitialisation mot de passe.
- GET /users/me, PUT /users/me — profil.

### Organisations / Équipes
- GET /orgs, POST /orgs — CRUD org.
- GET /orgs/:id/teams, POST /orgs/:id/teams — gérer équipes.
- POST /teams/:id/invite — invitation email/lien.

### Projets / Membres / Templates
- GET /projects, POST /projects — liste/création.
- GET/PUT/DELETE /projects/:id — détails, mise à jour, suppression.
- POST /projects/:id/members — ajouter membre avec rôle projet.
- PUT /projects/:id/members/:mid — changer rôle.
- POST /projects/:id/templates/apply — appliquer un template.
- GET /projects/:id/audit — audit log.
- GET /projects/:id/versions — versions.
- POST /projects/:id/import — import JSON/YAML.

### Pièces jointes
- POST /projects/:id/attachments — upload (section, metadata, option chiffrement).
- GET /projects/:id/attachments — liste.
- DELETE /attachments/:aid — suppression (contrôle rôle).

### BC1
- GET/PUT /projects/:id/qqoqccp — QQOQCCP/5W2H.
- GET/PUT /projects/:id/pestel — PESTEL.
- GET /projects/:id/pestel/radar — données radar/heatmap.
- GET/PUT /projects/:id/swot — SWOT.
- POST /projects/:id/swot/auto-decisions — décisions auto (via IA).

### Utilisateurs & besoins
- GET/POST/PUT /projects/:id/personas
- GET/POST/PUT /projects/:id/journeys

### Objectifs/KPI
- GET/POST/PUT /projects/:id/objectives
- GET/POST/PUT /objectives/:oid/kpis

### Périmètre
- GET/POST/PUT /projects/:id/scope
- GET/PUT /scope/:sid

### Gouvernance
- GET/POST/PUT /projects/:id/stakeholders
- GET/POST/PUT /projects/:id/raci
- GET/POST/PUT /projects/:id/committees
- GET/POST/PUT /projects/:id/decisions

### Planification
- GET/POST/PUT /projects/:id/wbs
- GET/POST/PUT /wbs/:wid/tasks
- GET/POST /projects/:id/reports — reporting hebdo.

### Risques / RAID
- GET/POST/PUT /projects/:id/risks
- GET /projects/:id/risks/matrix — placement matrice 5x5.
- GET/POST/PUT /projects/:id/raid

### Changements / Qualité / Livraison
- GET/POST/PUT /projects/:id/changes — change log PDCA.
- GET/POST/PUT /projects/:id/quality — DoD/checklists/tests.
- GET/POST/PUT /projects/:id/deliveries — plan de livraison, archivage.

### Exports
- POST /projects/:id/export/pdf — dossier BC1/BC2 (structure officielle).
- POST /projects/:id/export/slides — template 10-15 slides.
- POST /projects/:id/export/json
- POST /projects/:id/export/yaml
- POST /projects/:id/export/annexes — PNG/CSV (tables, matrices).

### IA
- POST /ai/:mode — body : { projectId, section, payload }. Modes : coach | structuration | controle.
