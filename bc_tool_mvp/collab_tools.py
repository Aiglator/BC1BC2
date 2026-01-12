"""
Module d'outils de collaboration avancés
Chat, commentaires, notifications, résumés
"""
from db import execute_query, execute_update, row_to_dict
from typing import List, Dict, Optional, Tuple
from datetime import datetime


# ===========================
# CHAT EN TEMPS RÉEL
# ===========================

def send_chat_message(project_id: int, user_id: int, message: str, author_type: str = 'user') -> int:
    """Envoie un message dans le chat du projet"""
    msg_id = execute_update(
        """INSERT INTO project_chat (project_id, user_id, message, author_type)
           VALUES (?, ?, ?, ?)""",
        (project_id, user_id, message, author_type)
    )

    # Créer notifications pour tous les membres (sauf l'auteur)
    members_query = execute_query(
        """SELECT DISTINCT user_id FROM project_members WHERE project_id = ? AND user_id != ?
           UNION
           SELECT user_id FROM projects WHERE id = ? AND user_id != ?""",
        (project_id, user_id, project_id, user_id)
    )

    author_email = execute_query("SELECT email FROM users WHERE id = ?", (user_id,))
    author_name = author_email[0]['email'].split('@')[0] if author_email else "Quelqu'un"

    for member in members_query:
        create_notification(
            user_id=member['user_id'],
            project_id=project_id,
            type='chat',
            title='Nouveau message',
            message=f'{author_name}: {message[:100]}...' if len(message) > 100 else f'{author_name}: {message}'
        )

    return msg_id


def get_chat_messages(project_id: int, limit: int = 50) -> List[Dict]:
    """Récupère les messages du chat"""
    results = execute_query(
        """SELECT
               c.id, c.message, c.created_at, c.author_type,
               u.email as author_email
           FROM project_chat c
           LEFT JOIN users u ON c.user_id = u.id
           WHERE c.project_id = ?
           ORDER BY c.created_at DESC
           LIMIT ?""",
        (project_id, limit)
    )

    messages = [row_to_dict(r) for r in results]
    messages.reverse()  # Afficher du plus ancien au plus récent
    return messages


def send_ai_chat_message(project_id: int, message: str) -> int:
    """Envoie un message automatique de l'IA dans le chat"""
    return execute_update(
        """INSERT INTO project_chat (project_id, user_id, message, author_type)
           VALUES (?, NULL, ?, 'ai')""",
        (project_id, message)
    )


# ===========================
# COMMENTAIRES PAR SECTION
# ===========================

def add_section_comment(project_id: int, section_name: str, user_id: int, comment: str) -> int:
    """Ajoute un commentaire sur une section spécifique"""
    comment_id = execute_update(
        """INSERT INTO section_comments (project_id, section_name, user_id, comment)
           VALUES (?, ?, ?, ?)""",
        (project_id, section_name, user_id, comment)
    )

    # Notification pour les autres membres
    members_query = execute_query(
        """SELECT DISTINCT user_id FROM project_members WHERE project_id = ? AND user_id != ?
           UNION
           SELECT user_id FROM projects WHERE id = ? AND user_id != ?""",
        (project_id, user_id, project_id, user_id)
    )

    author_email = execute_query("SELECT email FROM users WHERE id = ?", (user_id,))
    author_name = author_email[0]['email'].split('@')[0] if author_email else "Quelqu'un"

    for member in members_query:
        create_notification(
            user_id=member['user_id'],
            project_id=project_id,
            type='comment',
            title=f' Commentaire sur {section_name}',
            message=f'{author_name} a commenté: {comment[:100]}...' if len(comment) > 100 else f'{author_name} a commenté: {comment}'
        )

    return comment_id


def get_section_comments(project_id: int, section_name: str) -> List[Dict]:
    """Récupère les commentaires d'une section"""
    results = execute_query(
        """SELECT
               c.id, c.comment, c.created_at,
               u.email as author_email
           FROM section_comments c
           JOIN users u ON c.user_id = u.id
           WHERE c.project_id = ? AND c.section_name = ?
           ORDER BY c.created_at DESC""",
        (project_id, section_name)
    )

    return [row_to_dict(r) for r in results]


def delete_comment(comment_id: int, user_id: int) -> bool:
    """Supprime un commentaire (seulement si l'utilisateur en est l'auteur)"""
    # Vérifier que l'utilisateur est l'auteur
    comment = execute_query(
        "SELECT user_id FROM section_comments WHERE id = ?",
        (comment_id,)
    )

    if comment and comment[0]['user_id'] == user_id:
        execute_update("DELETE FROM section_comments WHERE id = ?", (comment_id,))
        return True
    return False


# ===========================
# NOTIFICATIONS
# ===========================

