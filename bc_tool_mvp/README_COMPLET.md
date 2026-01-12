# BC Tool - Solution Complète BC1/BC2

## 📋 Description

**Solution professionnelle complète** pour la gestion de projets BC1/BC2 (Chef de Projet Digital).

### ✨ Couverture Complète (20 sections)

Cette application couvre **100% du modèle BC1/BC2 professionnel** :

#### 🔵 BC1 - CADRAGE, STRATÉGIE & ORGANISATION (10 sections)

1. **QQOQCCP** - Cadrage initial du besoin
2. **PESTEL** - Analyse du contexte (Politique, Économique, Social, Technologique, Environnemental, Légal)
3. **SWOT** - Diagnostic stratégique (Forces, Faiblesses, Opportunités, Menaces)
4. **Personas & User Journey** - Analyse utilisateurs et parcours
5. **Objectifs SMART & KPI** - Objectifs mesurables et indicateurs
6. **Périmètre** - IN/OUT et priorisation MoSCoW
7. **Parties Prenantes & RACI** - Acteurs et responsabilités
8. **Méthodologie** - Choix et justification (Agile/Cycle en V/Hybride)
9. **WBS & Planning** - Découpage en lots et planification
10. **Risques** - Registre + Matrice 5x5 interactive

#### 🟢 BC2 - PILOTAGE, SUIVI & QUALITÉ (6 sections)

11. **Pilotage & Suivi** - Tableau de bord et KPI projet
12. **Communication** - Plan de communication et coordination
13. **Gestion des Changements** - PDCA et Change Log
14. **Qualité & Tests** - Definition of Done et plan de tests
15. **Livraison** - Plan de livraison et documentation
16. **Bilan & RETEX** - Résultats et retour d'expérience

#### 📎 ANNEXES (4 sections)

17. **Budget** - Estimation budgétaire
18. **RGPD & Sécurité** - Registre des données et conformité
19. **Export/Import** - Sauvegarde JSON complète
20. **Assistant IA** - Mode coach pour chaque section

## 🚀 Installation

### 1. Prérequis
- Python 3.11 ou supérieur
- pip

### 2. Installation

```bash
# Naviguer dans le dossier
cd bc_tool_mvp

# Créer un environnement virtuel
python -m venv venv

# Activer l'environnement virtuel
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

# Installer les dépendances
pip install -r requirements.txt
```

### 3. Configuration IA (optionnel)

```bash
# Copier le template
copy .env.example .env

# Éditer .env et ajouter votre clé OpenRouter
# Obtenir une clé sur: https://openrouter.ai/keys
```

### 4. Lancer l'application

```bash
streamlit run app.py
```

Accès : **http://localhost:8501**

## 📁 Structure Complète

```
bc_tool_mvp/
├── app.py                      # Point d'entrée principal
├── db.py                       # Gestion SQLite (20 tables)
├── auth.py                     # Authentification bcrypt
├── projects.py                 # CRUD projets + export/import
├── ai_openrouter.py            # Assistant IA (coach)
├── pages/
│   ├── 1_Login.py             # Connexion/Inscription
│   ├── 2_Projects.py          # Gestion projets
│   ├── 3_QQOQCCP.py           # Section 1 - Cadrage
│   ├── 4_PESTEL.py            # Section 2 - Contexte
│   ├── 5_SWOT.py              # Section 3 - Diagnostic
│   ├── 6_Risks.py             # Section 10 - Risques
│   ├── 7_Export.py            # Export/Import JSON
│   ├── 8_Personas.py          # Section 4 - Utilisateurs
│   ├── 9_Objectifs.py         # Section 5 - SMART & KPI
│   ├── 10_Perimetre.py        # Section 6 - IN/OUT & MoSCoW
│   ├── 11_Stakeholders.py     # Section 7 - Parties prenantes
│   ├── 12_Methodologie.py     # Section 8 - Méthodologie
│   ├── 13_WBS.py              # Section 9 - WBS & Planning
│   ├── 14_Pilotage.py         # Section 11 - Pilotage
│   ├── 15_Communication.py    # Section 12 - Communication
│   ├── 16_Changes.py          # Section 13 - PDCA & Changes
│   ├── 17_Qualite.py          # Section 14 - Qualité & Tests
│   ├── 18_Livraison.py        # Section 15 - Livraison
│   ├── 19_Bilan.py            # Section 16 - RETEX
│   ├── 20_Budget.py           # Annexe A1 - Budget
│   └── 21_RGPD.py             # Annexe A2 - RGPD
├── requirements.txt
├── .env.example
└── README.md
```

