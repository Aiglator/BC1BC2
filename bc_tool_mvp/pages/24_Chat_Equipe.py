"""
Page de chat en temps réel et collaboration
"""
import streamlit as st
from collab_tools import (
    send_chat_message,
    get_chat_messages,
    get_user_notifications,
    mark_notification_read,
    mark_all_notifications_read,
    get_unread_count
)
from collaboration import get_user_role_in_project
from datetime import datetime

st.set_page_config(page_title="Chat Équipe", page_icon="", layout="wide")

# Vérifier authentification
if 'user' not in st.session_state or st.session_state.user is None:
    st.error(" Vous devez être connecté")
    st.stop()

if not st.session_state.active_project_id:
    st.warning(" Aucun projet actif")
    st.stop()

user_id = st.session_state.user['id']
project_id = st.session_state.active_project_id

# Vérifier permissions
user_role = get_user_role_in_project(project_id, user_id)

if not user_role:
    st.error(" Vous n'avez pas accès à ce projet")
    st.stop()

st.title(" Chat & Notifications")

# Tabs
tab1, tab2 = st.tabs([" Chat d'équipe", " Notifications"])

with tab1:
    st.header("Chat du projet")

    # Conteneur pour les messages
    chat_container = st.container()

    with chat_container:
        messages = get_chat_messages(project_id, limit=100)

        if messages:
            for msg in messages:
                # Différencier messages AI et utilisateurs
                if msg['author_type'] == 'ai':
                    with st.chat_message("assistant", avatar=""):
                        st.markdown(msg['message'])
                        st.caption(msg['created_at'][:16])
                else:
                    author_name = msg['author_email'].split('@')[0] if msg.get('author_email') else "Utilisateur"

                    # Mettre en évidence si c'est le message de l'utilisateur actuel
                    is_current_user = msg.get('author_email') == st.session_state.user['email']

                    with st.chat_message("user" if not is_current_user else "human", avatar="" if not is_current_user else ""):
                        st.markdown(f"**{author_name}**: {msg['message']}")
                        st.caption(msg['created_at'][:16])
        else:
            st.info(" Aucun message encore. Démarrez la conversation !")

    # Formulaire de message
    st.divider()

    with st.form("send_message_form", clear_on_submit=True):
        col1, col2 = st.columns([5, 1])

        with col1:
            message = st.text_area(
                "Message",
                placeholder="Écrivez votre message ici...",
                height=80,
                label_visibility="collapsed"
            )

        with col2:
            st.write("")  # Spacing
            st.write("")
            send_btn = st.form_submit_button(" Envoyer", use_container_width=True, type="primary")

        if send_btn:
            if message.strip():
                send_chat_message(project_id, user_id, message.strip())
                st.success(" Message envoyé !")
                st.rerun()
            else:
                st.error(" Le message ne peut pas être vide")

with tab2:
    st.header("Vos notifications")

    # Boutons d'action
    col1, col2 = st.columns(2)

    with col1:
        unread_count = get_unread_count(user_id)
        st.metric("Non lues", unread_count)

    with col2:
        if st.button(" Tout marquer comme lu", use_container_width=True):
            mark_all_notifications_read(user_id)
            st.success("Toutes les notifications marquées comme lues")
            st.rerun()

    st.divider()

    # Filtres
    show_all = st.checkbox("Afficher aussi les notifications lues", value=False)

    notifications = get_user_notifications(user_id, unread_only=not show_all, limit=50)

    if notifications:
        for notif in notifications:
            # Icônes selon le type
            type_icons = {
                'chat': '',
                'comment': '',
                'update': '',
                'task': '',
                'member': ''
            }

            icon = type_icons.get(notif['type'], '📌')

            # Style différent si non lu
            if notif['is_read'] == 0:
                with st.container():
                    col1, col2, col3 = st.columns([1, 5, 1])

                    with col1:
                        st.markdown(f"## {icon}")

                    with col2:
                        st.markdown(f"**{notif['title']}**")
                        st.markdown(notif['message'])
                        st.caption(f" {notif['project_name']} | {notif['created_at'][:16]}")

                    with col3:
                        if st.button("✓", key=f"read_{notif['id']}"):
                            mark_notification_read(notif['id'])
                            st.rerun()

                    st.divider()
            else:
                # Notification lue (grisée)
                with st.expander(f"{icon} {notif['title']} (lu)", expanded=False):
                    st.markdown(notif['message'])
                    st.caption(f" {notif['project_name']} | {notif['created_at'][:16]}")
    else:
        if show_all:
            st.info("📭 Aucune notification")
        else:
            st.success(" Aucune nouvelle notification")

# Instructions
st.divider()
st.markdown("""
### ℹ️ Utilisation du chat et notifications

**Chat d'équipe:**
- Communiquez en temps réel avec votre équipe
- Les messages sont horodatés
- L'IA peut aussi poster des messages de synthèse

**Notifications:**
- Recevez des alertes quand:
  - Quelqu'un vous envoie un message
  - Une section est mise à jour
  - Quelqu'un commente une section
  - Une tâche vous est assignée
- Cliquez sur ✓ pour marquer comme lu
""")
