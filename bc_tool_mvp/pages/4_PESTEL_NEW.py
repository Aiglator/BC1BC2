"""
Page PESTEL V3 - Format Hexagonal Professionnel
Avec visualisation, résumés IA automatiques, commentaires
"""
import json
import streamlit as st
import plotly.graph_objects as go
from db import execute_query, execute_update, row_to_dict
from ai_openrouter import generate_pestel_json
from collab_tools import notify_section_update, save_section_summary
from section_widgets import section_toolbar, check_viewer_mode, ai_generate_button
from collaboration import can_user_edit_project

st.set_page_config(page_title="PESTEL", page_icon="", layout="wide")

# Vérifier authentification
if 'user' not in st.session_state or st.session_state.user is None:
    st.error(" Vous devez être connecté")
    st.stop()

if not st.session_state.active_project_id:
    st.warning(" Aucun projet actif")
    st.stop()

project_id = st.session_state.active_project_id
user_id = st.session_state.user['id']

st.title(" Analyse PESTEL")
st.info("**Analyse hexagonale** : Politique, Économique, Socioculturel, Technologique, Écologique, Légal")

# ===========================
# CATÉGORIES PESTEL
# ===========================

PESTEL_CATEGORIES = {
    'Politique': {
        'icon': '',
        'color': '#4A90E2',
        'description': 'Stabilité politique, réglementations gouvernementales, politiques fiscales'
    },
    'Économique': {
        'icon': '',
        'color': '#F5A623',
        'description': 'Croissance économique, taux de change, inflation, pouvoir d\'achat'
    },
    'Socioculturel': {
        'icon': '',
        'color': '#BD10E0',
        'description': 'Démographie, culture, attitudes, modes de vie'
    },
    'Technologique': {
        'icon': '',
        'color': '#7ED321',
        'description': 'Innovation, R&D, automatisation, infrastructure technologique'
    },
    'Écologique': {
        'icon': '',
        'color': '#50E3C2',
        'description': 'Impact environnemental, développement durable, ressources naturelles'
    },
    'Légal': {
        'icon': '',
        'color': '#D0021B',
        'description': 'Législation, normes, droits, conformité'
    }
}

# ===========================
# RÉCUPÉRER DONNÉES
# ===========================

pestel_data = {}
results = execute_query("SELECT * FROM pestel WHERE project_id = ?", (project_id,))
for row in results:
    data = row_to_dict(row)
    pestel_data[data['category']] = data

# ===========================
# GÉNÉRATION IA
# ===========================

st.subheader(" Génération Automatique avec IA")

def generate_pestel_ai():
    """Génère le PESTEL complet avec l'IA"""
    # Récupérer contexte projet
    project = execute_query("SELECT * FROM projects WHERE id = ?", (project_id,))
    project_data = row_to_dict(project[0]) if project else {}

    qqoqccp = execute_query("SELECT * FROM qqoqccp WHERE project_id = ?", (project_id,))
    qqoqccp_data = row_to_dict(qqoqccp[0]) if qqoqccp else {}

    context = {
        "project_name": project_data.get('name', ''),
        "client": project_data.get('client', ''),
        "context": project_data.get('context', ''),
        "qqoqccp": json.dumps(qqoqccp_data) if qqoqccp_data else ""
    }

    response = generate_pestel_json(context)

    try:
        parsed = json.loads(response)
    except Exception as e:
        st.error(f" Erreur parsing JSON: {e}")
        st.code(response[:500])
        return False

    # Sauvegarder chaque catégorie
    for entry in parsed.get('pestel', []):
        cat = entry.get('category')

        # Normaliser le nom (Socioculturel vs Social)
        if cat == 'Social':
            cat = 'Socioculturel'
        if cat == 'Environnemental':
            cat = 'Écologique'

        if cat not in PESTEL_CATEGORIES:
            continue

        observation = entry.get('observation', '')
        impact = entry.get('impact', '')
        decision = entry.get('decision', '')
        resume = entry.get('resume', '')

        # Vérifier si existe
        if cat in pestel_data:
            execute_update(
                """UPDATE pestel
                   SET observation = ?, impact = ?, decision = ?, summary = ?, updated_at = CURRENT_TIMESTAMP
                   WHERE project_id = ? AND category = ?""",
                (observation, impact, decision, resume, project_id, cat)
            )
        else:
            execute_update(
                """INSERT INTO pestel (project_id, category, observation, impact, decision, summary)
                   VALUES (?, ?, ?, ?, ?, ?)""",
                (project_id, cat, observation, impact, decision, resume)
            )

    # Sauvegarder résumé global
    global_resume = parsed.get('global_resume', '')
    if global_resume:
        save_section_summary(project_id, 'PESTEL', global_resume, auto=True)

    # Notifier les membres
    notify_section_update(project_id, 'PESTEL', user_id, "généré par IA")

    return True

