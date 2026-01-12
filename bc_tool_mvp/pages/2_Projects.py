"""
Page de gestion des projets avec collaboration intégrée
CRUD complet + Gestion des membres dans le même onglet
"""
import streamlit as st
from projects import (
    create_project,
    get_user_projects,
    get_project_by_id,
    update_project,
    delete_project
)
from collaboration import (
    add_member_to_project,
    remove_member_from_project,
    get_project_members,
    get_user_role_in_project,
    update_member_role,
    can_user_edit_project,
    ROLES
)
from db import execute_query, row_to_dict
import pandas as pd

st.set_page_config(page_title="Mes Projets", page_icon="", layout="wide")

# Vérifier authentification
if 'user' not in st.session_state or st.session_state.user is None:
    st.error(" Vous devez être connecté pour accéder à cette page")
    st.stop()

st.title(" Gestion des Projets")

# Récupérer les projets de l'utilisateur
user_id = st.session_state.user['id']
projects = get_user_projects(user_id)

# Tabs pour créer / gérer projets
tab1, tab2 = st.tabs([" Mes Projets", " Créer un projet"])

with tab1:
    st.header("Liste de vos projets")

    if not projects:
        st.info("📭 Vous n'avez pas encore de projet. Créez-en un dans l'onglet suivant.")
    else:
        # Afficher les projets sous forme de cartes
        for project in projects:
            with st.expander(f" {project['name']}", expanded=False):
                # Informations du projet
                col1, col2, col3 = st.columns([2, 1, 1])

                with col1:
                    st.markdown(f"**Client:** {project['client'] or 'Non défini'}")
                    st.markdown(f"**Version:** {project['version']}")
                    if project['context']:
                        st.markdown(f"**Description:** {project['context'][:200]}..." if len(project['context']) > 200 else f"**Description:** {project['context']}")

                with col2:
                    # Afficher rôle
                    role_badge = ""
                    user_role = project.get('role', 'owner')
                    if user_role:
                        role_badges = {
                            'owner': ' Propriétaire',
                            'editor': ' Éditeur',
                            'viewer': ' Lecteur'
                        }
                        st.markdown(f"**Rôle:** {role_badges.get(user_role, user_role)}")

                    # Afficher propriétaire si pas owner
                    if 'owner_email' in project and user_role != 'owner':
                        st.markdown(f"**Par:** {project['owner_email']}")

                with col3:
                    # Bouton activer
                    if st.session_state.active_project_id == project['id']:
                        st.success(" Actif")
                    else:
                        if st.button("📌 Activer", key=f"activate_{project['id']}"):
                            st.session_state.active_project_id = project['id']
                            st.success(f" Projet '{project['name']}' activé")
                            st.rerun()

                    # Bouton supprimer (owner seulement)
                    is_owner = user_role == 'owner'
                    if is_owner:
                        if st.button(" Supprimer", key=f"delete_{project['id']}", type="secondary"):
                            if st.session_state.active_project_id == project['id']:
                                st.session_state.active_project_id = None
                            delete_project(project['id'])
                            st.success(f" Projet '{project['name']}' supprimé")
                            st.rerun()

                st.divider()

                # GESTION DES MEMBRES (intégré directement ici)
                st.subheader(" Membres de l'équipe")

                # Récupérer le propriétaire
                owner_query = execute_query(
                    "SELECT u.id, u.email FROM projects p JOIN users u ON p.user_id = u.id WHERE p.id = ?",
                    (project['id'],)
                )
                owner_data = row_to_dict(owner_query[0]) if owner_query else None

                # Récupérer les membres
                members = get_project_members(project['id'])

                # Afficher le propriétaire
                if owner_data:
                    col_m1, col_m2, col_m3 = st.columns([3, 1, 1])
                    with col_m1:
                        st.markdown(f"**{owner_data['email']}**")
                    with col_m2:
                        st.markdown(" Propriétaire")
                    with col_m3:
                        st.markdown("—")

                # Afficher les membres
                for member in members:
                    col_m1, col_m2, col_m3 = st.columns([3, 1, 1])

                    with col_m1:
                        st.markdown(f"**{member['email']}**")
                        if member.get('invited_by_email'):
                            st.caption(f"Invité par {member['invited_by_email']}")

                    with col_m2:
                        role_icons = {
                            'editor': ' Éditeur',
                            'viewer': ' Lecteur'
                        }

                        # Changer le rôle (owner seulement)
                        if is_owner:
                            new_role = st.selectbox(
                                "Rôle",
                                options=['viewer', 'editor'],
                                index=0 if member['role'] == 'viewer' else 1,
                                format_func=lambda x: ' Lecteur' if x == 'viewer' else ' Éditeur',
                                key=f"role_{project['id']}_{member['id']}",
                                label_visibility="collapsed"
                            )

                            if new_role != member['role']:
                                if st.button(" Changer", key=f"save_role_{project['id']}_{member['id']}"):
                                    success, msg = update_member_role(project['id'], member['user_id'], new_role)
                                    if success:
                                        st.success(msg)
                                        st.rerun()
                                    else:
                                        st.error(msg)
                        else:
                            st.markdown(role_icons.get(member['role'], member['role']))

                    with col_m3:
                        # Retirer membre (owner seulement)
                        if is_owner:
                            if st.button("", key=f"remove_{project['id']}_{member['id']}"):
                                success, msg = remove_member_from_project(project['id'], member['user_id'])
                                if success:
                                    st.success(msg)
                                    st.rerun()
                                else:
                                    st.error(msg)
                        else:
                            st.markdown("—")

                # Total membres
                total_members = len(members) + 1  # +1 pour le propriétaire
                st.caption(f"**Total:** {total_members} membre(s)")

                # Inviter un nouveau membre (owner seulement)
                if is_owner:
                    st.divider()
                    st.markdown("** Inviter un membre**")

                    col_inv1, col_inv2, col_inv3 = st.columns([3, 2, 1])

                    with col_inv1:
                        invite_email = st.text_input(
                            "Email de l'utilisateur",
                            placeholder="exemple@email.com",
                            key=f"invite_email_{project['id']}",
                            label_visibility="collapsed"
                        )

                    with col_inv2:
                        invite_role = st.selectbox(
                            "Rôle",
                            options=['viewer', 'editor'],
                            format_func=lambda x: ' Lecteur' if x == 'viewer' else ' Éditeur',
                            key=f"invite_role_{project['id']}",
                            label_visibility="collapsed"
                        )

                    with col_inv3:
                        if st.button(" Inviter", key=f"invite_btn_{project['id']}"):
                            if not invite_email:
                                st.error(" Veuillez entrer un email")
                            else:
                                success, msg = add_member_to_project(project['id'], invite_email, invite_role, user_id)
                                if success:
                                    st.success(msg)
                                    st.rerun()
                                else:
                                    st.error(msg)

                    st.caption(" L'utilisateur doit avoir un compte pour être ajouté")

        st.divider()

        # Tableau récapitulatif
        st.subheader(" Tableau récapitulatif")
        df = pd.DataFrame(projects)

        # Sélectionner les colonnes à afficher
        columns_to_show = ['name', 'client', 'start_date', 'end_date', 'version']
        if 'role' in df.columns:
            columns_to_show.append('role')

        df_display = df[columns_to_show]
        df_display.columns = ['Nom', 'Client', 'Début', 'Fin', 'Version'] + (['Rôle'] if 'role' in df.columns else [])

        st.dataframe(df_display, use_container_width=True, hide_index=True)

