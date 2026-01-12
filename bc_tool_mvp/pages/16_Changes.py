"""Page Change Log & PDCA"""
import streamlit as st
st.set_page_config(page_title="Changes", page_icon="")
if not st.session_state.get('user') or not st.session_state.get('active_project_id'):
    st.error(" Connectez-vous et sélectionnez un projet")
    st.stop()
st.title(" Gestion des Changements")
st.info("Section 13: PDCA et Change Log")
st.write("Gérez les ajustements du projet")
