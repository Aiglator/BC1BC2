"""Page Communication"""
import streamlit as st
st.set_page_config(page_title="Communication", page_icon="")
if not st.session_state.get('user') or not st.session_state.get('active_project_id'):
    st.error(" Connectez-vous et sélectionnez un projet")
    st.stop()
st.title(" Plan de Communication")
st.info("Section 12: Coordination et communication")
st.write("Gérez votre plan de communication")
