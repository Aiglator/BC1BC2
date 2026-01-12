"""
Page SWOT (Forces, Faiblesses, Opportunités, Menaces)
4 listes + IA Coach + génération JSON et résumés croisés
"""
import json
import streamlit as st
from db import execute_query, execute_update, row_to_dict
from ai_openrouter import coach_swot, generate_swot_json, generate_cross_summaries
from analysis_links import build_structured_swot, save_analysis_links, get_analysis_links

st.set_page_config(page_title="SWOT", page_icon="🧭", layout="wide")

# Vérifier authentification et projet actif
if 'user' not in st.session_state or st.session_state.user is None:
    st.error(" Vous devez être connecté")
    st.stop()

if not st.session_state.active_project_id:
    st.warning(" Aucun projet actif. Sélectionnez un projet d'abord.")
    st.stop()

project_id = st.session_state.active_project_id

st.title("🧭 Analyse SWOT")
st.info("**SWOT** = Strengths (Forces), Weaknesses (Faiblesses), Opportunities (Opportunités), Threats (Menaces)")

# Catégories SWOT
categories = {
    'Forces': ('', 'Points forts internes du projet'),
    'Faiblesses': ('', 'Points faibles internes du projet'),
    'Opportunités': ('', 'Facteurs externes positifs'),
    'Menaces': ('🛑', 'Facteurs externes négatifs')
}

category_aliases = {
    'OpportunitÇ¸s': 'Opportunités',
    'Menaces': 'Menaces',
    'Faiblesses': 'Faiblesses',
    'Forces': 'Forces'
}

# Récupérer les données existantes
raw_results = execute_query("SELECT * FROM swot WHERE project_id = ? ORDER BY category, id", (project_id,))
swot_rows = []
for r in raw_results:
    row = row_to_dict(r)
    canonical = category_aliases.get(row.get('category'), row.get('category'))
    if canonical != row.get('category'):
        execute_update("UPDATE swot SET category = ? WHERE id = ?", (canonical, row['id']))
        row['category'] = canonical
    swot_rows.append(row)

existing_data = {}
for row in swot_rows:
    existing_data.setdefault(row['category'], []).append(row)

analysis_links = get_analysis_links(project_id)

# Génération IA
st.subheader(" Génération IA (SWOT structuré)")
st.caption("L'IA peut proposer un SWOT complet basé sur le PESTEL/QQOQCCP existant.")

col_gen1, col_gen2 = st.columns([1, 3])
with col_gen1:
    replace_existing = st.checkbox("Remplacer les entrées existantes", value=False)
    if st.button("Générer un SWOT JSON", type="primary", use_container_width=True):
        project = execute_query("SELECT * FROM projects WHERE id = ?", (project_id,))
        project_data = row_to_dict(project[0]) if project else {}
        pestel_resume = analysis_links.get('pestel_resume') or ''

        context = {
            "project_name": project_data.get('name', ''),
            "client": project_data.get('client', ''),
            "context": project_data.get('context', ''),
            "pestel_resume": pestel_resume
        }

        with st.spinner("Génération SWOT en cours..."):
            response = generate_swot_json(context)
            try:
                parsed = json.loads(response)
            except Exception as e:
                st.error(f" Réponse IA non JSON : {str(e)}\n\nAperçu : {response[:400]}")
                st.stop()

            if replace_existing:
                execute_update("DELETE FROM swot WHERE project_id = ?", (project_id,))

            swot_payload = parsed.get('swot', {})
            created = 0
            for cat, items in swot_payload.items():
                canonical = category_aliases.get(cat, cat)
                for content in items:
                    if not content:
                        continue
                    execute_update(
                        "INSERT INTO swot (project_id, category, content) VALUES (?, ?, ?)",
                        (project_id, canonical, content)
                    )
                    created += 1

            swot_resume = parsed.get('swot_resume', '')
            pestel_links = parsed.get('pestel_links')
            save_analysis_links(
                project_id,
                swot_resume=swot_resume,
                swot_to_pestel=json.dumps(pestel_links, ensure_ascii=False) if isinstance(pestel_links, (dict, list)) else pestel_links
            )

            st.success(f" SWOT généré ({created} éléments)")
            st.rerun()

with col_gen2:
    st.markdown("""
    **Ce que fait l'IA :**
    - Propose des Forces/Faiblesses/Opportunités/Menaces cohérentes
    - Ajoute un résumé SWOT court
    - Liste les points PESTEL à revalider
    """)

st.divider()

st.subheader("Remplissez l'analyse SWOT")

