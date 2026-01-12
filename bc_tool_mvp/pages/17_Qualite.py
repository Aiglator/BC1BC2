"""Page Qualité & Tests"""
import streamlit as st
st.set_page_config(page_title="Qualité", page_icon="")
if not st.session_state.get('user') or not st.session_state.get('active_project_id'):
    st.error(" Connectez-vous et sélectionnez un projet")
    st.stop()
st.title(" Qualité & Tests")
st.info("Section 14: Definition of Done et plan de tests")
st.write("Définissez vos critères qualité")
