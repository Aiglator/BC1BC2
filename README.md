## Outil BC1/BC2 – Pilotage complet (MVP 2 semaines)

### Objectif produit
- Application multi-projets pour cadrer (BC1) et piloter/livrer (BC2) avec modes Étudiant (guidé) et Jury (lecture).
- Couverture des modules obligatoires : QQOQCCP/5W2H, PESTEL (radar/heatmap), SWOT, Personas/Journey, SMART+KPI, MoSCoW, Gouvernance/RACI/Comités/Décisions, WBS+Gantt simplifié, Risques (matrice 5x5) + RAID, Changements (PDCA), Qualité (DoD/checklists/tests), Livraison/Archivage, RETEX.
- IA OpenRouter en 3 modes : Coach (questions/suggestions), Structuration (mise en tableau), Contrôle Qualité (incohérences/manquants). Jamais de contenu inventé.
- Exports obligatoires : PDF dossier BC1/BC2, slides (10-15), annexes (PNG/CSV), JSON/YAML (import/export).
- Stockage dual : Offline local (fichiers + DB locale) et Cloud (API + partage multi-postes).

### Options techniques (résumé)
- Option A Web (recommandée pour cloud/partage) : Front React/Next.js, API NestJS/Express, PostgreSQL, stockage fichiers local/S3, exports via Puppeteer/Marp, queue BullMQ.
- Option B Desktop Python (rapide offline) : PySide/Tkinter + FastAPI embarquée, SQLite, exports WeasyPrint/python-pptx, sync cloud optionnelle.

### Sécurité et RGPD
- Auth sécurisée (bcrypt/argon2), sessions httpOnly/JWT, RBAC projet (admin/editor/view/export).
- Audit log de toutes les mutations, logs sans données sensibles.
- Permissions par projet, invitations par token signé, option MFA si temps.
- RGPD : registre des traitements, base légale, durée, mesures de sécurité ; option chiffrement pièces jointes.

### IA (OpenRouter)
- Service dédié côté backend, prompts bornés par module, filtrage PII, cache de requêtes, rate limit et timeouts.
- Modes : Coach (questions), Structuration (tableaux), Contrôle Qualité (écarts/manquants/risques).

### Navigation clé (UX)
- Wizard step-by-step BC1 → BC2 avec barre d’avancement et codes couleur (statuts/risques).
- Dashboard : KPI, risques critiques, jalons, dérives.
- Mode Jury = lecture consolidée + annexes ; Mode Étudiant = édition guidée + aides IA.
