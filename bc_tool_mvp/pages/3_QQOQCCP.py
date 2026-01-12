"""
Page QQOQCCP (Qui Quoi Où Quand Comment Combien Pourquoi)
Formulaire + IA Coach
"""
import streamlit as st
from db import execute_query, execute_update, row_to_dict
from ai_openrouter import coach_qqoqccp

st.set_page_config(page_title="QQOQCCP", page_icon="", layout="wide")

# Vérifier authentification et projet actif
if 'user' not in st.session_state or st.session_state.user is None:
    st.error(" Vous devez être connecté")
    st.stop()

if not st.session_state.active_project_id:
    st.warning(" Aucun projet actif. Sélectionnez un projet d'abord.")
    st.stop()

project_id = st.session_state.active_project_id

st.title(" Analyse QQOQCCP")
st.info("**QQOQCCP** = Qui, Quoi, Où, Quand, Comment, Combien, Pourquoi")

# Récupérer les données existantes
result = execute_query("SELECT * FROM qqoqccp WHERE project_id = ?", (project_id,))
if result:
    data = row_to_dict(result[0])
else:
    data = {
        'qui': '',
        'quoi': '',
        'ou': '',
        'quand': '',
        'comment': '',
        'combien': '',
        'pourquoi': '',
        'ai_synthesis': ''
    }

# Formulaire
with st.form("qqoqccp_form"):
    st.subheader("Remplissez l'analyse QQOQCCP")

    qui = st.text_area(" QUI - Qui sont les acteurs ? (parties prenantes, équipe, utilisateurs finaux)",
                       value=data['qui'], height=100)

    quoi = st.text_area(" QUOI - Quel est le projet ? (objectifs, livrables, périmètre)",
                        value=data['quoi'], height=100)

    ou = st.text_area("📍 OÙ - Où se déroule le projet ? (localisation, environnement, canaux)",
                      value=data['ou'], height=100)

    quand = st.text_area(" QUAND - Quand ? (délais, planning, jalons)",
                         value=data['quand'], height=100)

    comment = st.text_area(" COMMENT - Comment sera réalisé le projet ? (méthodes, technologies, processus)",
                           value=data['comment'], height=100)

    combien = st.text_area(" COMBIEN - Combien ? (budget, ressources, moyens)",
                           value=data['combien'], height=100)

    pourquoi = st.text_area("🔍 POURQUOI - Pourquoi ce projet ? (enjeux, besoins, valeur ajoutée)",
                            value=data['pourquoi'], height=100)

    submit = st.form_submit_button(" Enregistrer", type="primary", use_container_width=True)

    if submit:
        # Vérifier si l'enregistrement existe
        if result:
            # UPDATE
            execute_update(
                """UPDATE qqoqccp SET qui=?, quoi=?, ou=?, quand=?, comment=?, combien=?, pourquoi=?, updated_at=CURRENT_TIMESTAMP
                   WHERE project_id=?""",
                (qui, quoi, ou, quand, comment, combien, pourquoi, project_id)
            )
        else:
            # INSERT
            execute_update(
                """INSERT INTO qqoqccp (project_id, qui, quoi, ou, quand, comment, combien, pourquoi)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                (project_id, qui, quoi, ou, quand, comment, combien, pourquoi)
            )

        st.success(" QQOQCCP enregistré avec succès !")
        st.rerun()

st.divider()

# Assistance IA
st.subheader(" Assistant IA - Mode Coach")

col1, col2 = st.columns([1, 3])

with col1:
    if st.button(" Analyser avec l'IA", type="primary", use_container_width=True):
        with st.spinner(" Analyse en cours..."):
            # Récupérer les données actuelles
            result = execute_query("SELECT * FROM qqoqccp WHERE project_id = ?", (project_id,))
            if result:
                current_data = row_to_dict(result[0])
                synthesis = coach_qqoqccp(current_data)

                # Sauvegarder la synthèse
                execute_update(
                    "UPDATE qqoqccp SET ai_synthesis = ? WHERE project_id = ?",
                    (synthesis, project_id)
                )

                st.rerun()
            else:
                st.warning(" Enregistrez d'abord vos données avant de demander une analyse IA")

with col2:
    st.caption("L'IA va analyser vos réponses et vous suggérer des améliorations (sans inventer de contenu)")

# Afficher la synthèse IA si elle existe
if data.get('ai_synthesis'):
    st.markdown("###  Analyse IA")
    st.markdown(data['ai_synthesis'])
