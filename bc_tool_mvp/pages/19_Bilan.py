"""Page Bilan & RETEX"""
import streamlit as st
st.set_page_config(page_title="Bilan", page_icon="")
if not st.session_state.get('user') or not st.session_state.get('active_project_id'):
    st.error(" Connectez-vous et sélectionnez un projet")
    st.stop()
st.title(" Bilan & RETEX")
st.info("Section 16: Retour d'expérience et bilan")
st.write("Analysez les résultats du projet")