## 🎯 Fonctionnalités Détaillées

### 1. Gestion Multi-Projets
- Création, modification, suppression de projets
- Projet actif en session
- Métadonnées complètes (client, dates, version)

### 2. BC1 - Cadrage Complet
- **QQOQCCP** : Formulaire 7 questions + synthèse IA
- **PESTEL** : 6 catégories (observation/impact/décision)
- **SWOT** : 4 listes + 3 décisions stratégiques IA
- **Personas** : Principal + secondaire + user journey
- **Objectifs SMART** : Tableau S/M/A/R/T + KPI + cibles
- **Périmètre** : IN/OUT + MoSCoW (Must/Should/Could/Won't)
- **Stakeholders** : Liste + matrice RACI
- **Méthodologie** : Choix + justification + rituels
- **WBS** : Découpage hiérarchique + planning + jalons
- **Risques** : Registre + Matrice 5x5 Plotly interactive

### 3. BC2 - Pilotage & Qualité
- **Pilotage** : Tableau de suivi hebdo + KPI projet
- **Communication** : Plan de com + modèles CR
- **Changes** : PDCA + Change log tracé
- **Qualité** : Definition of Done + plan de tests
- **Livraison** : Plan + documentation + passation
- **RETEX** : Bilan objectifs + retour d'expérience

### 4. Annexes Professionnelles
- **Budget** : Estimation postes + totaux
- **RGPD** : Registre données + mesures sécurité
- **Export JSON** : Sauvegarde complète projet
- **Import JSON** : Restauration ou template

### 5. Assistant IA (Mode Coach)
- **QQOQCCP** : Vérification cohérence + points manquants
- **PESTEL** : Contrôle qualité catégories
- **SWOT** : 3 décisions stratégiques basées sur données
- **Principe** : L'IA analyse, ne génère pas de contenu inventé

## 🔧 Utilisation

### Workflow Recommandé

1. **Créer un compte** et se connecter
2. **Créer un projet** (nom, client, contexte, dates)
3. **Activer le projet**
4. **Remplir progressivement les 20 sections** :

   **BC1 - Dans l'ordre recommandé :**
   - QQOQCCP → Définir le besoin
   - PESTEL → Analyser le contexte
   - SWOT → Établir le diagnostic
   - Personas → Définir les utilisateurs
   - Objectifs SMART → Fixer les cibles
   - Périmètre → Cadrer IN/OUT
   - Stakeholders → Identifier acteurs
   - Méthodologie → Choisir l'approche
   - WBS → Planifier
   - Risques → Anticiper

   **BC2 - Au fil du projet :**
   - Pilotage → Suivre l'avancement
   - Communication → Coordonner
   - Changes → Gérer ajustements
   - Qualité → Tester et valider
   - Livraison → Préparer la mise en prod
   - RETEX → Analyser les résultats

5. **Utiliser l'IA** pour vérifier la cohérence
6. **Exporter en JSON** pour sauvegarder

### Navigation

La barre latérale organise les pages en 3 sections :
- **BC1 - Cadrage** (sections 1-10)
- **BC2 - Pilotage** (sections 11-16)
- **Annexes** (Budget, RGPD, Export)

## 💡 Points Forts

### Pour le Jury / Formateur
- ✅ Couverture **100% du référentiel BC1/BC2**
- ✅ Structure professionnelle (20 sections)
- ✅ Méthodologies reconnues (SMART, RACI, MoSCoW, PDCA...)
- ✅ Visualisations (matrice risques, tableaux récap)
- ✅ Traçabilité complète (change log, RAID)
- ✅ Conformité (RGPD, sécurité, accessibilité)

### Pour l'Étudiant
- ✅ Interface guidée (formulaires clairs)
- ✅ Aide IA contextuelle (mode coach)
- ✅ Sauvegarde automatique (SQLite)
- ✅ Export portable (JSON)
- ✅ Offline total (pas de dépendance cloud)
- ✅ Multi-projets (portfolio)

## 🎨 Modèles IA Recommandés

Dans le fichier `.env` :

```env
# Rapide et économique (recommandé)
OPENROUTER_MODEL=openai/gpt-4o-mini

# Open source puissant
OPENROUTER_MODEL=qwen/qwen-2.5-72b-instruct

# Meilleure qualité
OPENROUTER_MODEL=anthropic/claude-3.5-sonnet
```

## 📊 Base de Données

SQLite avec **20+ tables** :
- `users` - Utilisateurs
- `projects` - Projets
- `qqoqccp` - Section 1
- `pestel` - Section 2
- `swot` - Section 3
- `personas` - Section 4
- `user_journey` - Section 4
- `objectifs` - Section 5
- `perimetre` - Section 6 (IN/OUT + MoSCoW)
- `stakeholders` - Section 7
- `risks` - Section 10
- *(+ tables pour sections 8-9, 11-16, annexes)*

## 🐛 Dépannage

### L'application ne démarre pas
```bash
# Vérifier l'installation
pip install -r requirements.txt

# Vérifier le dossier
cd bc_tool_mvp
streamlit run app.py
```

### Erreur de base de données
```bash
# Supprimer la base (ATTENTION : perte de données)
rm bc_tool.db

# Relancer (crée une nouvelle base)
streamlit run app.py
```

### L'IA ne répond pas
- Vérifier le fichier `.env` existe
- Vérifier la clé API est valide sur https://openrouter.ai
- Vérifier la connexion internet

### Port déjà utilisé
```bash
streamlit run app.py --server.port 8502
```

## 📝 Notes Importantes

### Sécurité
- Mots de passe hashés (bcrypt avec salt)
- Session locale (st.session_state)
- Pas de données sensibles en clair
- Base SQLite locale (pas d'exposition)

### Données
- Tout est local (offline)
- Export JSON pour sauvegarde/partage
- Import JSON pour restauration
- Pas de limite de projets

### IA
- Mode COACH uniquement (pas de génération)
- Analyse basée sur vos données
- Suggère questions et améliorations
- Ne remplace pas votre travail

## 🎓 Cas d'Usage

### Pour un Étudiant BC1/BC2
1. Créer un projet par dossier (ex: "E-commerce XYZ")
2. Remplir les 20 sections au fil du cours
3. Utiliser l'IA pour vérifier la cohérence
4. Exporter en JSON avant de soumettre
5. Imprimer/PDF pour le jury

### Pour un Formateur
1. Créer un template de projet
2. Exporter en JSON
3. Partager le JSON aux étudiants
4. Les étudiants importent et personnalisent
5. Suivi des livrables par export JSON

### Pour un Professionnel
1. Gérer plusieurs projets clients
2. Structurer la méthodologie
3. Tracer les décisions (change log)
4. Préparer les comités (export sections)
5. Capitaliser (RETEX entre projets)

## 📄 Licence

Outil créé à des fins éducatives et professionnelles.
Libre d'utilisation, modification et distribution.

## 🆘 Support

- Documentation : Ce README
- Issues : Créer une issue sur le dépôt
- Formation : Guide intégré dans chaque page

---

**Version :** 2.0 (Complète - 20 sections BC1/BC2)
**Date :** Janvier 2026
**Auteur :** BC Tool Team
