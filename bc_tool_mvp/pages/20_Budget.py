"""Page Budget"""
import streamlit as st
st.set_page_config(page_title="Budget", page_icon="")
if not st.session_state.get('user') or not st.session_state.get('active_project_id'):
    st.error(" Connectez-vous et sélectionnez un projet")
    st.stop()
st.title(" Budget")
st.info("Annexe A1: Estimation budgétaire")
st.write("Estimez le budget du projet")
