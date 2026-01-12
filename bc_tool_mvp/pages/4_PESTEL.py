"""
Page PESTEL (Politique, Économique, Social, Technologique, Environnemental, Légal)
Formulaire par catégorie + IA Coach + génération JSON et résumés croisés
"""
import json
import streamlit as st
import pandas as pd
from db import execute_query, execute_update, row_to_dict
from ai_openrouter import coach_pestel, generate_pestel_json, generate_cross_summaries
from analysis_links import build_structured_pestel, save_analysis_links, get_analysis_links

st.set_page_config(page_title="PESTEL", page_icon="", layout="wide")

# Vérifier authentification et projet actif
if 'user' not in st.session_state or st.session_state.user is None:
    st.error(" Vous devez être connecté")
    st.stop()

if not st.session_state.active_project_id:
    st.warning(" Aucun projet actif. Sélectionnez un projet d'abord.")
    st.stop()

project_id = st.session_state.active_project_id

st.title(" Analyse PESTEL")
st.info("**PESTEL** = Politique, Économique, Social, Technologique, Environnemental, Légal")

# Catégories PESTEL
categories = {
    'Politique': '',
    'Économique': '',
    'Social': '',
    'Technologique': '',
    'Environnemental': '',
    'Légal': ''
}

category_aliases = {
    'Ç%conomique': 'Économique',
    'LÇ¸gal': 'Légal'
}

# Récupérer les données existantes
raw_results = execute_query("SELECT * FROM pestel WHERE project_id = ? ORDER BY category", (project_id,))
pestel_rows = []
for r in raw_results:
    row = row_to_dict(r)
    canonical = category_aliases.get(row.get('category'), row.get('category'))
    if canonical != row.get('category'):
        execute_update("UPDATE pestel SET category = ? WHERE id = ?", (canonical, row['id']))
        row['category'] = canonical
    pestel_rows.append(row)
existing_data = {row['category']: row for row in pestel_rows}
analysis_links = get_analysis_links(project_id)

# Génération IA
st.subheader(" Génération IA (PESTEL structuré + résumés)")
st.caption("L'IA génère un PESTEL complet en JSON, avec un résumé pour alimenter le SWOT.")

col_gen1, col_gen2 = st.columns([1, 3])
with col_gen1:
    if st.button("Générer un PESTEL JSON", type="primary", use_container_width=True):
        project = execute_query("SELECT * FROM projects WHERE id = ?", (project_id,))
        project_data = row_to_dict(project[0]) if project else {}
        qqoq = execute_query("SELECT * FROM qqoqccp WHERE project_id = ?", (project_id,))
        qqoq_data = row_to_dict(qqoq[0]) if qqoq else {}

        context = {
            "project_name": project_data.get('name', ''),
            "client": project_data.get('client', ''),
            "context": project_data.get('context', ''),
            "qqoqccp": qqoq_data
        }

        with st.spinner("Génération PESTEL en cours..."):
            response = generate_pestel_json(context)
            try:
                parsed = json.loads(response)
            except Exception as e:
                st.error(f" Réponse IA non JSON : {str(e)}\n\nAperçu : {response[:400]}")
                st.stop()

            created = 0
            for entry in parsed.get('pestel', []):
                category = entry.get('category')
                if category not in categories:
                    continue

                observation = entry.get('observation', '')
                impact = entry.get('impact', '')
                decision = entry.get('decision', '')
                summary = entry.get('resume', '')

                if category in existing_data:
                    execute_update(
                        """UPDATE pestel
                           SET observation=?, impact=?, decision=?, summary=?, updated_at=CURRENT_TIMESTAMP
                           WHERE project_id=? AND category=?""",
                        (observation, impact, decision, summary, project_id, category)
                    )
                else:
                    execute_update(
                        """INSERT INTO pestel (project_id, category, observation, impact, decision, summary)
                           VALUES (?, ?, ?, ?, ?, ?)""",
                        (project_id, category, observation, impact, decision, summary)
                    )
                created += 1

            # Sauvegarder le résumé global et les indices SWOT
            swot_clues = parsed.get('swot_clues')
            global_resume = parsed.get('global_resume', '')
            save_analysis_links(
                project_id,
                pestel_resume=global_resume,
                pestel_to_swot=json.dumps(swot_clues, ensure_ascii=False) if swot_clues else None
            )

            st.success(f" PESTEL généré ({created} sections mises à jour)")
            st.rerun()

with col_gen2:
    st.markdown("""
    **Ce que fait l'IA :**
    - Génère chaque catégorie (Observation, Impact, Décision)
    - Ajoute un résumé par catégorie pour nourrir le SWOT
    - Crée un résumé global + pistes de Forces/Faiblesses/Opportunités/Menaces
    """)

st.divider()

# Formulaire par catégorie
st.subheader("Remplissez ou complétez votre PESTEL")

