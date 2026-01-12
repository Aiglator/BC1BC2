"""
Page de gestion de la collaboration
Gestion des membres du projet et des permissions
"""
import streamlit as st
from collaboration import (
    add_member_to_project,
    remove_member_from_project,
    get_project_members,
    get_user_role_in_project,
    update_member_role,
    get_project_activity,
    ROLES
)
import pandas as pd

st.set_page_config(page_title="Collaboration", page_icon="", layout="wide")

# Vérifier authentification
if 'user' not in st.session_state or st.session_state.user is None:
    st.error(" Vous devez être connecté")
    st.stop()

if not st.session_state.active_project_id:
    st.warning(" Aucun projet actif")
    st.stop()

user_id = st.session_state.user['id']
project_id = st.session_state.active_project_id

# Vérifier le rôle de l'utilisateur
user_role = get_user_role_in_project(project_id, user_id)

if not user_role:
    st.error(" Vous n'avez pas accès à ce projet")
    st.stop()

st.title(" Collaboration & Équipe")
st.info("Gérez les membres de votre projet et leurs permissions")

# Badge de rôle
role_colors = {
    'owner': '',
    'editor': '',
    'viewer': ''
}

st.markdown(f"**Votre rôle :** {role_colors.get(user_role, '⚪')} **{ROLES.get(user_role, user_role)}**")

# Tabs
tab1, tab2, tab3 = st.tabs([" Membres", " Inviter", " Activité"])

with tab1:
    st.header("Membres du projet")

    # Récupérer les membres
    members = get_project_members(project_id)

    if members:
        # Afficher sous forme de cartes
        for member in members:
            with st.container():
                col1, col2, col3, col4 = st.columns([3, 2, 2, 2])

                with col1:
                    st.markdown(f"**{member['email']}**")
                    if member.get('invited_by_email'):
                        st.caption(f"Invité par {member['invited_by_email']}")

                with col2:
                    role_badge = role_colors.get(member['role'], '⚪')
                    st.markdown(f"{role_badge} {ROLES.get(member['role'], member['role'])}")

                with col3:
                    if user_role == 'owner' and member['role'] != 'owner':
                        new_role = st.selectbox(
                            "Changer le rôle",
                            options=['viewer', 'editor'],
                            index=0 if member['role'] == 'viewer' else 1,
                            key=f"role_{member['id']}",
                            label_visibility="collapsed"
                        )

                        if st.button("", key=f"save_role_{member['id']}"):
                            success, msg = update_member_role(project_id, member['user_id'], new_role)
                            if success:
                                st.success(msg)
                                st.rerun()
                            else:
                                st.error(msg)

                with col4:
                    if user_role == 'owner' and member['role'] != 'owner':
                        if st.button(" Retirer", key=f"remove_{member['id']}"):
                            success, msg = remove_member_from_project(project_id, member['user_id'])
                            if success:
                                st.success(msg)
                                st.rerun()
                            else:
                                st.error(msg)

                st.divider()

        # Tableau récapitulatif
        st.subheader(" Récapitulatif")
        df = pd.DataFrame(members)
        df_display = df[['email', 'role', 'invited_at']]
        df_display.columns = ['Email', 'Rôle', 'Invité le']
        df_display['Rôle'] = df_display['Rôle'].apply(lambda x: ROLES.get(x, x))
        st.dataframe(df_display, use_container_width=True, hide_index=True)

    else:
        st.info("📭 Aucun membre collaborateur pour le moment")

    # Statistiques
    st.divider()
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Membres total", len(members) + 1)  # +1 pour le propriétaire

    with col2:
        editors = len([m for m in members if m['role'] == 'editor'])
        st.metric("Éditeurs", editors)

    with col3:
        viewers = len([m for m in members if m['role'] == 'viewer'])
        st.metric("Lecteurs", viewers)

with tab2:
    st.header("Inviter un membre")

    if user_role != 'owner':
        st.warning(" Seul le propriétaire du projet peut inviter des membres")
    else:
        st.markdown("""
        **Comment inviter un collaborateur :**
        1. L'utilisateur doit avoir un compte sur la plateforme
        2. Entrez son adresse email exacte
        3. Choisissez son niveau de permission
        4. Envoyez l'invitation
        """)

        with st.form("invite_member_form"):
            email = st.text_input("Email de l'utilisateur", placeholder="exemple@email.com")

            role = st.selectbox(
                "Rôle",
                options=['viewer', 'editor'],
                format_func=lambda x: ROLES.get(x, x)
            )

            st.markdown("**Permissions par rôle :**")
            st.markdown("- ** Lecteur (Viewer)** : Peut consulter toutes les sections en lecture seule")
            st.markdown("- **✏️ Éditeur (Editor)** : Peut consulter ET modifier toutes les sections")
            st.markdown("- ** Propriétaire (Owner)** : Tous droits + gestion des membres")

            submit = st.form_submit_button(" Inviter", type="primary", use_container_width=True)

            if submit:
                if not email:
                    st.error(" Veuillez entrer un email")
                else:
                    success, msg = add_member_to_project(project_id, email, role, user_id)
                    if success:
                        st.success(msg)
                        st.balloons()
                        st.rerun()
                    else:
                        st.error(msg)

with tab3:
    st.header("Historique d'activité")

    activities = get_project_activity(project_id, limit=50)

    if activities:
        for activity in activities:
            with st.container():
                col1, col2 = st.columns([4, 1])

                with col1:
                    action_icons = {
                        'member_added': '',
                        'member_removed': '',
                        'role_changed': '',
                        'project_updated': '✏️',
                        'section_updated': '',
                        'export': '',
                        'import': ''
                    }

                    icon = action_icons.get(activity['action'], '📌')
                    st.markdown(f"{icon} **{activity['email']}** - {activity['details'] or activity['action']}")

                with col2:
                    st.caption(activity['created_at'][:16])

                st.divider()

        # Tableau complet
        with st.expander(" Voir le tableau complet"):
            df = pd.DataFrame(activities)
            df_display = df[['email', 'action', 'details', 'created_at']]
            df_display.columns = ['Utilisateur', 'Action', 'Détails', 'Date']
            st.dataframe(df_display, use_container_width=True, hide_index=True)
    else:
        st.info("📭 Aucune activité enregistrée")

# Instructions
st.divider()
st.markdown("""
### ℹ️ À propos de la collaboration

**Partage de projet :**
- Le propriétaire peut inviter des collaborateurs
- Chaque membre a un rôle spécifique (viewer/editor/owner)
- Les modifications sont tracées dans l'historique

**Bonnes pratiques :**
- Invitez uniquement les personnes nécessaires
- Utilisez le rôle "viewer" pour les parties prenantes externes
- Utilisez le rôle "editor" pour votre équipe de travail
- Consultez régulièrement l'historique d'activité
""")
