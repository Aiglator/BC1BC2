"""Page Parties Prenantes & RACI"""
import streamlit as st
from db import execute_query, execute_update
st.set_page_config(page_title="Stakeholders", page_icon="", layout="wide")
if not st.session_state.get('user') or not st.session_state.get('active_project_id'):
    st.error(" Connectez-vous et sélectionnez un projet")
    st.stop()
st.title(" Parties Prenantes & RACI")
st.info("Section 7: Acteurs du projet et matrice RACI")
execute_update("""CREATE TABLE IF NOT EXISTS stakeholders (id INTEGER PRIMARY KEY AUTOINCREMENT, project_id INTEGER, nom TEXT, role TEXT, attentes TEXT, pouvoir TEXT, impact TEXT, canal TEXT, updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP, FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE)""", ())
st.write("Page en construction - Ajoutez vos parties prenantes ici")
