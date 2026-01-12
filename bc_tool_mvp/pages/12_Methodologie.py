"""Page Méthodologie"""
import streamlit as st
st.set_page_config(page_title="Méthodologie", page_icon="")
if not st.session_state.get('user') or not st.session_state.get('active_project_id'):
    st.error(" Connectez-vous et sélectionnez un projet")
    st.stop()
st.title(" Méthodologie de Projet")
st.info("Section 8: Choix méthodologique et justification")
st.write("Définissez votre approche: Agile, Cycle en V, Hybride...")
