"""
Page Registre des Risques
CRUD risques + Matrice 5x5 en heatmap Plotly
"""
import streamlit as st
from db import execute_query, execute_update, row_to_dict
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(page_title="Risques", page_icon="", layout="wide")

# Vérifier authentification et projet actif
if 'user' not in st.session_state or st.session_state.user is None:
    st.error(" Vous devez être connecté")
    st.stop()

if not st.session_state.active_project_id:
    st.warning(" Aucun projet actif. Sélectionnez un projet d'abord.")
    st.stop()

project_id = st.session_state.active_project_id

st.title(" Registre des Risques")

# Tabs
tab1, tab2, tab3 = st.tabs([" Liste des risques", " Ajouter un risque", " Matrice des risques"])

# Récupérer tous les risques
risks_results = execute_query(
    "SELECT * FROM risks WHERE project_id = ? ORDER BY probability * severity DESC",
    (project_id,)
)
risks = [row_to_dict(r) for r in risks_results]

with tab1:
    st.header("Liste des risques")

    if not risks:
        st.info("📭 Aucun risque enregistré. Ajoutez-en un dans l'onglet suivant.")
    else:
        for risk in risks:
            score = risk['probability'] * risk['severity']

            # Couleur selon le score
            if score >= 15:
                color = ""
            elif score >= 9:
                color = ""
            elif score >= 5:
                color = ""
            else:
                color = ""

            with st.expander(f"{color} {risk['title']} (Score: {score})"):
                col1, col2 = st.columns([3, 1])

                with col1:
                    st.markdown(f"**Probabilité:** {risk['probability']}/5 | **Gravité:** {risk['severity']}/5 | **Score:** {score}")
                    st.markdown(f"**Statut:** {risk['status']}")
                    st.markdown(f"**Owner:** {risk['owner'] or 'Non assigné'}")
                    st.markdown(f"**Prévention:** {risk['prevention'] or '_Non définie_'}")
                    st.markdown(f"**Plan B:** {risk['plan_b'] or '_Non défini_'}")

                with col2:
                    if st.button(" Supprimer", key=f"delete_risk_{risk['id']}"):
                        execute_update("DELETE FROM risks WHERE id = ?", (risk['id'],))
                        st.success(" Risque supprimé")
                        st.rerun()

        # Tableau récapitulatif
        st.subheader(" Top Risques (par score)")
        df_risks = pd.DataFrame(risks)
        df_risks['Score'] = df_risks['probability'] * df_risks['severity']
        df_display = df_risks[['title', 'probability', 'severity', 'Score', 'status', 'owner']].head(10)
        df_display.columns = ['Risque', 'Proba', 'Gravité', 'Score', 'Statut', 'Owner']
        st.dataframe(df_display, use_container_width=True, hide_index=True)

with tab2:
    st.header("Ajouter un nouveau risque")

    with st.form("add_risk_form"):
        title = st.text_input("Titre du risque *", placeholder="Ex: Retard de livraison fournisseur")

        col1, col2 = st.columns(2)
        with col1:
            probability = st.slider("Probabilité (1=Rare, 5=Très probable)", 1, 5, 3)
        with col2:
            severity = st.slider("Gravité (1=Faible, 5=Critique)", 1, 5, 3)

        prevention = st.text_area("Mesure de prévention", placeholder="Actions pour éviter le risque", height=100)
        plan_b = st.text_area("Plan B (si le risque se réalise)", placeholder="Actions correctives", height=100)

        col1, col2 = st.columns(2)
        with col1:
            owner = st.text_input("Responsable", placeholder="Nom du responsable")
        with col2:
            status = st.selectbox("Statut", ["Identifié", "En cours de traitement", "Mitigé", "Résolu", "Accepté"])

        submit = st.form_submit_button(" Ajouter le risque", type="primary", use_container_width=True)

        if submit:
            if not title:
                st.error(" Le titre du risque est obligatoire")
            else:
                execute_update(
                    """INSERT INTO risks (project_id, title, probability, severity, prevention, plan_b, owner, status)
                       VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                    (project_id, title, probability, severity, prevention, plan_b, owner, status)
                )
                st.success(f" Risque '{title}' ajouté avec succès !")
                st.balloons()
                st.rerun()

with tab3:
    st.header("Matrice des risques (5x5)")

    if not risks:
        st.info("📭 Aucun risque à afficher dans la matrice")
    else:
        # Créer la matrice 5x5
        matrix = [[0 for _ in range(5)] for _ in range(5)]

        # Compter les risques par case (probabilité, gravité)
        for risk in risks:
            prob = risk['probability'] - 1  # Index 0-4
            sev = risk['severity'] - 1
            matrix[prob][sev] += 1

        # Créer la heatmap avec Plotly
        fig = go.Figure(data=go.Heatmap(
            z=matrix,
            x=['1 - Faible', '2', '3 - Moyen', '4', '5 - Critique'],
            y=['1 - Rare', '2', '3 - Possible', '4', '5 - Très probable'],
            colorscale=[
                [0, 'rgb(255,255,255)'],  # Blanc pour 0
                [0.2, 'rgb(144,238,144)'],  # Vert clair
                [0.4, 'rgb(255,255,0)'],  # Jaune
                [0.6, 'rgb(255,165,0)'],  # Orange
                [1, 'rgb(255,0,0)']  # Rouge
            ],
            text=matrix,
            texttemplate='%{text}',
            textfont={"size": 20},
            hovertemplate='Probabilité: %{y}<br>Gravité: %{x}<br>Nombre de risques: %{z}<extra></extra>'
        ))

        fig.update_layout(
            title='Matrice des Risques (nombre de risques par case)',
            xaxis_title='Gravité',
            yaxis_title='Probabilité',
            width=800,
            height=600
        )

        st.plotly_chart(fig, use_container_width=True)

        st.info(f" **Total des risques :** {len(risks)}")

        # Légende
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric(" Faible (1-4)", len([r for r in risks if r['probability'] * r['severity'] <= 4]))
        with col2:
            st.metric(" Moyen (5-8)", len([r for r in risks if 5 <= r['probability'] * r['severity'] <= 8]))
        with col3:
            st.metric(" Élevé (9-14)", len([r for r in risks if 9 <= r['probability'] * r['severity'] <= 14]))
        with col4:
            st.metric(" Critique (15+)", len([r for r in risks if r['probability'] * r['severity'] >= 15]))