def create_notification(user_id: int, project_id: int, type: str, title: str, message: str) -> int:
    """Crée une notification pour un utilisateur"""
    return execute_update(
        """INSERT INTO notifications (user_id, project_id, type, title, message)
           VALUES (?, ?, ?, ?, ?)""",
        (user_id, project_id, type, title, message)
    )


def get_user_notifications(user_id: int, unread_only: bool = False, limit: int = 20) -> List[Dict]:
    """Récupère les notifications d'un utilisateur"""
    query = """
        SELECT
            n.id, n.type, n.title, n.message, n.is_read, n.created_at,
            p.name as project_name
        FROM notifications n
        LEFT JOIN projects p ON n.project_id = p.id
        WHERE n.user_id = ?
    """

    if unread_only:
        query += " AND n.is_read = 0"

    query += " ORDER BY n.created_at DESC LIMIT ?"

    results = execute_query(query, (user_id, limit))
    return [row_to_dict(r) for r in results]


def mark_notification_read(notification_id: int) -> None:
    """Marque une notification comme lue"""
    execute_update("UPDATE notifications SET is_read = 1 WHERE id = ?", (notification_id,))


def mark_all_notifications_read(user_id: int) -> None:
    """Marque toutes les notifications comme lues"""
    execute_update("UPDATE notifications SET is_read = 1 WHERE user_id = ?", (user_id,))


def get_unread_count(user_id: int) -> int:
    """Nombre de notifications non lues"""
    results = execute_query(
        "SELECT COUNT(*) as count FROM notifications WHERE user_id = ? AND is_read = 0",
        (user_id,)
    )
    return results[0]['count'] if results else 0


# ===========================
# RÉSUMÉS AUTOMATIQUES
# ===========================

def save_section_summary(project_id: int, section_name: str, summary: str, auto: bool = True) -> None:
    """Sauvegarde un résumé de section"""
    # Vérifier si existe déjà
    existing = execute_query(
        "SELECT id FROM section_summaries WHERE project_id = ? AND section_name = ?",
        (project_id, section_name)
    )

    if existing:
        execute_update(
            """UPDATE section_summaries
               SET summary = ?, auto_generated = ?, updated_at = CURRENT_TIMESTAMP
               WHERE project_id = ? AND section_name = ?""",
            (summary, 1 if auto else 0, project_id, section_name)
        )
    else:
        execute_update(
            """INSERT INTO section_summaries (project_id, section_name, summary, auto_generated)
               VALUES (?, ?, ?, ?)""",
            (project_id, section_name, summary, 1 if auto else 0)
        )


def get_section_summary(project_id: int, section_name: str) -> Optional[str]:
    """Récupère le résumé d'une section"""
    results = execute_query(
        "SELECT summary FROM section_summaries WHERE project_id = ? AND section_name = ?",
        (project_id, section_name)
    )
    return results[0]['summary'] if results else None


def get_all_summaries(project_id: int) -> Dict[str, str]:
    """Récupère tous les résumés d'un projet"""
    results = execute_query(
        "SELECT section_name, summary FROM section_summaries WHERE project_id = ?",
        (project_id,)
    )

    summaries = {}
    for row in results:
        summaries[row['section_name']] = row['summary']

    return summaries


# ===========================
# HELPER - NOTIFIER CHANGEMENT
# ===========================

def notify_section_update(project_id: int, section_name: str, user_id: int, action: str = "mis à jour") -> None:
    """Notifie tous les membres qu'une section a été modifiée"""
    # Récupérer tous les membres (sauf l'auteur)
    members_query = execute_query(
        """SELECT DISTINCT user_id FROM project_members WHERE project_id = ? AND user_id != ?
           UNION
           SELECT user_id FROM projects WHERE id = ? AND user_id != ?""",
        (project_id, user_id, project_id, user_id)
    )

    author_email = execute_query("SELECT email FROM users WHERE id = ?", (user_id,))
    author_name = author_email[0]['email'].split('@')[0] if author_email else "Quelqu'un"

    for member in members_query:
        create_notification(
            user_id=member['user_id'],
            project_id=project_id,
            type='update',
            title=f' {section_name} {action}',
            message=f'{author_name} a {action} la section {section_name}'
        )


# ===========================
# HELPER - RÉSUMÉ CONTEXTUEL
# ===========================

def get_contextual_summary(project_id: int, for_section: str) -> str:
    """
    Génère un résumé contextuel pour aider un membre à travailler sur une section
    En fonction des sections déjà complétées
    """
    summaries = get_all_summaries(project_id)

    # Sections importantes pour le contexte
    important_sections = ['QQOQCCP', 'PESTEL', 'SWOT', 'Objectifs', 'Risques']

    context = f"**Résumé du projet pour travailler sur {for_section}:**\n\n"

    found_any = False
    for section in important_sections:
        if section in summaries and section != for_section:
            context += f"**{section}:** {summaries[section]}\n\n"
            found_any = True

    if not found_any:
        context = "Aucun résumé disponible. Vous êtes le premier à travailler sur ce projet."

    return context
