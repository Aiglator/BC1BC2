"""Page WBS & Planning"""
import streamlit as st
st.set_page_config(page_title="WBS & Planning", page_icon="")
if not st.session_state.get('user') or not st.session_state.get('active_project_id'):
    st.error(" Connectez-vous et sélectionnez un projet")
    st.stop()
st.title(" WBS & Planning")
st.info("Section 9: Découpage en lots et planification")
st.write("Organisez votre WBS et votre planning ici")
