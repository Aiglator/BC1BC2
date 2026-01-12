# BC Tool MVP - Gestion de Projet BC1/BC2

## 📋 Description

MVP fonctionnel pour la gestion de projets BC1/BC2 (Chef de Projet Digital) en local avec :
- Authentification simple (bcrypt)
- CRUD Projets
- Analyses BC1 : QQOQCCP, PESTEL, SWOT
- Registre des risques avec matrice 5x5
- Export/Import JSON
- Assistant IA (mode coach) via OpenRouter

## 🚀 Installation

### 1. Prérequis
- Python 3.11 ou supérieur
- pip

### 2. Installation des dépendances

```bash
# Créer un environnement virtuel (recommandé)
python -m venv venv

# Activer l'environnement virtuel
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

# Installer les dépendances
pip install -r requirements.txt
```

### 3. Configuration de l'API OpenRouter (optionnel mais recommandé)

```bash
# Copier le fichier d'exemple
cp .env.example .env

# Éditer .env et ajouter votre clé API
# Obtenir une clé gratuite sur : https://openrouter.ai/keys
```

Éditez le fichier `.env` :
```env
OPENROUTER_API_KEY=your_api_key_here
OPENROUTER_MODEL=openai/gpt-4o-mini
```

**Modèles recommandés :**
- `openai/gpt-4o-mini` - Rapide, peu cher, bonne qualité (recommandé)
- `qwen/qwen-2.5-72b-instruct` - Open source, puissant
- `anthropic/claude-3.5-sonnet` - Meilleure qualité (plus cher)

### 4. Lancer l'application

```bash
streamlit run app.py
```

L'application sera accessible sur : **http://localhost:8501**

## 📁 Structure du Projet

```
bc_tool_mvp/
├── app.py                  # Point d'entrée principal
├── db.py                   # Gestion base de données SQLite
├── auth.py                 # Authentification (bcrypt)
├── projects.py             # CRUD projets + export/import
├── ai_openrouter.py        # Intégration IA OpenRouter
├── pages/
│   ├── 1_Login.py         # Page connexion/inscription
│   ├── 2_Projects.py      # Gestion projets
│   ├── 3_QQOQCCP.py       # Analyse QQOQCCP
│   ├── 4_PESTEL.py        # Analyse PESTEL
│   ├── 5_SWOT.py          # Analyse SWOT
│   ├── 6_Risks.py         # Registre des risques + matrice
│   └── 7_Export.py        # Export/Import JSON
├── requirements.txt        # Dépendances Python
├── .env.example           # Template configuration
└── README.md              # Ce fichier
```

## 🎯 Fonctionnalités

### 1. Authentification
- Création de compte (email + mot de passe)
- Connexion sécurisée (hash bcrypt)
- Session utilisateur

### 2. Gestion de Projets
- Créer, lister, modifier, supprimer des projets
- Projet actif en session
- Métadonnées : nom, client, contexte, dates, version

### 3. BC1 - QQOQCCP
- Formulaire complet (Qui/Quoi/Où/Quand/Comment/Combien/Pourquoi)
- Sauvegarde automatique
- Bouton IA : synthèse et recommandations

### 4. BC1 - PESTEL
- Formulaire par catégorie (Politique, Économique, Social, Technologique, Environnemental, Légal)
- Observation / Impact / Décision pour chaque catégorie
- Tableau récapitulatif
- Bouton IA : contrôle qualité

### 5. BC1 - SWOT
- 4 catégories : Forces, Faiblesses, Opportunités, Menaces
- Ajout/suppression d'éléments multi-lignes
- Matrice visuelle
- Bouton IA : 3 décisions stratégiques basées sur vos données

### 6. Registre des Risques
- CRUD complet des risques
- Probabilité (1-5) × Gravité (1-5) = Score
- Mesures de prévention + Plan B
- Owner + Statut
- Matrice 5x5 interactive (Plotly heatmap)
- Top risques par score

### 7. Export/Import JSON
- Export complet du projet (toutes les données)
- Import pour restaurer ou dupliquer un projet
- Format JSON lisible

### 8. Assistant IA (mode COACH)
- **QQOQCCP :** Analyse de cohérence, points manquants, suggestions
- **PESTEL :** Vérification complétude, questions à poser
- **SWOT :** 3 décisions stratégiques basées uniquement sur vos données
- **Important :** L'IA ne génère PAS de contenu inventé, elle analyse et guide

## 🔧 Utilisation

### Workflow recommandé

1. **Créer un compte** (onglet Inscription)
2. **Se connecter**
3. **Créer un projet** (onglet Projets)
4. **Activer le projet**
5. **Remplir les analyses BC1** :
   - QQOQCCP (contexte projet)
   - PESTEL (environnement)
   - SWOT (forces/faiblesses)
   - Risques (matrice)
6. **Utiliser l'IA** pour vérifier et améliorer vos analyses
7. **Exporter en JSON** pour sauvegarder

## 💡 Simplifications du MVP

Ce MVP se concentre sur l'essentiel :
- **Pas de RBAC avancé** : Un utilisateur = Ses projets
- **Pas de cloud** : Tout en local (SQLite)
- **Pas de Docker** : Run direct avec Python
- **IA en mode COACH uniquement** : Pas de génération automatique, seulement de l'aide à la structuration

## 🐛 Dépannage

### Erreur "Module not found"
```bash
pip install -r requirements.txt
```

### Base de données corrompue
```bash
# Supprimer la base et relancer (données perdues)
rm bc_tool.db
streamlit run app.py
```

### L'IA ne fonctionne pas
- Vérifiez que vous avez créé un fichier `.env` avec votre clé API OpenRouter
- Vérifiez que la clé est valide sur https://openrouter.ai
- Consultez les logs dans le terminal

### Port 8501 déjà utilisé
```bash
streamlit run app.py --server.port 8502
```

## 📝 Notes

- Les mots de passe sont hashés avec bcrypt (sécurité de base)
- La base SQLite est créée automatiquement au premier lancement
- Les sessions sont gérées via `st.session_state` (Streamlit)
- L'IA nécessite une connexion internet (API OpenRouter)

## 🎨 Personnalisation

### Changer le modèle IA
Éditez `.env` :
```env
OPENROUTER_MODEL=anthropic/claude-3.5-sonnet
```

### Modifier le port
```bash
streamlit run app.py --server.port 8080
```

## 📄 Licence

MVP créé pour un usage éducatif et professionnel. Libre d'utilisation et de modification.

---

**Auteur :** BC Tool MVP Team
**Version :** 1.0
**Date :** 2026-01
