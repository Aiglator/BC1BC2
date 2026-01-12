"""
Page Périmètre IN/OUT & MoSCoW (Section 6)
Cadrage du projet et priorisation
"""
import streamlit as st
from db import execute_query, execute_update, row_to_dict

st.set_page_config(page_title="Périmètre", page_icon="", layout="wide")

if 'user' not in st.session_state or st.session_state.user is None:
    st.error(" Vous devez être connecté")
    st.stop()

if not st.session_state.active_project_id:
    st.warning(" Aucun projet actif")
    st.stop()

project_id = st.session_state.active_project_id

st.title(" Périmètre & Priorisation")
st.info("**Section 6** : IN/OUT et MoSCoW")

# Créer table
execute_update("""
    CREATE TABLE IF NOT EXISTS perimetre (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        project_id INTEGER NOT NULL,
        type TEXT NOT NULL,
        element TEXT NOT NULL,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
    )
""", ())

tab1, tab2 = st.tabs([" IN/OUT", " MoSCoW"])

with tab1:
    st.header("IN / OUT (Périmètre)")

    col1, col2 = st.columns(2)

    # IN
    with col1:
        st.subheader(" IN (Inclus)")
        in_items = execute_query("SELECT * FROM perimetre WHERE project_id = ? AND type = 'IN' ORDER BY id", (project_id,))

        for item in in_items:
            item_dict = row_to_dict(item)
            col_a, col_b = st.columns([5, 1])
            with col_a:
                st.markdown(f"- {item_dict['element']}")
            with col_b:
                if st.button("", key=f"del_in_{item_dict['id']}"):
                    execute_update("DELETE FROM perimetre WHERE id = ?", (item_dict['id'],))
                    st.rerun()

        with st.form("add_in"):
            new_in = st.text_input("Ajouter un élément IN", placeholder="Ex: Page d'accueil")
            if st.form_submit_button(" Ajouter"):
                if new_in:
                    execute_update("INSERT INTO perimetre (project_id, type, element) VALUES (?, 'IN', ?)", (project_id, new_in))
                    st.rerun()

    # OUT
    with col2:
        st.subheader(" OUT (Exclu)")
        out_items = execute_query("SELECT * FROM perimetre WHERE project_id = ? AND type = 'OUT' ORDER BY id", (project_id,))

        for item in out_items:
            item_dict = row_to_dict(item)
            col_a, col_b = st.columns([5, 1])
            with col_a:
                st.markdown(f"- {item_dict['element']}")
            with col_b:
                if st.button("", key=f"del_out_{item_dict['id']}"):
                    execute_update("DELETE FROM perimetre WHERE id = ?", (item_dict['id'],))
                    st.rerun()

        with st.form("add_out"):
            new_out = st.text_input("Ajouter un élément OUT", placeholder="Ex: Application mobile (V2)")
            if st.form_submit_button(" Ajouter"):
                if new_out:
                    execute_update("INSERT INTO perimetre (project_id, type, element) VALUES (?, 'OUT', ?)", (project_id, new_out))
                    st.rerun()

with tab2:
    st.header("MoSCoW (Priorisation)")

    moscow_types = {
        "Must have": ("", "Indispensable pour le lancement"),
        "Should have": ("", "Important mais pas bloquant"),
        "Could have": ("", "Souhaitable si temps/budget"),
        "Won't have": ("⚪", "Hors périmètre cette version")
    }

    for moscow_type, (icon, desc) in moscow_types.items():
        with st.expander(f"{icon} {moscow_type} - {desc}"):
            items = execute_query("SELECT * FROM perimetre WHERE project_id = ? AND type = ? ORDER BY id",
                                  (project_id, moscow_type))

            for item in items:
                item_dict = row_to_dict(item)
                col_a, col_b = st.columns([5, 1])
                with col_a:
                    st.markdown(f"- {item_dict['element']}")
                with col_b:
                    if st.button("", key=f"del_moscow_{item_dict['id']}"):
                        execute_update("DELETE FROM perimetre WHERE id = ?", (item_dict['id'],))
                        st.rerun()

            with st.form(f"add_moscow_{moscow_type.replace(' ', '_')}"):
                new_item = st.text_input(f"Ajouter un élément {moscow_type}", placeholder="Ex: Fonction de recherche")
                if st.form_submit_button(f" Ajouter à {moscow_type}"):
                    if new_item:
                        execute_update("INSERT INTO perimetre (project_id, type, element) VALUES (?, ?, ?)",
                                       (project_id, moscow_type, new_item))
                        st.rerun()
