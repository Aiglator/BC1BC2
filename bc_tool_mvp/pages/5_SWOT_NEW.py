"""
Page SWOT V3 - Format 4 Quadrants Professionnel
Avec visualisation, résumés IA automatiques, commentaires
"""
import json
import streamlit as st
import plotly.graph_objects as go
from db import execute_query, execute_update, row_to_dict
from ai_openrouter import generate_swot_json
from collab_tools import notify_section_update, save_section_summary
from section_widgets import section_toolbar, check_viewer_mode, ai_generate_button
from collaboration import can_user_edit_project

st.set_page_config(page_title="SWOT", page_icon="", layout="wide")

# Vérifier authentification
if 'user' not in st.session_state or st.session_state.user is None:
    st.error(" Vous devez être connecté")
    st.stop()

if not st.session_state.active_project_id:
    st.warning(" Aucun projet actif")
    st.stop()

project_id = st.session_state.active_project_id
user_id = st.session_state.user['id']

st.title(" Analyse SWOT")
st.info("**Matrice 4 quadrants** : Forces, Faiblesses (Internes) | Opportunités, Menaces (Externes)")

# ===========================
# CATÉGORIES SWOT
# ===========================

SWOT_CATEGORIES = {
    'Forces': {
        'icon': '',
        'color': '#7ED321',
        'description': 'Points forts internes de l\'organisation',
        'type': 'Interne',
        'valence': 'Positive'
    },
    'Faiblesses': {
        'icon': '',
        'color': '#F5A623',
        'description': 'Points faibles internes à améliorer',
        'type': 'Interne',
        'valence': 'Négative'
    },
    'Opportunités': {
        'icon': '',
        'color': '#4A90E2',
        'description': 'Facteurs externes favorables à saisir',
        'type': 'Externe',
        'valence': 'Positive'
    },
    'Menaces': {
        'icon': '',
        'color': '#D0021B',
        'description': 'Facteurs externes défavorables à anticiper',
        'type': 'Externe',
        'valence': 'Négative'
    }
}

# ===========================
# RÉCUPÉRER DONNÉES
# ===========================

swot_data = {'Forces': [], 'Faiblesses': [], 'Opportunités': [], 'Menaces': []}
results = execute_query("SELECT * FROM swot WHERE project_id = ?", (project_id,))
for row in results:
    data = row_to_dict(row)
    cat = data['category']
    if cat in swot_data:
        swot_data[cat].append(data)

# ===========================
# GÉNÉRATION IA
# ===========================

st.subheader(" Génération Automatique avec IA")

def generate_swot_ai():
    """Génère le SWOT complet avec l'IA basé sur PESTEL"""
    # Récupérer contexte
    project = execute_query("SELECT * FROM projects WHERE id = ?", (project_id,))
    project_data = row_to_dict(project[0]) if project else {}

    # Récupérer résumé PESTEL
    from collab_tools import get_section_summary
    pestel_resume = get_section_summary(project_id, 'PESTEL')

    context = {
        "project_name": project_data.get('name', ''),
        "client": project_data.get('client', ''),
        "context": project_data.get('context', ''),
        "pestel_resume": pestel_resume or "Non disponible"
    }

    response = generate_swot_json(context)

    try:
        parsed = json.loads(response)
    except Exception as e:
        st.error(f" Erreur parsing JSON: {e}")
        st.code(response[:500])
        return False

    # Supprimer anciennes données
    execute_update("DELETE FROM swot WHERE project_id = ?", (project_id,))

    # Ajouter nouvelles données
    swot_json = parsed.get('swot', {})
    for cat in SWOT_CATEGORIES.keys():
        items = swot_json.get(cat, [])
        for item in items:
            execute_update(
                "INSERT INTO swot (project_id, category, content) VALUES (?, ?, ?)",
                (project_id, cat, item)
            )

    # Sauvegarder résumé
    swot_resume = parsed.get('swot_resume', '')
    if swot_resume:
        save_section_summary(project_id, 'SWOT', swot_resume, auto=True)

    # Notifier
    notify_section_update(project_id, 'SWOT', user_id, "généré par IA")

    return True