# Bouton génération
ai_generate_button("PESTEL", generate_pestel_ai, project_id, user_id)

st.divider()

# ===========================
# VISUALISATION HEXAGONALE
# ===========================

st.subheader(" Visualisation Hexagonale")

# Calculer score de complétude pour chaque catégorie (0-100%)
scores = {}
for cat in PESTEL_CATEGORIES.keys():
    if cat in pestel_data:
        data = pestel_data[cat]
        # Score basé sur le remplissage des champs
        filled = 0
        total = 4
        if data.get('observation'): filled += 1
        if data.get('impact'): filled += 1
        if data.get('decision'): filled += 1
        if data.get('summary'): filled += 1
        scores[cat] = (filled / total) * 100
    else:
        scores[cat] = 0

# Créer graphique hexagonal avec Plotly
categories_list = list(PESTEL_CATEGORIES.keys())
scores_list = [scores[cat] for cat in categories_list]
colors_list = [PESTEL_CATEGORIES[cat]['color'] for cat in categories_list]

# Fermer le polygone
categories_list_plot = categories_list + [categories_list[0]]
scores_list_plot = scores_list + [scores_list[0]]

fig = go.Figure()

# Ajouter le polygone rempli
fig.add_trace(go.Scatterpolar(
    r=scores_list_plot,
    theta=categories_list_plot,
    fill='toself',
    name='Complétude PESTEL',
    fillcolor='rgba(74, 144, 226, 0.3)',
    line=dict(color='rgb(74, 144, 226)', width=2)
))

fig.update_layout(
    polar=dict(
        radialaxis=dict(
            visible=True,
            range=[0, 100]
        )
    ),
    showlegend=False,
    height=500,
    title="Hexagone PESTEL - Niveau de complétude (%)"
)

st.plotly_chart(fig, use_container_width=True)

# Légende colorée
st.markdown("**Légende des catégories:**")
cols = st.columns(3)
for idx, (cat, info) in enumerate(PESTEL_CATEGORIES.items()):
    with cols[idx % 3]:
        score = scores.get(cat, 0)
        st.markdown(
            f"""<div style='background-color: {info['color']}; padding: 10px; border-radius: 5px; color: white; margin-bottom: 10px;'>
                <strong>{info['icon']} {cat}</strong><br>
                Complétude: {score:.0f}%
            </div>""",
            unsafe_allow_html=True
        )

st.divider()

# ===========================
# FORMULAIRE PAR CATÉGORIE
# ===========================

st.subheader(" Remplir les catégories")

# Vérifier mode viewer
is_viewer = check_viewer_mode(project_id, user_id)

# Tabs par catégorie
tabs = st.tabs([f"{info['icon']} {cat}" for cat, info in PESTEL_CATEGORIES.items()])

