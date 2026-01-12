"""
Widgets réutilisables pour les sections
Commentaires, résumés, aide contextuelle
"""
import streamlit as st
from collab_tools import (
    add_section_comment,
    get_section_comments,
    delete_comment,
    get_section_summary,
    get_contextual_summary,
    save_section_summary
)
from collaboration import get_user_role_in_project, can_user_edit_project


def display_section_summary(project_id: int, section_name: str):
    """Affiche le résumé d'une section si disponible"""
    summary = get_section_summary(project_id, section_name)

    if summary:
        with st.expander(" Résumé de cette section", expanded=False):
            st.info(summary)
    else:
        st.caption(" Aucun résumé disponible pour cette section")


def display_contextual_help(project_id: int, section_name: str):
    """Affiche une aide contextuelle basée sur les autres sections"""
    context = get_contextual_summary(project_id, section_name)

    with st.expander(" Contexte du projet (aide)", expanded=False):
        st.markdown(context)


def display_section_comments(project_id: int, section_name: str, user_id: int):
    """
    Affiche les commentaires d'une section + formulaire pour en ajouter
    """
    with st.expander(" Commentaires sur cette section", expanded=False):
        # Formulaire d'ajout de commentaire
        with st.form(f"add_comment_{section_name}", clear_on_submit=True):
            comment_text = st.text_area(
                "Ajouter un commentaire",
                placeholder="Votre commentaire...",
                height=80
            )

            submit = st.form_submit_button(" Poster", type="primary")

            if submit:
                if comment_text.strip():
                    add_section_comment(project_id, section_name, user_id, comment_text.strip())
                    st.success(" Commentaire ajouté !")
                    st.rerun()
                else:
                    st.error(" Le commentaire ne peut pas être vide")

        st.divider()

        # Afficher les commentaires existants
        comments = get_section_comments(project_id, section_name)

        if comments:
            st.markdown(f"**{len(comments)} commentaire(s)**")

            for comment in comments:
                col1, col2 = st.columns([5, 1])

                with col1:
                    author_name = comment['author_email'].split('@')[0]
                    st.markdown(f"**{author_name}**: {comment['comment']}")
                    st.caption(comment['created_at'][:16])

                with col2:
                    # Supprimer seulement si c'est son propre commentaire
                    # Vérifier l'email de l'utilisateur actuel
                    user_email = st.session_state.user['email']
                    if comment['author_email'] == user_email:
                        if st.button("", key=f"del_comment_{comment['id']}"):
                            if delete_comment(comment['id'], user_id):
                                st.success("Commentaire supprimé")
                                st.rerun()

                st.divider()
        else:
            st.info(" Aucun commentaire encore")


def check_viewer_mode(project_id: int, user_id: int) -> bool:
    """
    Vérifie si l'utilisateur est en mode viewer
    Retourne True si viewer (bloque l'édition)
    """
    user_role = get_user_role_in_project(project_id, user_id)

    if user_role == 'viewer':
        st.warning(" **Mode Lecteur**: Vous pouvez consulter cette section mais pas la modifier.")
        return True

    return False


def section_toolbar(project_id: int, section_name: str, user_id: int, show_summary: bool = True, show_context: bool = True, show_comments: bool = True):
    """
    Barre d'outils complète pour une section
    Résumé + Contexte + Commentaires
    """
    st.divider()

    # Vérifier mode lecteur
    is_viewer = check_viewer_mode(project_id, user_id)

    # Résumé
    if show_summary:
        display_section_summary(project_id, section_name)

    # Contexte
    if show_context:
        display_contextual_help(project_id, section_name)

    # Commentaires
    if show_comments:
        display_section_comments(project_id, section_name, user_id)

    return is_viewer


def ai_generate_button(section_name: str, generate_callback, project_id: int, user_id: int):
    """
    Bouton pour générer du contenu avec l'IA
    Retourne True si viewer (pour bloquer)
    """
    # Vérifier permissions
    if not can_user_edit_project(project_id, user_id):
        st.warning(" Seuls les propriétaires et éditeurs peuvent utiliser la génération IA")
        return True

    if st.button(f" Générer {section_name} avec l'IA", type="secondary"):
        with st.spinner(f" Génération de {section_name} en cours..."):
            result = generate_callback()
            if result:
                st.success(f" {section_name} généré avec succès !")
                st.rerun()
            else:
                st.error(" Erreur lors de la génération")

    return False


def save_auto_summary(project_id: int, section_name: str, data: dict, ai_callback):
    """
    Sauvegarde automatiquement un résumé de section avec l'IA
    """
    try:
        summary = ai_callback(data)
        if summary:
            save_section_summary(project_id, section_name, summary, auto=True)
    except Exception as e:
        # Pas grave si ça échoue, c'est juste un résumé
        pass
