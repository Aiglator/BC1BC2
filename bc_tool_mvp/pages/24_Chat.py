"""
Page de tchat collaboratif pour chaque projet
Permet de discuter entre membres et d'ajouter des notes IA actionnables
"""
import json
import streamlit as st
from collaboration import get_chat_messages, add_chat_message, get_project_members, get_user_role_in_project
from projects import get_project_by_id
from ai_openrouter import generate_collab_message
from analysis_links import get_analysis_links

st.set_page_config(page_title="Tchat", page_icon="", layout="wide")

# VÇ¸rifier authentification
if 'user' not in st.session_state or st.session_state.user is None:
    st.error(" Vous devez Ç¦tre connectÇ¸")
    st.stop()

if not st.session_state.active_project_id:
    st.warning(" Aucun projet actif")
    st.stop()

project_id = st.session_state.active_project_id
user_id = st.session_state.user['id']

# VÇ¸rifier les droits
role = get_user_role_in_project(project_id, user_id)
if not role:
    st.error(" Vous n'avez pas accÇùs Çÿ ce projet")
    st.stop()

project = get_project_by_id(project_id)
members = get_project_members(project_id)
analysis_links = get_analysis_links(project_id)

st.title(" Tchat collaboratif du projet")
st.caption(f"Projet actif : {project.get('name', 'Projet')} — {len(members) + 1} membres")

col_header1, col_header2 = st.columns([3, 1])
with col_header1:
    st.info("Partagez les avancÇ¸es, les questions et les dÇ¸cisions. Les messages sont visibles par tous les membres du projet.")
with col_header2:
    st.markdown(f"**Votre rÇïle :** {role}")

st.divider()

# Zone d'affichage des messages
messages = get_chat_messages(project_id, limit=200)
messages_display = list(reversed(messages))  # Afficher du plus ancien au plus rÇ¸cent

st.subheader("Historique du tchat")

if messages_display:
    for msg in messages_display:
        author = "assistant" if msg.get('author_type') == 'assistant' else "user"
        with st.chat_message(author):
            header = msg.get('email') or (" IA BC Tool" if author == "assistant" else "Collaborateur")
            timestamp = msg.get('created_at', '')[:16]
            st.markdown(f"**{header}** — {timestamp}")
            st.write(msg.get('message', ''))
else:
    st.info("Aucun message pour le moment. Lancez la conversation !")

st.divider()

col_chat, col_actions = st.columns([3, 1])

with col_chat:
    prompt = st.chat_input("Écrire un message Çÿ l'Ç¸quipe...")
    if prompt:
        add_chat_message(project_id, user_id, prompt, author_type="user")
        st.rerun()

with col_actions:
    st.markdown("**Boost IA**")
    st.caption("L'IA propose une note actionnable en fonction du projet.")

    if st.button("Proposition IA", use_container_width=True, type="primary"):
        context = {
            "project_name": project.get('name', ''),
            "context": project.get('context', ''),
            "pestel_resume": (analysis_links.get('pestel_resume') or ''),
            "swot_resume": (analysis_links.get('swot_resume') or '')
        }
        with st.spinner("RÇ¸daction du message IA..."):
            ai_message = generate_collab_message(context)
            add_chat_message(project_id, None, ai_message, author_type="assistant")
            st.rerun()

st.divider()

# Export rapide du tchat
st.subheader("Export du tchat")
export_payload = [
    {
        "author": msg.get('email') or msg.get('author_type', 'user'),
        "author_type": msg.get('author_type', 'user'),
        "message": msg.get('message', ''),
        "created_at": msg.get('created_at', '')
    }
    for msg in messages_display
]

st.download_button(
    "Télécharger en JSON",
    data=json.dumps(export_payload, ensure_ascii=False, indent=2),
    file_name=f"chat_project_{project_id}.json",
    mime="application/json"
)
