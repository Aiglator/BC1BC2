"""Page RGPD"""
import streamlit as st
st.set_page_config(page_title="RGPD", page_icon="")
if not st.session_state.get('user') or not st.session_state.get('active_project_id'):
    st.error(" Connectez-vous et sélectionnez un projet")
    st.stop()
st.title(" RGPD & Sécurité")
st.info("Annexe A2: Registre des données et conformité")
st.write("Gérez la conformité RGPD")