for category, icon in categories.items():
    with st.expander(f"{icon} {category}", expanded=False):
        current = existing_data.get(category, {})

        with st.form(f"pestel_form_{category}"):
            observation = st.text_area(
                "Observation",
                value=current.get('observation', ''),
                placeholder=f"Quels sont les facteurs {category.lower()}s pertinents ?",
                height=100
            )

            impact = st.text_area(
                "Impact sur le projet",
                value=current.get('impact', ''),
                placeholder="Comment ces facteurs impactent-ils le projet ?",
                height=100
            )

            decision = st.text_area(
                "Décision / Action",
                value=current.get('decision', ''),
                placeholder="Quelle décision ou action prendre ?",
                height=100
            )

            summary = st.text_area(
                "Résumé (pour nourrir le SWOT)",
                value=current.get('summary', ''),
                placeholder="En 1-2 phrases, ce que cette catégorie apporte au SWOT",
                height=70
            )

            submit = st.form_submit_button(f" Enregistrer {category}", use_container_width=True)

            if submit:
                if category in existing_data:
                    # UPDATE
                    execute_update(
                        """UPDATE pestel SET observation=?, impact=?, decision=?, summary=?, updated_at=CURRENT_TIMESTAMP
                           WHERE project_id=? AND category=?""",
                        (observation, impact, decision, summary, project_id, category)
                    )
                else:
                    # INSERT
                    execute_update(
                        """INSERT INTO pestel (project_id, category, observation, impact, decision, summary)
                           VALUES (?, ?, ?, ?, ?, ?)""",
                        (project_id, category, observation, impact, decision, summary)
                    )

                st.success(f" {category} enregistré !")
                st.rerun()

st.divider()

# Tableau récapitulatif
st.subheader(" Tableau récapitulatif PESTEL")

if pestel_rows:
    df_data = []
    for row in pestel_rows:
        data = row
        df_data.append({
            'Catégorie': categories.get(data['category'], '') + ' ' + data['category'],
            'Observation': data.get('observation', '')[:50] + '...' if len(data.get('observation', '')) > 50 else data.get('observation', ''),
            'Impact': data.get('impact', '')[:50] + '...' if len(data.get('impact', '')) > 50 else data.get('impact', ''),
            'Décision': data.get('decision', '')[:50] + '...' if len(data.get('decision', '')) > 50 else data.get('decision', ''),
            'Résumé': data.get('summary', '')[:50] + '...' if len(data.get('summary', '')) > 50 else data.get('summary', '')
        })

    df = pd.DataFrame(df_data)
    st.dataframe(df, use_container_width=True, hide_index=True)
else:
    st.info("ℹ️ Aucune donnée PESTEL enregistrée")

st.divider()

# JSON structuré + export
st.subheader("🧾 PESTEL en JSON structuré (clé par catégorie)")
structured = build_structured_pestel(pestel_rows)
st.json(structured)

st.download_button(
    "Télécharger ce PESTEL (JSON)",
    data=json.dumps(structured, ensure_ascii=False, indent=2),
    file_name="pestel_structure.json",
    mime="application/json",
    use_container_width=True
)

st.divider()

# Pont PESTEL -> SWOT
st.subheader("🔗 Résumé pour alimenter le SWOT")

if analysis_links.get('pestel_resume'):
    st.markdown("**Résumé global PESTEL**")
    st.success(analysis_links['pestel_resume'])

if analysis_links.get('pestel_to_swot'):
    st.markdown("**Pistes directes pour le SWOT**")
    try:
        clues = json.loads(analysis_links['pestel_to_swot'])
        for key, value in clues.items():
            st.markdown(f"- **{key}** : {value}")
    except Exception:
        st.write(analysis_links['pestel_to_swot'])

if st.button("Générer un pont PESTEL ➜ SWOT", use_container_width=True):
    swot_rows = [row_to_dict(r) for r in execute_query("SELECT * FROM swot WHERE project_id = ?", (project_id,))]
    cross_summary = generate_cross_summaries(pestel_rows, swot_rows)
    save_analysis_links(project_id, pestel_to_swot=cross_summary)
    st.session_state['pestel_cross'] = cross_summary
    st.rerun()

if 'pestel_cross' in st.session_state:
    st.markdown(st.session_state['pestel_cross'])

st.divider()

# Assistance IA existante
st.subheader("🧠 Assistant IA - Contrôle Qualité PESTEL")

col1, col2 = st.columns([1, 3])

with col1:
    if st.button("Analyser avec l'IA", type="primary", use_container_width=True):
        results = execute_query("SELECT * FROM pestel WHERE project_id = ?", (project_id,))

        if not results:
            st.warning(" Enregistrez au moins une catégorie PESTEL avant de demander une analyse IA")
        else:
            with st.spinner(" Analyse en cours..."):
                data_list = [row_to_dict(r) for r in results]
                analysis = coach_pestel(data_list)

                st.session_state['pestel_ai_analysis'] = analysis
                st.rerun()

with col2:
    st.caption("L'IA va vérifier la complétude et la cohérence de votre analyse PESTEL")

# Afficher l'analyse IA
if 'pestel_ai_analysis' in st.session_state and st.session_state['pestel_ai_analysis']:
    st.markdown("### 📌 Analyse IA")
    st.markdown(st.session_state['pestel_ai_analysis'])
