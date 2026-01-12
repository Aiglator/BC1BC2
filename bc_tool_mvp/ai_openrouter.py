"""
Module d'intégration avec OpenRouter
Fournit des fonctions d'assistance IA en mode COACH
"""
import os
import requests
from typing import Optional
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini")
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"


def call_openrouter(prompt: str, model: Optional[str] = None) -> Optional[str]:
    """
    Appelle l'API OpenRouter avec un prompt
    Retourne la réponse ou None en cas d'erreur
    """
    if not OPENROUTER_API_KEY or OPENROUTER_API_KEY == "your_api_key_here":
        return " Erreur : Clé API OpenRouter non configurée. Veuillez créer un fichier .env avec votre clé OPENROUTER_API_KEY."

    model_to_use = model or OPENROUTER_MODEL

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://localhost",
        "X-Title": "BC Tool MVP"
    }

    payload = {
        "model": model_to_use,
        "messages": [
            {
                "role": "system",
                "content": "Tu es un coach en gestion de projet digital. Tu aides à structurer, vérifier et améliorer les analyses stratégiques. Tu ne dois JAMAIS inventer de données ou de contenu. Tu analyses uniquement ce qui est fourni."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    }

    try:
        response = requests.post(OPENROUTER_URL, headers=headers, json=payload, timeout=30)
        response.raise_for_status()
        data = response.json()

        if 'choices' in data and len(data['choices']) > 0:
            return data['choices'][0]['message']['content']
        else:
            return f" Erreur : Réponse API invalide - {data}"

    except requests.exceptions.Timeout:
        return " Erreur : Timeout de l'API (>30s)"
    except requests.exceptions.RequestException as e:
        return f" Erreur réseau : {str(e)}"
    except Exception as e:
        return f" Erreur inattendue : {str(e)}"


def coach_qqoqccp(data: dict) -> str:
    """
    Analyse QQOQCCP en mode coach
    Vérifie la cohérence, identifie les manques, suggère des améliorations
    """
    prompt = f"""
Tu analyses un QQOQCCP (Qui Quoi Où Quand Comment Combien Pourquoi) pour un projet digital.

**Données fournies :**
- QUI : {data.get('qui', 'Non renseigné')}
- QUOI : {data.get('quoi', 'Non renseigné')}
- OÙ : {data.get('ou', 'Non renseigné')}
- QUAND : {data.get('quand', 'Non renseigné')}
- COMMENT : {data.get('comment', 'Non renseigné')}
- COMBIEN : {data.get('combien', 'Non renseigné')}
- POURQUOI : {data.get('pourquoi', 'Non renseigné')}

**Ton rôle (COACH) :**
1. **Cohérence** : Identifie ce qui est cohérent et bien défini
2. **Points manquants** : Liste les éléments vides ou incomplets
3. **Améliorations suggérées** : Propose des questions à poser à l'utilisateur pour compléter (sans inventer de réponses)

**Format attendu :**
###  Points cohérents
[Liste]

###  Points manquants ou incomplets
[Liste]

###  Suggestions d'amélioration
[Questions à poser à l'utilisateur]
"""

    return call_openrouter(prompt)


def coach_pestel(data: list) -> str:
    """
    Analyse PESTEL en mode coach
    Vérifie que toutes les catégories sont couvertes et cohérentes
    """
    categories = {item['category']: item for item in data}

    prompt = f"""
Tu analyses un PESTEL (Politique, Économique, Social, Technologique, Environnemental, Légal) pour un projet digital.

**Données fournies :**
"""

    for cat in ['Politique', 'Économique', 'Social', 'Technologique', 'Environnemental', 'Légal']:
        if cat in categories:
            item = categories[cat]
            prompt += f"""
**{cat} :**
- Observation : {item.get('observation', 'Non renseigné')}
- Impact : {item.get('impact', 'Non renseigné')}
- Décision : {item.get('decision', 'Non renseigné')}
"""
        else:
            prompt += f"\n**{cat} :** Non analysé\n"

    prompt += """
**Ton rôle (COACH) :**
1. Identifie les catégories complètes et pertinentes
2. Liste les catégories manquantes ou incomplètes
3. Suggère des questions à poser pour améliorer l'analyse (sans inventer de réponses)

**Format attendu :**
###  Catégories bien traitées
[Liste]

###  Catégories manquantes ou incomplètes
[Liste]

###  Questions à poser à l'utilisateur
[Liste de questions précises]
"""

    return call_openrouter(prompt)


def coach_swot(data: list) -> str:
    """
    Analyse SWOT en mode coach
    Suggère 3 décisions stratégiques basées UNIQUEMENT sur les données fournies
    """
    forces = [item['content'] for item in data if item['category'] == 'Forces']
    faiblesses = [item['content'] for item in data if item['category'] == 'Faiblesses']
    opportunites = [item['content'] for item in data if item['category'] == 'Opportunités']
    menaces = [item['content'] for item in data if item['category'] == 'Menaces']

    prompt = f"""
Tu analyses un SWOT (Forces, Faiblesses, Opportunités, Menaces) pour un projet digital.

**Données fournies :**

**FORCES :**
{chr(10).join(f"- {f}" for f in forces) if forces else "Aucune force renseignée"}

**FAIBLESSES :**
{chr(10).join(f"- {f}" for f in faiblesses) if faiblesses else "Aucune faiblesse renseignée"}

**OPPORTUNITÉS :**
{chr(10).join(f"- {o}" for o in opportunites) if opportunites else "Aucune opportunité renseignée"}

**MENACES :**
{chr(10).join(f"- {m}" for m in menaces) if menaces else "Aucune menace renseignée"}

**Ton rôle (COACH) :**
Basé UNIQUEMENT sur les éléments ci-dessus (sans rien inventer), propose :

1. **1 décision basée sur une FORCE** : Comment exploiter cette force ?
2. **1 décision basée sur une FAIBLESSE** : Comment corriger cette faiblesse ?
3. **1 décision basée sur une MENACE** : Comment atténuer cette menace ?

Si un élément manque (ex: pas de forces), indique clairement "Données manquantes - impossible de suggérer une décision".

**Format attendu :**
###  Décision basée sur une force
[Décision concrète]

###  Décision basée sur une faiblesse
[Décision concrète]

### 🛡️ Décision basée sur une menace
[Décision concrète]
"""

    return call_openrouter(prompt)


def generate_pestel_json(context: dict) -> str:
    """
    GÇ¸nÇùre un PESTEL complet en JSON avec rÇ¸sumÇ¸s
    """
    prompt = f"""
Tu crÇ¸es un PESTEL opÇ¸rationnel pour un projet digital. Concentre-toi sur des facteurs factuels et actionnables.
Projet : {context.get('project_name', 'Projet')}
Client : {context.get('client', 'Inconnu')}
Contexte : {context.get('context', '')[:800]}

Synthèse QQOQCCP (si disponible) : {context.get('qqoqccp', '')[:800]}

Rappel : tu dois RÉPONDRE UNIQUEMENT en JSON valide, sans texte avant ou aprÇùs.

Structure attendue :
{{
  "pestel": [
    {{
      "category": "Politique",
      "observation": "...",
      "impact": "...",
      "decision": "...",
      "resume": "Synthèse en 2 phrases pour aider le SWOT"
    }},
    {{
      "category": "Économique",
      "observation": "...",
      "impact": "...",
      "decision": "...",
      "resume": "..."
    }},
    {{
      "category": "Social",
      "observation": "...",
      "impact": "...",
      "decision": "...",
      "resume": "..."
    }},
    {{
      "category": "Technologique",
      "observation": "...",
      "impact": "...",
      "decision": "...",
      "resume": "..."
    }},
    {{
      "category": "Environnemental",
      "observation": "...",
      "impact": "...",
      "decision": "...",
      "resume": "..."
    }},
    {{
      "category": "Légal",
      "observation": "...",
      "impact": "...",
      "decision": "...",
      "resume": "..."
    }}
  ],
  "global_resume": "Synthèse courte PESTEL",
  "swot_clues": {{
    "Forces": "Ce qui semble Çût requalifiable en force interne",
    "Faiblesses": "Ce qui souligne des fragilitÇ¸s internes",
    "Opportunités": "Pistes d'opportunités issues du contexte",
    "Menaces": "Risques externes majeurs"
  }}
}}
"""
    return call_openrouter(prompt)


def generate_swot_json(context: dict) -> str:
    """
    GÇ¸nÇùre un SWOT prÇ°t Çÿ l'emploi basÇ¸ sur le PESTEL/QQOQCCP
    """
    prompt = f"""
Tu proposes un SWOT direct exploitables pour le projet suivant (en franÇais):
Projet : {context.get('project_name', 'Projet')}
Client : {context.get('client', 'Inconnu')}
Contexte : {context.get('context', '')[:800]}
Synthèse PESTEL : {context.get('pestel_resume', '')[:800]}

Rappel : tu dois RÉPONDRE UNIQUEMENT en JSON valide, sans texte avant ou aprÇùs.

Structure attendue :
{{
  "swot": {{
    "Forces": ["...", "..."],
    "Faiblesses": ["...", "..."],
    "Opportunités": ["...", "..."],
    "Menaces": ["...", "..."]
  }},
  "swot_resume": "Résumé en 3 phrases maximum",
  "pestel_links": "Quelles catÇ¸gories PESTEL sont les plus liées Çÿ ce SWOT"
}}
"""
    return call_openrouter(prompt)


def generate_cross_summaries(pestel_data: list, swot_data: list) -> str:
    """
    Produit un rÇ¸sumÇ¸ croise PESTEL <-> SWOT pour guider l'utilisateur
    """
    prompt = f"""
Tu dois relier les analyses PESTEL et SWOT pour aider l'Ç¸quipe projet.

PESTEL (brut) : {pestel_data}
SWOT (brut) : {swot_data}

Format attendu (markdown) :
### RÇ¸sumÇ¸ PESTEL
- ...

### RÇ¸sumÇ¸ SWOT
- ...

### Pont PESTEL -> SWOT (ce qui peut devenir Force/Faiblesse/Opportunité/Menace)
- ...

### Pont SWOT -> PESTEL (ce qu'il faut revalider dans le contexte PESTEL)
- ...
"""
    return call_openrouter(prompt)


def generate_collab_message(context: dict) -> str:
    """CrÇ¸e un court message de synthèse pour le tchat d'Ç¸quipe"""
    prompt = f"""
RÇ¸dige un court message (5 phrases max) en franÇais pour le tchat d'Ç¸quipe du projet {context.get('project_name', 'Projet')}.
Objectif : donner un plan d'actions concret pour la prochaine heure en t'appuyant sur le contexte ci-dessous.
Contexte projet : {context.get('context', '')[:600]}
Points PESTEL : {context.get('pestel_resume', '')[:400]}
Points SWOT : {context.get('swot_resume', '')[:400]}
"""
    return call_openrouter(prompt)