for idx, (cat, info) in enumerate(PESTEL_CATEGORIES.items()):
    with tabs[idx]:
        st.markdown(f"### {info['icon']} {cat}")
        st.caption(info['description'])

        # Récupérer données existantes
        existing = pestel_data.get(cat, {})

        if not is_viewer:
            with st.form(f"pestel_form_{cat}"):
                observation = st.text_area(
                    "Observation (faits, tendances)",
                    value=existing.get('observation', ''),
                    height=100,
                    placeholder="Quels sont les faits observables dans cette catégorie ?"
                )

                impact = st.text_area(
                    "Impact sur le projet",
                    value=existing.get('impact', ''),
                    height=100,
                    placeholder="Quel impact positif ou négatif sur votre projet ?"
                )

                decision = st.text_area(
                    "Décision / Action",
                    value=existing.get('decision', ''),
                    height=100,
                    placeholder="Quelle action entreprendre face à cet impact ?"
                )

                submit = st.form_submit_button(f" Sauvegarder {cat}", type="primary")

                if submit:
                    # Générer résumé automatique avec IA
                    summary_prompt = f"""Résume en 2 phrases maximum cette analyse PESTEL {cat}:
Observation: {observation}
Impact: {impact}
Décision: {decision}

Réponds UNIQUEMENT avec le résumé, sans préambule."""

                    from ai_openrouter import call_openrouter
                    summary = call_openrouter(summary_prompt)

                    if cat in pestel_data:
                        execute_update(
                            """UPDATE pestel
                               SET observation = ?, impact = ?, decision = ?, summary = ?, updated_at = CURRENT_TIMESTAMP
                               WHERE project_id = ? AND category = ?""",
                            (observation, impact, decision, summary, project_id, cat)
                        )
                    else:
                        execute_update(
                            """INSERT INTO pestel (project_id, category, observation, impact, decision, summary)
                               VALUES (?, ?, ?, ?, ?, ?)""",
                            (project_id, cat, observation, impact, decision, summary)
                        )

                    # Notifier
                    notify_section_update(project_id, f'PESTEL-{cat}', user_id)

                    st.success(f" {cat} sauvegardé avec résumé automatique !")
                    st.rerun()
        else:
            # Mode viewer - affichage seul
            st.markdown(f"**Observation:** {existing.get('observation', '_Non renseigné_')}")
            st.markdown(f"**Impact:** {existing.get('impact', '_Non renseigné_')}")
            st.markdown(f"**Décision:** {existing.get('decision', '_Non renseigné_')}")

        # Résumé automatique
        if existing.get('summary'):
            st.info(f"** Résumé IA:** {existing['summary']}")

st.divider()

# ===========================
# RÉSUMÉ GLOBAL PESTEL
# ===========================

st.subheader(" Résumé Global PESTEL")

all_summaries = [pestel_data[cat].get('summary', '') for cat in PESTEL_CATEGORIES.keys() if cat in pestel_data and pestel_data[cat].get('summary')]

if all_summaries:
    st.success(" Toutes les catégories ont un résumé")

    # Générer résumé global avec IA
    if st.button(" Générer résumé global avec IA"):
        combined = "\n\n".join([f"{cat}: {pestel_data[cat].get('summary', '')}" for cat in PESTEL_CATEGORIES.keys() if cat in pestel_data])

        prompt = f"""Synthétise l'analyse PESTEL complète en 3-4 phrases maximum.
Résumés par catégorie:
{combined}

Réponds UNIQUEMENT avec la synthèse finale."""

        from ai_openrouter import call_openrouter
        global_summary = call_openrouter(prompt)

        save_section_summary(project_id, 'PESTEL', global_summary, auto=True)
        st.success(" Résumé global sauvegardé !")
        st.info(global_summary)
else:
    st.warning(" Remplissez toutes les catégories pour générer un résumé global")

# ===========================
# TOOLBAR (résumés, contexte, commentaires)
# ===========================

section_toolbar(project_id, 'PESTEL', user_id)