# Afficher chaque catégorie
for category, (icon, description) in categories.items():
    st.markdown(f"### {icon} {category}")
    st.caption(description)

    # Afficher les éléments existants
    items = existing_data.get(category, [])

    if items:
        for item in items:
            col1, col2 = st.columns([5, 1])
            with col1:
                st.text(f"• {item['content']}")
            with col2:
                if st.button("", key=f"delete_{category}_{item['id']}"):
                    execute_update("DELETE FROM swot WHERE id = ?", (item['id'],))
                    st.rerun()

    # Formulaire pour ajouter un élément
    with st.form(f"swot_add_{category}"):
        new_item = st.text_input(
            f"Ajouter un élément à {category}",
            placeholder=f"Ex: {description}",
            label_visibility="collapsed"
        )
        submit = st.form_submit_button(f" Ajouter à {category}")

        if submit and new_item:
            execute_update(
                "INSERT INTO swot (project_id, category, content) VALUES (?, ?, ?)",
                (project_id, category, new_item)
            )
            st.success(f" Ajouté à {category}")
            st.rerun()

    st.divider()

# Tableau récapitulatif
st.subheader(" Matrice SWOT")

col1, col2 = st.columns(2)

with col1:
    st.markdown("####  Forces")
    forces = existing_data.get('Forces', [])
    if forces:
        for item in forces:
            st.markdown(f"- {item['content']}")
    else:
        st.caption("_Aucune force renseignée_")

    st.markdown("####  Faiblesses")
    faiblesses = existing_data.get('Faiblesses', [])
    if faiblesses:
        for item in faiblesses:
            st.markdown(f"- {item['content']}")
    else:
        st.caption("_Aucune faiblesse renseignée_")

with col2:
    st.markdown("####  Opportunités")
    opportunites = existing_data.get('Opportunités', [])
    if opportunites:
        for item in opportunites:
            st.markdown(f"- {item['content']}")
    else:
        st.caption("_Aucune opportunité renseignée_")

    st.markdown("#### 🛑 Menaces")
    menaces = existing_data.get('Menaces', [])
    if menaces:
        for item in menaces:
            st.markdown(f"- {item['content']}")
    else:
        st.caption("_Aucune menace renseignée_")

st.divider()

# JSON structuré + export
st.subheader("🧾 SWOT en JSON structuré")
structured_swot = build_structured_swot(swot_rows)
st.json(structured_swot)

st.download_button(
    "Télécharger ce SWOT (JSON)",
    data=json.dumps(structured_swot, ensure_ascii=False, indent=2),
    file_name="swot_structure.json",
    mime="application/json",
    use_container_width=True
)

st.divider()

# Pont SWOT -> PESTEL
st.subheader("🔗 Résumé pour alimenter/compléter le PESTEL")
if analysis_links.get('swot_resume'):
    st.markdown("**Résumé SWOT**")
    st.success(analysis_links['swot_resume'])

if analysis_links.get('swot_to_pestel'):
    st.markdown("**Points à vérifier côté PESTEL**")
    try:
        payload = json.loads(analysis_links['swot_to_pestel'])
        if isinstance(payload, dict):
            for key, value in payload.items():
                st.markdown(f"- **{key}** : {value}")
        else:
            st.write(analysis_links['swot_to_pestel'])
    except Exception:
        st.write(analysis_links['swot_to_pestel'])

if st.button("Générer un pont SWOT ➜ PESTEL", use_container_width=True):
    pestel_rows = [row_to_dict(r) for r in execute_query("SELECT * FROM pestel WHERE project_id = ?", (project_id,))]
    cross_summary = generate_cross_summaries(pestel_rows, swot_rows)
    save_analysis_links(project_id, swot_to_pestel=cross_summary)
    st.session_state['swot_cross'] = cross_summary
    st.rerun()

if 'swot_cross' in st.session_state:
    st.markdown(st.session_state['swot_cross'])

st.divider()

# Assistance IA
st.subheader("🧠 Assistant IA - 3 Décisions Stratégiques")

col1, col2 = st.columns([1, 3])

with col1:
    if st.button("Générer décisions IA", type="primary", use_container_width=True):
        results = execute_query("SELECT * FROM swot WHERE project_id = ?", (project_id,))

        if not results:
            st.warning(" Enregistrez au moins un élément SWOT avant de demander une analyse IA")
        else:
            with st.spinner(" Analyse en cours..."):
                data_list = [row_to_dict(r) for r in results]
                decisions = coach_swot(data_list)

                st.session_state['swot_ai_decisions'] = decisions
                st.rerun()

with col2:
    st.caption("L'IA va suggérer 3 décisions stratégiques basées UNIQUEMENT sur vos éléments SWOT")

# Afficher les décisions IA
if 'swot_ai_decisions' in st.session_state and st.session_state['swot_ai_decisions']:
    st.markdown("### 📌 Décisions Stratégiques")
    st.markdown(st.session_state['swot_ai_decisions'])