with tab2:
    st.header("Créer un nouveau projet")

    with st.form("create_project_form"):
        name = st.text_input("Nom du projet *", placeholder="Ex: Refonte site e-commerce")
        client = st.text_input("Client", placeholder="Ex: Entreprise XYZ")
        context = st.text_area("Contexte / Description", placeholder="Décrivez le contexte du projet...", height=150)

        col1, col2 = st.columns(2)
        with col1:
            start_date = st.date_input("Date de début")
        with col2:
            end_date = st.date_input("Date de fin")

        version = st.text_input("Version", value="1.0")

        submit = st.form_submit_button(" Créer le projet", type="primary", use_container_width=True)

        if submit:
            if not name:
                st.error(" Le nom du projet est obligatoire")
            else:
                project_id = create_project(
                    user_id=user_id,
                    name=name,
                    context=context,
                    client=client,
                    start_date=str(start_date),
                    end_date=str(end_date),
                    version=version
                )

                st.success(f" Projet '{name}' créé avec succès !")
                st.session_state.active_project_id = project_id
                st.balloons()
                st.info(" Rechargement de la page...")
                st.rerun()

st.divider()

# Modifier le projet actif
if st.session_state.active_project_id:
    with st.expander("✏️ Modifier le projet actif"):
        project = get_project_by_id(st.session_state.active_project_id)

        # Vérifier les permissions
        if can_user_edit_project(st.session_state.active_project_id, user_id):
            with st.form("edit_project_form"):
                name = st.text_input("Nom du projet", value=project['name'])
                client = st.text_input("Client", value=project['client'] or "")
                context = st.text_area("Contexte", value=project['context'] or "", height=150)

                col1, col2 = st.columns(2)
                with col1:
                    start_date = st.text_input("Date de début", value=project['start_date'] or "")
                with col2:
                    end_date = st.text_input("Date de fin", value=project['end_date'] or "")

                version = st.text_input("Version", value=project['version'])

                submit = st.form_submit_button(" Enregistrer les modifications", type="primary")

                if submit:
                    update_project(
                        st.session_state.active_project_id,
                        name=name,
                        client=client,
                        context=context,
                        start_date=start_date,
                        end_date=end_date,
                        version=version
                    )
                    st.success(" Projet mis à jour avec succès !")
                    st.rerun()
        else:
            st.warning(" Vous n'avez pas les permissions pour modifier ce projet")
