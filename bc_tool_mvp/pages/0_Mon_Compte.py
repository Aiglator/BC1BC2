"""
Page Mon Compte
Gestion du profil utilisateur
"""
import streamlit as st
from db import execute_query, execute_update, row_to_dict
import bcrypt

st.set_page_config(page_title="Mon Compte", page_icon="", layout="wide")

# Vérifier authentification
if 'user' not in st.session_state or st.session_state.user is None:
    st.error("Vous devez être connecté")
    st.stop()

user_id = st.session_state.user['id']

# Récupérer les infos utilisateur
user_result = execute_query("SELECT * FROM users WHERE id = ?", (user_id,))
if not user_result:
    st.error("Utilisateur introuvable")
    st.stop()

user_data = row_to_dict(user_result[0])

st.title("Mon Compte")

# Tabs
tab1, tab2 = st.tabs(["Profil", "Sécurité"])

with tab1:
    st.header("Informations personnelles")

    with st.form("profile_form"):
        col1, col2 = st.columns(2)

        with col1:
            first_name = st.text_input(
                "Prénom",
                value=user_data.get('first_name', ''),
                placeholder="Votre prénom"
            )

        with col2:
            last_name = st.text_input(
                "Nom",
                value=user_data.get('last_name', ''),
                placeholder="Votre nom"
            )

        email = st.text_input(
            "Email",
            value=user_data['email'],
            disabled=True,
            help="L'email ne peut pas être modifié"
        )

        submit = st.form_submit_button("Enregistrer", type="primary", use_container_width=True)

        if submit:
            execute_update(
                "UPDATE users SET first_name = ?, last_name = ? WHERE id = ?",
                (first_name, last_name, user_id)
            )

            # Mettre à jour la session
            st.session_state.user['first_name'] = first_name
            st.session_state.user['last_name'] = last_name

            st.success("Profil mis à jour")
            st.rerun()

    # Affichage des infos
    st.divider()
    st.subheader("Informations du compte")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Email", user_data['email'])
        display_name = f"{user_data.get('first_name', '')} {user_data.get('last_name', '')}".strip()
        if display_name:
            st.metric("Nom complet", display_name)

    with col2:
        st.metric("Date de création", user_data['created_at'][:10])

with tab2:
    st.header("Changer le mot de passe")

    with st.form("password_form"):
        current_password = st.text_input(
            "Mot de passe actuel",
            type="password",
            placeholder="Votre mot de passe actuel"
        )

        new_password = st.text_input(
            "Nouveau mot de passe",
            type="password",
            placeholder="Nouveau mot de passe (min 6 caractères)"
        )

        confirm_password = st.text_input(
            "Confirmer le nouveau mot de passe",
            type="password",
            placeholder="Confirmez le nouveau mot de passe"
        )

        submit_pwd = st.form_submit_button("Changer le mot de passe", type="primary", use_container_width=True)

        if submit_pwd:
            if not current_password or not new_password:
                st.error("Tous les champs sont obligatoires")
            elif len(new_password) < 6:
                st.error("Le nouveau mot de passe doit contenir au moins 6 caractères")
            elif new_password != confirm_password:
                st.error("Les mots de passe ne correspondent pas")
            else:
                # Vérifier mot de passe actuel
                stored_hash = user_data['password_hash']
                if bcrypt.checkpw(current_password.encode('utf-8'), stored_hash.encode('utf-8')):
                    # Hasher le nouveau mot de passe
                    new_hash = bcrypt.hashpw(new_password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

                    execute_update(
                        "UPDATE users SET password_hash = ? WHERE id = ?",
                        (new_hash, user_id)
                    )

                    st.success("Mot de passe changé avec succès")
                else:
                    st.error("Mot de passe actuel incorrect")

st.divider()

# Statistiques utilisateur
st.subheader("Statistiques")

# Compter projets
owned_projects = execute_query(
    "SELECT COUNT(*) as count FROM projects WHERE user_id = ?",
    (user_id,)
)
owned_count = owned_projects[0]['count'] if owned_projects else 0

shared_projects = execute_query(
    "SELECT COUNT(*) as count FROM project_members WHERE user_id = ?",
    (user_id,)
)
shared_count = shared_projects[0]['count'] if shared_projects else 0

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Projets créés", owned_count)

with col2:
    st.metric("Projets partagés", shared_count)

with col3:
    st.metric("Total", owned_count + shared_count)
