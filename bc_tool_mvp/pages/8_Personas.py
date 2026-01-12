"""
Page Personas & User Journey (Section 4)
Analyse utilisateurs et besoins fonctionnels
"""
import streamlit as st
from db import execute_query, execute_update, row_to_dict
import pandas as pd

st.set_page_config(page_title="Personas & UX", page_icon="", layout="wide")

# Vérifier authentification et projet actif
if 'user' not in st.session_state or st.session_state.user is None:
    st.error(" Vous devez être connecté")
    st.stop()

if not st.session_state.active_project_id:
    st.warning(" Aucun projet actif. Sélectionnez un projet d'abord.")
    st.stop()

project_id = st.session_state.active_project_id

st.title(" Personas & Parcours Utilisateur")
st.info("**Section 4** : Analyse utilisateurs, personas et User Journey")

# Créer table personas si n'existe pas
execute_update("""
    CREATE TABLE IF NOT EXISTS personas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        project_id INTEGER NOT NULL,
        type TEXT DEFAULT 'principal',
        nom TEXT,
        profil TEXT,
        objectif TEXT,
        freins TEXT,
        besoins TEXT,
        contexte_usage TEXT,
        critere_succes TEXT,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
    )
""", ())

# Créer table user journey si n'existe pas
execute_update("""
    CREATE TABLE IF NOT EXISTS user_journey (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        project_id INTEGER NOT NULL,
        etape INTEGER,
        action TEXT,
        besoin TEXT,
        irritant TEXT,
        solution TEXT,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
    )
""", ())

# Tabs
tab1, tab2, tab3 = st.tabs([" Personas", "🗺️ User Journey", " Synthèse"])

with tab1:
    st.header("Personas")

    # Récupérer personas existants
    personas_results = execute_query(
        "SELECT * FROM personas WHERE project_id = ? ORDER BY type DESC",
        (project_id,)
    )
    personas = [row_to_dict(r) for r in personas_results]

    # Afficher personas existants
    if personas:
        for persona in personas:
            with st.expander(f"{'⭐' if persona['type'] == 'principal' else ''} {persona['nom'] or 'Sans nom'} ({persona['type']})"):
                col1, col2 = st.columns([4, 1])

                with col1:
                    st.markdown(f"**Profil:** {persona.get('profil', 'Non défini')}")
                    st.markdown(f"**Objectif:** {persona.get('objectif', 'Non défini')}")
                    st.markdown(f"**Freins/Frustrations:** {persona.get('freins', 'Non défini')}")
                    st.markdown(f"**Besoins prioritaires:** {persona.get('besoins', 'Non défini')}")
                    st.markdown(f"**Contexte d'usage:** {persona.get('contexte_usage', 'Non défini')}")
                    st.markdown(f"**Critère de succès:** {persona.get('critere_succes', 'Non défini')}")

                with col2:
                    if st.button(" Supprimer", key=f"delete_persona_{persona['id']}"):
                        execute_update("DELETE FROM personas WHERE id = ?", (persona['id'],))
                        st.rerun()

    st.divider()

    # Formulaire ajout persona
    st.subheader(" Ajouter un persona")

    with st.form("add_persona_form"):
        type_persona = st.selectbox("Type", ["principal", "secondaire"])
        nom = st.text_input("Nom fictif", placeholder="Ex: Sofia, Karim...")
        profil = st.text_area("Profil (âge, contexte, niveau digital)", height=80)
        objectif = st.text_area("Objectif (ce que la personne veut faire)", height=80)
        freins = st.text_area("Freins / Frustrations (ce qui bloque aujourd'hui)", height=80)
        besoins = st.text_area("Besoins prioritaires (3 max)", height=80)
        contexte_usage = st.text_area("Contexte d'usage (mobile/desktop, lieu, temps)", height=80)
        critere_succes = st.text_area("Critère de succès (comment on sait que c'est réussi)", height=80)

        submit = st.form_submit_button(" Ajouter le persona", type="primary")

        if submit:
            if not nom:
                st.error(" Le nom est obligatoire")
            else:
                execute_update(
                    """INSERT INTO personas (project_id, type, nom, profil, objectif, freins, besoins, contexte_usage, critere_succes)
                       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                    (project_id, type_persona, nom, profil, objectif, freins, besoins, contexte_usage, critere_succes)
                )
                st.success(f" Persona '{nom}' ajouté !")
                st.rerun()

with tab2:
    st.header("Parcours Utilisateur (User Journey)")

    # Récupérer user journey
    journey_results = execute_query(
        "SELECT * FROM user_journey WHERE project_id = ? ORDER BY etape",
        (project_id,)
    )
    journey = [row_to_dict(r) for r in journey_results]

    if journey:
        # Afficher tableau
        df = pd.DataFrame(journey)
        df_display = df[['etape', 'action', 'besoin', 'irritant', 'solution']]
        df_display.columns = ['Étape', 'Action utilisateur', 'Besoin', 'Irritant actuel', 'Opportunité/Solution']
        st.dataframe(df_display, use_container_width=True, hide_index=True)

        st.divider()

        # Option suppression
        with st.expander(" Supprimer une étape"):
            for step in journey:
                col1, col2 = st.columns([4, 1])
                with col1:
                    st.text(f"Étape {step['etape']}: {step['action']}")
                with col2:
                    if st.button("", key=f"delete_journey_{step['id']}"):
                        execute_update("DELETE FROM user_journey WHERE id = ?", (step['id'],))
                        st.rerun()
    else:
        st.info("📭 Aucune étape définie dans le parcours utilisateur")

    st.divider()

    # Ajouter étape
    st.subheader(" Ajouter une étape au parcours")

    with st.form("add_journey_form"):
        etape = st.number_input("Numéro d'étape", min_value=1, max_value=20, value=len(journey) + 1)
        action = st.text_input("Action utilisateur", placeholder="Ex: L'utilisateur arrive sur la page")
        besoin = st.text_input("Besoin", placeholder="Ex: Comprendre rapidement l'objectif")
        irritant = st.text_input("Irritant actuel", placeholder="Ex: Trop d'informations, navigation confuse")
        solution = st.text_input("Opportunité / Solution", placeholder="Ex: Simplifier la page d'accueil")

        submit = st.form_submit_button(" Ajouter l'étape", type="primary")

        if submit:
            if not action:
                st.error(" L'action utilisateur est obligatoire")
            else:
                execute_update(
                    """INSERT INTO user_journey (project_id, etape, action, besoin, irritant, solution)
                       VALUES (?, ?, ?, ?, ?, ?)""",
                    (project_id, etape, action, besoin, irritant, solution)
                )
                st.success(" Étape ajoutée au parcours !")
                st.rerun()

with tab3:
    st.header(" Synthèse Personas & UX")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Nombre de personas", len(personas))

        if personas:
            st.markdown("### Personas définis")
            for p in personas:
                st.markdown(f"- **{p['nom']}** ({p['type']})")

    with col2:
        st.metric("Étapes du parcours", len(journey))

        if journey:
            st.markdown("### Points de friction identifiés")
            irritants = [j['irritant'] for j in journey if j.get('irritant')]
            for i, irr in enumerate(irritants[:5], 1):
                st.markdown(f"{i}. {irr}")