ai_generate_button("SWOT", generate_swot_ai, project_id, user_id)

st.divider()

# ===========================
# VISUALISATION 4 QUADRANTS
# ===========================

st.subheader(" Matrice SWOT")

# Créer la visualisation en 4 quadrants
col1, col2 = st.columns(2)

with col1:
    # FORCES (en haut à gauche)
    st.markdown(
        f"""<div style='background: linear-gradient(135deg, {SWOT_CATEGORIES['Forces']['color']} 0%, #66E084 100%);
        padding: 20px; border-radius: 10px; min-height: 250px; color: white;'>
        <h3>{SWOT_CATEGORIES['Forces']['icon']} FORCES (Strengths)</h3>
        <p style='font-size: 0.9em; opacity: 0.9;'>Interne - Positif</p>
        <p><strong>{len(swot_data['Forces'])} élément(s)</strong></p>
        </div>""",
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # FAIBLESSES (en bas à gauche)
    st.markdown(
        f"""<div style='background: linear-gradient(135deg, {SWOT_CATEGORIES['Faiblesses']['color']} 0%, #FFB84D 100%);
        padding: 20px; border-radius: 10px; min-height: 250px; color: white;'>
        <h3>{SWOT_CATEGORIES['Faiblesses']['icon']} FAIBLESSES (Weaknesses)</h3>
        <p style='font-size: 0.9em; opacity: 0.9;'>Interne - Négatif</p>
        <p><strong>{len(swot_data['Faiblesses'])} élément(s)</strong></p>
        </div>""",
        unsafe_allow_html=True
    )

with col2:
    # OPPORTUNITÉS (en haut à droite)
    st.markdown(
        f"""<div style='background: linear-gradient(135deg, {SWOT_CATEGORIES['Opportunités']['color']} 0%, #6BA3E8 100%);
        padding: 20px; border-radius: 10px; min-height: 250px; color: white;'>
        <h3>{SWOT_CATEGORIES['Opportunités']['icon']} OPPORTUNITÉS (Opportunities)</h3>
        <p style='font-size: 0.9em; opacity: 0.9;'>Externe - Positif</p>
        <p><strong>{len(swot_data['Opportunités'])} élément(s)</strong></p>
        </div>""",
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # MENACES (en bas à droite)
    st.markdown(
        f"""<div style='background: linear-gradient(135deg, {SWOT_CATEGORIES['Menaces']['color']} 0%, #E84855 100%);
        padding: 20px; border-radius: 10px; min-height: 250px; color: white;'>
        <h3>{SWOT_CATEGORIES['Menaces']['icon']} MENACES (Threats)</h3>
        <p style='font-size: 0.9em; opacity: 0.9;'>Externe - Négatif</p>
        <p><strong>{len(swot_data['Menaces'])} élément(s)</strong></p>
        </div>""",
        unsafe_allow_html=True
    )

st.divider()

# ===========================
# FORMULAIRE PAR QUADRANT
# ===========================

st.subheader(" Remplir les quadrants")

# Vérifier mode viewer
is_viewer = check_viewer_mode(project_id, user_id)

tabs = st.tabs([f"{info['icon']} {cat}" for cat, info in SWOT_CATEGORIES.items()])

for idx, (cat, info) in enumerate(SWOT_CATEGORIES.items()):
    with tabs[idx]:
        st.markdown(f"### {info['icon']} {cat}")
        st.caption(f"{info['description']} | {info['type']} - {info['valence']}")

        # Afficher éléments existants
        items = swot_data[cat]

        if items:
            st.markdown(f"**{len(items)} élément(s) identifié(s):**")
            for item in items:
                col_item1, col_item2 = st.columns([5, 1])
                with col_item1:
                    st.markdown(f"- {item['content']}")
                with col_item2:
                    if not is_viewer and can_user_edit_project(project_id, user_id):
                        if st.button("", key=f"del_swot_{item['id']}"):
                            execute_update("DELETE FROM swot WHERE id = ?", (item['id'],))
                            notify_section_update(project_id, f'SWOT-{cat}', user_id, "modifié")
                            st.rerun()

            st.divider()

        # Formulaire d'ajout
        if not is_viewer:
            with st.form(f"swot_add_{cat}"):
                new_item = st.text_area(
                    f"Ajouter un élément dans {cat}",
                    placeholder=f"Ex pour {cat}: ...",
                    height=80
                )

                submit = st.form_submit_button(f" Ajouter à {cat}", type="primary")

                if submit:
                    if new_item.strip():
                        execute_update(
                            "INSERT INTO swot (project_id, category, content) VALUES (?, ?, ?)",
                            (project_id, cat, new_item.strip())
                        )
                        notify_section_update(project_id, f'SWOT-{cat}', user_id)
                        st.success(f" Ajouté à {cat}")
                        st.rerun()
                    else:
                        st.error(" Le contenu ne peut pas être vide")

st.divider()

# ===========================
# STRATÉGIES SWOT
# ===========================

st.subheader(" Stratégies SWOT")

if all([len(swot_data[cat]) > 0 for cat in SWOT_CATEGORIES.keys()]):
    st.success(" Tous les quadrants sont remplis")

    st.markdown("""
    **Stratégies recommandées basées sur votre SWOT:**

    1. **Stratégies SO (Forces × Opportunités)**: Utiliser vos forces pour saisir les opportunités
    2. **Stratégies WO (Faiblesses × Opportunités)**: Compenser vos faiblesses pour profiter des opportunités
    3. **Stratégies ST (Forces × Menaces)**: Utiliser vos forces pour réduire les menaces
    4. **Stratégies WT (Faiblesses × Menaces)**: Plans de défense face aux menaces en considérant vos faiblesses
    """)

    # Générer recommandations avec IA
    if st.button(" Générer recommandations stratégiques avec IA"):
        all_swot = {cat: [item['content'] for item in swot_data[cat]] for cat in SWOT_CATEGORIES.keys()}

        prompt = f"""Basé sur cette analyse SWOT, propose 3 recommandations stratégiques concrètes:

Forces: {', '.join(all_swot['Forces'])}
Faiblesses: {', '.join(all_swot['Faiblesses'])}
Opportunités: {', '.join(all_swot['Opportunités'])}
Menaces: {', '.join(all_swot['Menaces'])}

Format:
1. Stratégie SO: [description]
2. Stratégie WO: [description]
3. Stratégie ST: [description]

Réponds UNIQUEMENT avec les 3 stratégies."""

        from ai_openrouter import call_openrouter
        strategies = call_openrouter(prompt)

        st.info(strategies)

        # Sauvegarder comme résumé
        save_section_summary(project_id, 'SWOT-Strategies', strategies, auto=True)
else:
    st.warning(" Remplissez les 4 quadrants pour générer des recommandations stratégiques")

st.divider()

# ===========================
# EXPORT JSON
# ===========================

st.subheader(" Export SWOT JSON")

if st.button(" Télécharger SWOT en JSON"):
    swot_export = {cat: [item['content'] for item in swot_data[cat]] for cat in SWOT_CATEGORIES.keys()}

    st.download_button(
        label=" Télécharger swot.json",
        data=json.dumps(swot_export, ensure_ascii=False, indent=2),
        file_name=f"swot_project_{project_id}.json",
        mime="application/json"
    )

# ===========================
# TOOLBAR (résumés, contexte, commentaires)
# ===========================

section_toolbar(project_id, 'SWOT', user_id)
