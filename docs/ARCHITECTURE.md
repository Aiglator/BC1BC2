## Architecture fonctionnelle et technique

### Choix principaux
- Option A Web (prioritaire pour partage multi-postes) : Next.js (React) + NestJS (Express) + PostgreSQL + stockage fichiers (local ou S3/MinIO). Monolithe modulaire (API REST). Queue BullMQ pour exports/emails lourds.
- Option B Desktop Python (local-first) : PySide6/Tkinter + FastAPI embarquée + SQLite, sync cloud optionnelle. API locale REST.

### Modules (domaine)
- Auth/Users/Orgs/Teams/Invitations/Roles (RBAC projet).
- Projets + Templates + Versioning + Attachments + Audit log.
- BC1 : QQOQCCP/5W2H, PESTEL (radar/heatmap), SWOT (liaison PESTEL).
- Utilisateurs/Besoins : Personas, Journey, liens exigences.
- Objectifs/KPI : SMART + KPI + cohérence.
- Périmètre : IN/OUT, MoSCoW, alerte dérive périmètre.
- Gouvernance : Parties prenantes, RACI, Comités, Journal décisions.
- Planification : WBS, Tâches, Gantt simplifié, Reporting hebdo.
- Risques/RAID : registre, matrice 5x5, RAID log, liens PESTEL/Planning, synthèse.
- Changements/Qualité/Livraison/RETEX : change log PDCA, DoD/checklists/tests, plan de livraison, archivage lecture seule.
- Exports : PDF/Slides/JSON/YAML + annexes (PNG/CSV) + import JSON/YAML.
- IA OpenRouter : service interne (Coach/Structuration/Controle Qualité).

### Flux (Option A)
1. Front appelle API avec cookie httpOnly JWT; middleware RBAC vérifie projet et rôle.
2. API écrit PostgreSQL (données structurées) et stockage fichiers (preuves).
3. Tâches lourdes (exports PDF/Slides, emails) passent par queue BullMQ.
4. Service IA reçoit payload borné, applique cache, appels OpenRouter, renvoie suggestions.
5. Exports lisent DB + fichiers et génèrent PDF/Slides/JSON/YAML; versions stockées.

### Flux (Option B)
1. UI PySide appelle API FastAPI locale; auth locale (hash argon2/bcrypt) et RBAC projet.
2. SQLite pour données; dossiers locaux pour pièces jointes (zip chiffrable en option).
3. Exports réalisés localement (WeasyPrint/python-pptx); IA via OpenRouter si réseau.
4. Sync cloud (option) : push/pull projets (JSON/YAML) vers API distante.

### Stockage
- Données structurées : PostgreSQL (A) ou SQLite (B). Index sur clés étrangères, project_id, scores risques.
- Fichiers : local FS (A et B) ou S3/MinIO (A) avec option chiffrement.
- Versioning : table versions avec snapshot JSON + références exports.

### Sécurité
- Password hash bcrypt/argon2, cookies httpOnly + refresh, CSRF sur endpoints état (si front SSR).
- RBAC projet (admin/editor/view/export), contrôle module par module.
- Audit log toutes mutations (action, entity, diff hashé).
- Logs sans données sensibles; rate limit, validation d’entrée (DTO/CI form validation).
- RGPD : registre des données, consentement, purge sur demande, PII minimisée dans IA.

### IA OpenRouter
- Service dédié (IAService) avec prompts par module. Modes : coach, structuration, controle.
- Entrées filtrées/sanitized; cache des réponses (hash payload) pour limiter coûts.
- Timeouts + retries limités; fallback checklists offline si indisponible.
