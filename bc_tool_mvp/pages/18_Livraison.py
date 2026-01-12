"""Page Livraison"""
import streamlit as st
st.set_page_config(page_title="Livraison", page_icon="")
if not st.session_state.get('user') or not st.session_state.get('active_project_id'):
    st.error(" Connectez-vous et sélectionnez un projet")
    st.stop()
st.title(" Plan de Livraison")
st.info("Section 15: Livraison et documentation")
st.write("Préparez votre livraison finale")
