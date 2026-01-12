"""
Module de gestion des projets
CRUD complet pour les projets BC1/BC2
"""
from typing import Optional, List, Dict, Any
from datetime import datetime
from db import execute_query, execute_update, row_to_dict, get_connection
import json
from analysis_links import build_structured_pestel, build_structured_swot, get_analysis_links


def create_project(user_id: int, name: str, context: str = "", client: str = "",
                   start_date: str = "", end_date: str = "", version: str = "1.0") -> int:
    """Crée un nouveau projet"""
    project_id = execute_update(
        """INSERT INTO projects (user_id, name, context, client, start_date, end_date, version)
           VALUES (?, ?, ?, ?, ?, ?, ?)""",
        (user_id, name, context, client, start_date, end_date, version)
    )
    return project_id


def get_user_projects(user_id: int) -> List[Dict[str, Any]]:
    """Récupère tous les projets d'un utilisateur (propriétaire + membre)"""
    # Import ici pour éviter les imports circulaires
    from collaboration import get_user_accessible_projects
    return get_user_accessible_projects(user_id)


def get_project_by_id(project_id: int) -> Optional[Dict[str, Any]]:
    """Récupère un projet par son ID"""
    results = execute_query(
        "SELECT * FROM projects WHERE id = ?",
        (project_id,)
    )
    if not results:
        return None
    return row_to_dict(results[0])


def update_project(project_id: int, **kwargs) -> None:
    """Met à jour un projet (champs dynamiques)"""
    fields = []
    values = []

    for key, value in kwargs.items():
        if key in ['name', 'context', 'client', 'start_date', 'end_date', 'version']:
            fields.append(f"{key} = ?")
            values.append(value)

    if not fields:
        return

    fields.append("updated_at = CURRENT_TIMESTAMP")
    values.append(project_id)

    query = f"UPDATE projects SET {', '.join(fields)} WHERE id = ?"
    execute_update(query, tuple(values))


def delete_project(project_id: int) -> None:
    """Supprime un projet et toutes ses données associées"""
    execute_update("DELETE FROM projects WHERE id = ?", (project_id,))


def get_project_full_data(project_id: int) -> Dict[str, Any]:
    """
    Récupère toutes les données d'un projet (pour export JSON)
    Inclut : project, qqoqccp, pestel, swot, risks
    """
    data = {}

    # Projet
    project = get_project_by_id(project_id)
    if not project:
        return {}
    data['project'] = project

    # QQOQCCP
    qqoqccp_rows = execute_query(
        "SELECT * FROM qqoqccp WHERE project_id = ?",
        (project_id,)
    )
    data['qqoqccp'] = row_to_dict(qqoqccp_rows[0]) if qqoqccp_rows else None

    # PESTEL
    pestel_rows = execute_query(
        "SELECT * FROM pestel WHERE project_id = ? ORDER BY category",
        (project_id,)
    )
    data['pestel'] = [row_to_dict(row) for row in pestel_rows]
    data['pestel_structured'] = build_structured_pestel(data['pestel'])

    # SWOT
    swot_rows = execute_query(
        "SELECT * FROM swot WHERE project_id = ? ORDER BY category",
        (project_id,)
    )
    data['swot'] = [row_to_dict(row) for row in swot_rows]
    data['swot_structured'] = build_structured_swot(data['swot'])

    # Risks
    risks_rows = execute_query(
        "SELECT * FROM risks WHERE project_id = ? ORDER BY probability * severity DESC",
        (project_id,)
    )
    data['risks'] = [row_to_dict(row) for row in risks_rows]

    # RÇ¸sumÇ¸s croisÇ¸s
    data['analysis_links'] = get_analysis_links(project_id)

    return data


def import_project_from_json(user_id: int, json_data: Dict[str, Any]) -> int:
    """
    Importe un projet depuis des données JSON
    Retourne l'ID du nouveau projet créé
    """
    conn = get_connection()
    cursor = conn.cursor()

    try:
        # Créer le projet
        project_data = json_data.get('project', {})
        cursor.execute(
            """INSERT INTO projects (user_id, name, context, client, start_date, end_date, version)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (
                user_id,
                project_data.get('name', 'Projet importé'),
                project_data.get('context', ''),
                project_data.get('client', ''),
                project_data.get('start_date', ''),
                project_data.get('end_date', ''),
                project_data.get('version', '1.0')
            )
        )
        new_project_id = cursor.lastrowid

        # QQOQCCP
        qqoqccp_data = json_data.get('qqoqccp')
        if qqoqccp_data:
            cursor.execute(
                """INSERT INTO qqoqccp (project_id, qui, quoi, ou, quand, comment, combien, pourquoi, ai_synthesis)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (
                    new_project_id,
                    qqoqccp_data.get('qui', ''),
                    qqoqccp_data.get('quoi', ''),
                    qqoqccp_data.get('ou', ''),
                    qqoqccp_data.get('quand', ''),
                    qqoqccp_data.get('comment', ''),
                    qqoqccp_data.get('combien', ''),
                    qqoqccp_data.get('pourquoi', ''),
                    qqoqccp_data.get('ai_synthesis', '')
                )
            )

        # PESTEL
        pestel_data = json_data.get('pestel', [])
        if not pestel_data and isinstance(json_data.get('pestel_structured'), dict):
            pestel_data = json_data['pestel_structured'].get('pestel', [])
        for item in pestel_data:
            cursor.execute(
                """INSERT INTO pestel (project_id, category, observation, impact, decision)
                   VALUES (?, ?, ?, ?, ?)""",
                (
                    new_project_id,
                    item.get('category', ''),
                    item.get('observation', ''),
                    item.get('impact', ''),
                    item.get('decision', '')
                )
            )

        # SWOT
        swot_data = json_data.get('swot', [])
        if not swot_data and isinstance(json_data.get('swot_structured'), dict):
            swot_structured = json_data['swot_structured'].get('swot', {})
            if isinstance(swot_structured, dict):
                for cat, values in swot_structured.items():
                    if isinstance(values, list):
                        for val in values:
                            swot_data.append({"category": cat, "content": val})

        for item in swot_data:
            cursor.execute(
                """INSERT INTO swot (project_id, category, content)
                   VALUES (?, ?, ?)""",
                (new_project_id, item.get('category', ''), item.get('content', ''))
            )

        # Risks
        risks_data = json_data.get('risks', [])
        for risk in risks_data:
            cursor.execute(
                """INSERT INTO risks (project_id, title, probability, severity, prevention, plan_b, owner, status)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                (
                    new_project_id,
                    risk.get('title', ''),
                    risk.get('probability', 3),
                    risk.get('severity', 3),
                    risk.get('prevention', ''),
                    risk.get('plan_b', ''),
                    risk.get('owner', ''),
                    risk.get('status', 'Identifié')
                )
            )

        # RÇ¸sumÇ¸s croisÇ¸s (optionnel)
        links = json_data.get('analysis_links')
        if links:
            cursor.execute(
                """INSERT OR REPLACE INTO analysis_links
                   (project_id, pestel_resume, swot_resume, pestel_to_swot, swot_to_pestel, updated_at)
                   VALUES (?, ?, ?, ?, ?, CURRENT_TIMESTAMP)""",
                (
                    new_project_id,
                    links.get('pestel_resume', ''),
                    links.get('swot_resume', ''),
                    links.get('pestel_to_swot', ''),
                    links.get('swot_to_pestel', '')
                )
            )

        conn.commit()
        return new_project_id

    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()
