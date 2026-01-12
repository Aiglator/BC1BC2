"""Page Pilotage & Suivi"""
import streamlit as st
st.set_page_config(page_title="Pilotage", page_icon="")
if not st.session_state.get('user') or not st.session_state.get('active_project_id'):
    st.error(" Connectez-vous et sélectionnez un projet")
    st.stop()
st.title(" Pilotage & Suivi")
st.info("Section 11: Suivi hebdomadaire et KPI projet")
st.write("Suivez l'avancement de votre projet")
