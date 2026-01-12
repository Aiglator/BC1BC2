"""
Page de connexion et d'inscription
"""
import streamlit as st
from auth import authenticate_user, create_user

st.set_page_config(page_title="Connexion", page_icon="")

st.title(" Connexion / Inscription")

# Tabs pour connexion / inscription
tab1, tab2 = st.tabs([" Connexion", " Inscription"])

with tab1:
    st.header("Connexion")

    with st.form("login_form"):
        email = st.text_input("Email", key="login_email")
        password = st.text_input("Mot de passe", type="password", key="login_password")
        submit = st.form_submit_button("Se connecter", type="primary", use_container_width=True)

        if submit:
            if not email or not password:
                st.error(" Veuillez remplir tous les champs")
            else:
                user = authenticate_user(email, password)
                if user:
                    st.session_state.user = user
                    st.success(f" Connecté en tant que {user['email']}")
                    st.balloons()
                    st.info("Redirection vers l'accueil...")
                    st.switch_page("app.py")
                else:
                    st.error(" Email ou mot de passe incorrect")

with tab2:
    st.header("Créer un compte")

    with st.form("register_form"):
        email = st.text_input("Email", key="register_email")
        password = st.text_input("Mot de passe", type="password", key="register_password")
        password_confirm = st.text_input("Confirmer le mot de passe", type="password", key="register_password_confirm")
        submit = st.form_submit_button("Créer le compte", type="primary", use_container_width=True)

        if submit:
            if not email or not password or not password_confirm:
                st.error(" Veuillez remplir tous les champs")
            elif password != password_confirm:
                st.error(" Les mots de passe ne correspondent pas")
            elif len(password) < 6:
                st.error(" Le mot de passe doit contenir au moins 6 caractères")
            else:
                user_id = create_user(email, password)
                if user_id:
                    st.success(f" Compte créé avec succès ! Vous pouvez maintenant vous connecter.")
                    st.balloons()
                else:
                    st.error(" Cet email est déjà utilisé")

st.divider()
st.caption("BC Tool MVP - Gestion de projet BC1/BC2")
