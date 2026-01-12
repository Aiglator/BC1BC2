"""
Page Objectifs SMART & KPI (Section 5)
Définition des objectifs mesurables et indicateurs
"""
import streamlit as st
from db import execute_query, execute_update, row_to_dict
import pandas as pd

st.set_page_config(page_title="Objectifs SMART", page_icon="", layout="wide")

# Vérifier authentification et projet actif
if 'user' not in st.session_state or st.session_state.user is None:
    st.error(" Vous devez être connecté")
    st.stop()

if not st.session_state.active_project_id:
    st.warning(" Aucun projet actif")
    st.stop()

project_id = st.session_state.active_project_id

st.title(" Objectifs SMART & KPI")
st.info("**Section 5** : Objectifs mesurables et indicateurs de performance")

# Créer table objectifs
execute_update("""
    CREATE TABLE IF NOT EXISTS objectifs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        project_id INTEGER NOT NULL,
        type TEXT DEFAULT 'secondaire',
        objectif TEXT NOT NULL,
        specifique TEXT,
        mesurable TEXT,
        atteignable TEXT,
        realiste TEXT,
        temporel TEXT,
        kpi TEXT,
        cible TEXT,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
    )
""", ())

# Récupérer objectifs
objectifs_results = execute_query(
    "SELECT * FROM objectifs WHERE project_id = ? ORDER BY type DESC, id",
    (project_id,)
)
objectifs = [row_to_dict(r) for r in objectifs_results]

# Afficher objectifs existants
if objectifs:
    for obj in objectifs:
        icon = "⭐" if obj['type'] == 'principal' else "📌"
        with st.expander(f"{icon} {obj['type'].capitalize()}: {obj['objectif'][:60]}..."):
            col1, col2 = st.columns([4, 1])

            with col1:
                st.markdown(f"**S - Spécifique:** {obj.get('specifique', 'Non défini')}")
                st.markdown(f"**M - Mesurable (KPI):** {obj.get('mesurable', 'Non défini')}")
                st.markdown(f"**A - Atteignable:** {obj.get('atteignable', 'Non défini')}")
                st.markdown(f"**R - Réaliste:** {obj.get('realiste', 'Non défini')}")
                st.markdown(f"**T - Temporel:** {obj.get('temporel', 'Non défini')}")
                st.markdown(f"**KPI:** {obj.get('kpi', 'Non défini')}")
                st.markdown(f"**Cible:** {obj.get('cible', 'Non défini')}")

            with col2:
                if st.button(" Supprimer", key=f"delete_obj_{obj['id']}"):
                    execute_update("DELETE FROM objectifs WHERE id = ?", (obj['id'],))
                    st.rerun()

    st.divider()

    # Tableau récapitulatif
    st.subheader(" Tableau récapitulatif")
    df = pd.DataFrame(objectifs)
    df_display = df[['type', 'objectif', 'kpi', 'cible', 'temporel']]
    df_display.columns = ['Type', 'Objectif', 'KPI', 'Cible', 'Échéance']
    st.dataframe(df_display, use_container_width=True, hide_index=True)
else:
    st.info("📭 Aucun objectif défini")

st.divider()

# Formulaire ajout objectif
st.subheader(" Ajouter un objectif SMART")

with st.form("add_objectif_form"):
    type_obj = st.selectbox("Type d'objectif", ["principal", "secondaire"])

    col1, col2 = st.columns(2)

    with col1:
        objectif = st.text_area("Objectif (description)", height=100,
                                placeholder="Ex: Livrer une solution répondant au besoin validé...")
        specifique = st.text_input("S - Spécifique (précis, clair)")
        mesurable = st.text_input("M - Mesurable (comment mesurer)")
        atteignable = st.text_input("A - Atteignable (réalisable)")

    with col2:
        realiste = st.text_input("R - Réaliste (cohérent avec ressources)")
        temporel = st.text_input("T - Temporel (échéance)", placeholder="Ex: 31/03/2026")
        kpi = st.text_input("KPI (indicateur)", placeholder="Ex: Taux de réussite, temps moyen...")
        cible = st.text_input("Valeur cible", placeholder="Ex: 90%, < 2 min, 50 utilisateurs")

    submit = st.form_submit_button(" Ajouter l'objectif", type="primary", use_container_width=True)

    if submit:
        if not objectif:
            st.error(" L'objectif est obligatoire")
        else:
            execute_update(
                """INSERT INTO objectifs (project_id, type, objectif, specifique, mesurable, atteignable, realiste, temporel, kpi, cible)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (project_id, type_obj, objectif, specifique, mesurable, atteignable, realiste, temporel, kpi, cible)
            )
            st.success(" Objectif ajouté !")
            st.rerun()

# Métriques
st.divider()
col1, col2, col3 = st.columns(3)

with col1:
    principal_count = len([o for o in objectifs if o['type'] == 'principal'])
    st.metric("Objectifs principaux", principal_count)

with col2:
    secondaire_count = len([o for o in objectifs if o['type'] == 'secondaire'])
    st.metric("Objectifs secondaires", secondaire_count)

with col3:
    with_kpi = len([o for o in objectifs if o.get('kpi')])
    st.metric("Avec KPI défini", with_kpi)
