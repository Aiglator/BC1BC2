"""
Point d'entrée principal de l'application BC Tool MVP
Streamlit app avec navigation et gestion de session
"""
import streamlit as st
from auth import authenticate_user, get_user_by_id
from projects import get_project_by_id
from collaboration import get_user_role_in_project, get_project_members
from style_simple import apply_simple_dark_style
from style import display_stat_card

# Configuration de la page
st.set_page_config(
    page_title="BC Tool MVP",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialiser la session
if 'user' not in st.session_state:
    st.session_state.user = None

if 'active_project_id' not in st.session_state:
    st.session_state.active_project_id = None


def main():
    """Fonction principale de l'application"""

    # Appliquer le style simple dark
    apply_simple_dark_style()

    # Si pas connecté, afficher page de connexion
    if st.session_state.user is None:
        st.title(" BC Tool MVP - Connexion")
        st.info("👈 Utilisez la barre latérale pour vous connecter ou créer un compte")

        with st.sidebar:
            st.header("Navigation")
            st.page_link("pages/1_Login.py", label=" Connexion / Inscription")

        st.markdown("""
        ## Bienvenue sur BC Tool MVP

        **Outil de gestion de projet BC1/BC2 (Chef de Projet Digital)**

        ### Fonctionnalités (20 sections BC1/BC2) :
        **BC1 - Cadrage & Stratégie**
        -  QQOQCCP (Cadrage initial)
        -  PESTEL (Analyse contexte)
        -  SWOT (Diagnostic)
        -  Personas & User Journey
        -  Objectifs SMART & KPI
        -  Périmètre (IN/OUT & MoSCoW)
        -  Parties Prenantes & RACI
        -  Méthodologie projet
        -  WBS & Planning
        -  Registre des risques + matrice 5x5

        **BC2 - Pilotage & Qualité**
        -  Pilotage & Suivi
        -  Communication
        -  Gestion des changements (PDCA)
        -  Qualité & Tests (DoD)
        -  Livraison
        -  Bilan & RETEX

        **Annexes**
        -  Budget
        -  RGPD & Sécurité
        -  Export/Import JSON complet
        -  Assistant IA (mode coach)

        ### Pour commencer :
        1. Créez un compte ou connectez-vous
        2. Créez votre premier projet
        3. Remplissez les analyses BC1/BC2
        """)
        return

    # Utilisateur connecté
    with st.sidebar:
        # Afficher nom complet si disponible, sinon email
        user_display = st.session_state.user['email']
        if st.session_state.user.get('first_name') and st.session_state.user.get('last_name'):
            user_display = f"{st.session_state.user['first_name']} {st.session_state.user['last_name']}"
        elif st.session_state.user.get('first_name'):
            user_display = st.session_state.user['first_name']

        st.success(f"Connecté: {user_display}")

        # Lien vers Mon Compte
        st.page_link("pages/0_Mon_Compte.py", label="Mon Compte")

        # Afficher notifications non lues
        try:
            from collab_tools import get_unread_count
            unread = get_unread_count(st.session_state.user['id'])
            if unread > 0:
                st.warning(f"{unread} notification(s) non lue(s)")
        except:
            pass  # Si erreur, ignorer

        # Afficher le projet actif
        if st.session_state.active_project_id:
            project = get_project_by_id(st.session_state.active_project_id)
            if project:
                st.info(f" Projet actif : **{project['name']}**")
            else:
                st.session_state.active_project_id = None

        st.divider()
        st.header("Navigation")

        # Liens de navigation
        st.page_link("pages/2_Projects.py", label=" Mes Projets")

        if st.session_state.active_project_id:
            st.markdown("**BC1 - Cadrage**")
            st.page_link("pages/3_QQOQCCP.py", label=" QQOQCCP")
            st.page_link("pages/4_PESTEL_NEW.py", label=" PESTEL (Hexagonal)")
            st.page_link("pages/5_SWOT_NEW.py", label=" SWOT (4 Quadrants)")
            st.page_link("pages/8_Personas.py", label=" Personas & UX")
            st.page_link("pages/9_Objectifs.py", label=" Objectifs SMART")
            st.page_link("pages/10_Perimetre.py", label=" Périmètre")
            st.page_link("pages/11_Stakeholders.py", label=" Parties Prenantes")
            st.page_link("pages/12_Methodologie.py", label=" Méthodologie")
            st.page_link("pages/13_WBS.py", label=" WBS & Planning")
            st.page_link("pages/6_Risks.py", label=" Risques")

            st.markdown("**BC2 - Pilotage**")
            st.page_link("pages/14_Pilotage.py", label=" Pilotage & Suivi")
            st.page_link("pages/15_Communication.py", label=" Communication")
            st.page_link("pages/16_Changes.py", label=" Changements")
            st.page_link("pages/17_Qualite.py", label=" Qualité & Tests")
            st.page_link("pages/18_Livraison.py", label=" Livraison")
            st.page_link("pages/19_Bilan.py", label=" Bilan & RETEX")

            st.markdown("**Annexes**")
            st.page_link("pages/20_Budget.py", label=" Budget")
            st.page_link("pages/21_RGPD.py", label=" RGPD")
            st.page_link("pages/7_Export.py", label=" Export/Import")

            st.divider()
            st.markdown("** Collaboration**")
            st.page_link("pages/24_Chat_Equipe.py", label=" Chat & Notifications")
            st.page_link("pages/23_Taches.py", label=" Tâches & Assignations")

        st.divider()

        if st.button(" Déconnexion", use_container_width=True):
            st.session_state.user = None
            st.session_state.active_project_id = None
            st.rerun()

    # Page d'accueil pour utilisateur connecté
    st.title(" BC Tool MVP - Tableau de bord")

    if not st.session_state.active_project_id:
        st.warning(" Aucun projet actif. Créez ou sélectionnez un projet pour commencer.")
        if st.button(" Aller à Mes Projets", type="primary"):
            st.switch_page("pages/2_Projects.py")
    else:
        project = get_project_by_id(st.session_state.active_project_id)
        if project:
            # Récupérer le rôle et les membres
            user_role = get_user_role_in_project(st.session_state.active_project_id, st.session_state.user['id'])
            members = get_project_members(st.session_state.active_project_id)

            # En-tête avec rôle
            col_title, col_role = st.columns([3, 1])
            with col_title:
                st.success(f" Projet actif : **{project['name']}**")
            with col_role:
                role_badges = {
                    'owner': ' Propriétaire',
                    'editor': ' Éditeur',
                    'viewer': ' Lecteur'
                }
                if user_role:
                    st.info(role_badges.get(user_role, user_role))

            # Infos projet avec design amélioré
            col1, col2, col3, col4 = st.columns(4)

            with col1:
                st.markdown(display_stat_card("Client", project.get('client', 'Non défini'), "", "#2196F3"), unsafe_allow_html=True)

            with col2:
                st.markdown(display_stat_card("Début", project.get('start_date', 'Non défini'), "", "#4CAF50"), unsafe_allow_html=True)

            with col3:
                st.markdown(display_stat_card("Version", project.get('version', '1.0'), "🔢", "#FF9800"), unsafe_allow_html=True)

            with col4:
                st.markdown(display_stat_card("Équipe", str(len(members) + 1), "", "#9C27B0"), unsafe_allow_html=True)

            # Contexte
            with st.expander(" Contexte du projet", expanded=False):
                st.markdown(project.get('context', 'Aucun contexte défini'))

            st.divider()

            st.markdown("###  Accès rapide")

            col1, col2, col3, col4 = st.columns(4)

            with col1:
                if st.button(" QQOQCCP", use_container_width=True):
                    st.switch_page("pages/3_QQOQCCP.py")

            with col2:
                if st.button(" PESTEL", use_container_width=True):
                    st.switch_page("pages/4_PESTEL.py")

            with col3:
                if st.button(" SWOT", use_container_width=True):
                    st.switch_page("pages/5_SWOT.py")

            with col4:
                if st.button(" Risques", use_container_width=True):
                    st.switch_page("pages/6_Risks.py")


if __name__ == "__main__":
    main()
