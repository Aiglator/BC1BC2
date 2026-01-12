"""
Module de gestion de la collaboration multi-utilisateurs
Permet de partager des projets entre plusieurs utilisateurs avec des rÇïles et un chat d'Ç¸quipe
"""
from typing import Optional, List, Dict, Any
from db import execute_query, execute_update, row_to_dict


# RÇïles disponibles
ROLES = {
    'owner': 'PropriÇ¸taire (tous droits)',
    'editor': 'Ç%diteur (modification)',
    'viewer': 'Lecteur (lecture seule)'
}


def add_member_to_project(project_id: int, user_email: str, role: str, invited_by: int) -> tuple:
    """
    Ajoute un membre Çÿ un projet
    Retourne (success: bool, message: str)
    """
    # VÇ¸rifier que l'utilisateur existe
    user_results = execute_query("SELECT id FROM users WHERE email = ?", (user_email,))

    if not user_results:
        return False, f"ƒ?O Aucun utilisateur trouvÇ¸ avec l'email {user_email}"

    user_id = row_to_dict(user_results[0])['id']

    # VÇ¸rifier qu'il n'est pas dÇ¸jÇÿ membre
    existing = execute_query(
        "SELECT id FROM project_members WHERE project_id = ? AND user_id = ?",
        (project_id, user_id)
    )

    if existing:
        return False, f"ƒ?O Cet utilisateur est dÇ¸jÇÿ membre du projet"

    # Ajouter le membre
    try:
        execute_update(
            """INSERT INTO project_members (project_id, user_id, role, invited_by)
               VALUES (?, ?, ?, ?)""",
            (project_id, user_id, role, invited_by)
        )

        # Logger l'activitÇ¸
        log_activity(project_id, invited_by, 'member_added', f"Ajout de {user_email} comme {role}")

        return True, f"ƒo. {user_email} ajoutÇ¸ comme {ROLES.get(role, role)}"
    except Exception as e:
        return False, f"ƒ?O Erreur : {str(e)}"


def remove_member_from_project(project_id: int, user_id: int) -> tuple:
    """
    Retire un membre d'un projet
    Retourne (success: bool, message: str)
    """
    try:
        execute_update(
            "DELETE FROM project_members WHERE project_id = ? AND user_id = ?",
            (project_id, user_id)
        )
        return True, "ƒo. Membre retirÇ¸ du projet"
    except Exception as e:
        return False, f"ƒ?O Erreur : {str(e)}"


def get_project_members(project_id: int) -> List[Dict[str, Any]]:
    """RÇ¸cupÇùre tous les membres d'un projet"""
    results = execute_query(
        """SELECT pm.*, u.email, inviter.email as invited_by_email
           FROM project_members pm
           JOIN users u ON pm.user_id = u.id
           LEFT JOIN users inviter ON pm.invited_by = inviter.id
           WHERE pm.project_id = ?
           ORDER BY pm.invited_at DESC""",
        (project_id,)
    )
    return [row_to_dict(r) for r in results]


def get_user_role_in_project(project_id: int, user_id: int) -> Optional[str]:
    """RÇ¸cupÇùre le rÇïle d'un utilisateur dans un projet"""
    # VÇ¸rifier si c'est le propriÇ¸taire du projet
    owner_results = execute_query(
        "SELECT user_id FROM projects WHERE id = ? AND user_id = ?",
        (project_id, user_id)
    )

    if owner_results:
        return 'owner'

    # VÇ¸rifier dans la table des membres
    member_results = execute_query(
        "SELECT role FROM project_members WHERE project_id = ? AND user_id = ?",
        (project_id, user_id)
    )

    if member_results:
        return row_to_dict(member_results[0])['role']

    return None


def can_user_edit_project(project_id: int, user_id: int) -> bool:
    """VÇ¸rifie si un utilisateur peut modifier un projet"""
    role = get_user_role_in_project(project_id, user_id)
    return role in ['owner', 'editor']


def can_user_view_project(project_id: int, user_id: int) -> bool:
    """VÇ¸rifie si un utilisateur peut voir un projet"""
    role = get_user_role_in_project(project_id, user_id)
    return role in ['owner', 'editor', 'viewer']


def get_user_accessible_projects(user_id: int) -> List[Dict[str, Any]]:
    """RÇ¸cupÇùre tous les projets accessibles par un utilisateur (propriÇ¸taire + membre)"""
    # Projets dont l'utilisateur est propriÇ¸taire
    owned_results = execute_query(
        """SELECT p.*, 'owner' as role, u.email as owner_email
           FROM projects p
           JOIN users u ON p.user_id = u.id
           WHERE p.user_id = ?
           ORDER BY p.updated_at DESC""",
        (user_id,)
    )

    owned = [row_to_dict(r) for r in owned_results]

    # Projets dont l'utilisateur est membre
    member_results = execute_query(
        """SELECT p.*, pm.role, u.email as owner_email
           FROM projects p
           JOIN project_members pm ON p.id = pm.project_id
           JOIN users u ON p.user_id = u.id
           WHERE pm.user_id = ?
           ORDER BY p.updated_at DESC""",
        (user_id,)
    )

    members = [row_to_dict(r) for r in member_results]

    return owned + members


def update_member_role(project_id: int, user_id: int, new_role: str) -> tuple:
    """
    Met Çÿ jour le rÇïle d'un membre
    Retourne (success: bool, message: str)
    """
    try:
        execute_update(
            "UPDATE project_members SET role = ? WHERE project_id = ? AND user_id = ?",
            (new_role, project_id, user_id)
        )
        return True, f"ƒo. RÇïle mis Çÿ jour : {ROLES.get(new_role, new_role)}"
    except Exception as e:
        return False, f"ƒ?O Erreur : {str(e)}"


def log_activity(project_id: int, user_id: int, action: str, details: str = ""):
    """Enregistre une activitÇ¸ dans le projet"""
    try:
        execute_update(
            """INSERT INTO project_activity (project_id, user_id, action, details)
               VALUES (?, ?, ?, ?)""",
            (project_id, user_id, action, details)
        )
    except:
        pass  # Silent fail pour ne pas bloquer l'app


def get_project_activity(project_id: int, limit: int = 20) -> List[Dict[str, Any]]:
    """RÇ¸cupÇùre l'historique d'activitÇ¸ d'un projet"""
    results = execute_query(
        """SELECT pa.*, u.email
           FROM project_activity pa
           JOIN users u ON pa.user_id = u.id
           WHERE pa.project_id = ?
           ORDER BY pa.created_at DESC
           LIMIT ?""",
        (project_id, limit)
    )
    return [row_to_dict(r) for r in results]


def add_chat_message(project_id: int, user_id: Optional[int], message: str, author_type: str = "user") -> None:
    """Ajoute un message de chat collaboratif"""
    execute_update(
        """INSERT INTO project_chat (project_id, user_id, author_type, message)
           VALUES (?, ?, ?, ?)""",
        (project_id, user_id, author_type, message)
    )


def get_chat_messages(project_id: int, limit: int = 200) -> List[Dict[str, Any]]:
    """RÇ¸cupÇùre les derniers messages du chat du projet"""
    results = execute_query(
        """SELECT pc.*, u.email
           FROM project_chat pc
           LEFT JOIN users u ON pc.user_id = u.id
           WHERE pc.project_id = ?
           ORDER BY pc.created_at DESC
           LIMIT ?""",
        (project_id, limit)
    )
    return [row_to_dict(r) for r in results]
