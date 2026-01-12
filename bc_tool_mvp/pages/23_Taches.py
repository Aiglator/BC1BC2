"""
Page de gestion des tâches
Assignation de tâches aux membres de l'équipe
"""
import streamlit as st
from db import execute_query, execute_update, row_to_dict
from collaboration import get_project_members, get_user_role_in_project, can_user_edit_project
import pandas as pd
from datetime import datetime, date

st.set_page_config(page_title="Tâches", page_icon="", layout="wide")

# Vérifier authentification
if 'user' not in st.session_state or st.session_state.user is None:
    st.error(" Vous devez être connecté")
    st.stop()

if not st.session_state.active_project_id:
    st.warning(" Aucun projet actif")
    st.stop()

user_id = st.session_state.user['id']
project_id = st.session_state.active_project_id

# Créer table tâches si n'existe pas
execute_update("""
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        project_id INTEGER NOT NULL,
        title TEXT NOT NULL,
        description TEXT,
        assigned_to INTEGER,
        assigned_by INTEGER NOT NULL,
        status TEXT DEFAULT 'todo',
        priority TEXT DEFAULT 'medium',
        due_date TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE,
        FOREIGN KEY (assigned_to) REFERENCES users(id),
        FOREIGN KEY (assigned_by) REFERENCES users(id)
    )
""", ())

# Vérifier permissions
user_role = get_user_role_in_project(project_id, user_id)
can_edit = can_user_edit_project(project_id, user_id)

if not user_role:
    st.error(" Vous n'avez pas accès à ce projet")
    st.stop()

st.title(" Gestion des Tâches")
st.info("Assignez et suivez les tâches de votre équipe")

# Récupérer les membres pour assignation
members_data = get_project_members(project_id)
owner_query = execute_query("SELECT u.id, u.email FROM projects p JOIN users u ON p.user_id = u.id WHERE p.id = ?", (project_id,))
owner_data = row_to_dict(owner_query[0]) if owner_query else None

# Construire liste complète des membres
all_members = []
if owner_data:
    all_members.append({'user_id': owner_data['id'], 'email': owner_data['email'], 'role': 'owner'})
all_members.extend(members_data)

# Tabs
tab1, tab2, tab3 = st.tabs([" Toutes les tâches", " Nouvelle tâche", " Mes tâches"])

with tab1:
    st.header("Liste des tâches")

    # Filtres
    col_filter1, col_filter2, col_filter3 = st.columns(3)

    with col_filter1:
        filter_status = st.selectbox("Statut", ["Tous", "À faire", "En cours", "Terminé", "Bloqué"], key="filter_status")

    with col_filter2:
        filter_priority = st.selectbox("Priorité", ["Toutes", "Basse", "Moyenne", "Haute", "Urgente"], key="filter_priority")

    with col_filter3:
        filter_assigned = st.selectbox(
            "Assigné à",
            ["Tous"] + [m['email'] for m in all_members],
            key="filter_assigned"
        )

    # Construire la requête
    query = "SELECT t.*, u1.email as assigned_to_email, u2.email as assigned_by_email FROM tasks t LEFT JOIN users u1 ON t.assigned_to = u1.id LEFT JOIN users u2 ON t.assigned_by = u2.id WHERE t.project_id = ?"
    params = [project_id]

    status_map = {"À faire": "todo", "En cours": "in_progress", "Terminé": "done", "Bloqué": "blocked"}
    priority_map = {"Basse": "low", "Moyenne": "medium", "Haute": "high", "Urgente": "urgent"}

    if filter_status != "Tous":
        query += " AND t.status = ?"
        params.append(status_map[filter_status])

    if filter_priority != "Toutes":
        query += " AND t.priority = ?"
        params.append(priority_map[filter_priority])

    if filter_assigned != "Tous":
        query += " AND u1.email = ?"
        params.append(filter_assigned)

    query += " ORDER BY CASE t.priority WHEN 'urgent' THEN 1 WHEN 'high' THEN 2 WHEN 'medium' THEN 3 WHEN 'low' THEN 4 END, t.due_date"

    tasks_results = execute_query(query, tuple(params))
    tasks = [row_to_dict(r) for r in tasks_results]

    if tasks:
        # Afficher chaque tâche
        for task in tasks:
            # Icônes de statut
            status_icons = {
                'todo': '',
                'in_progress': '',
                'done': '',
                'blocked': ''
            }

            status_labels = {
                'todo': 'À faire',
                'in_progress': 'En cours',
                'done': 'Terminé',
                'blocked': 'Bloqué'
            }

            # Couleurs de priorité
            priority_colors = {
                'low': '',
                'medium': '',
                'high': '',
                'urgent': ''
            }

            priority_labels = {
                'low': 'Basse',
                'medium': 'Moyenne',
                'high': 'Haute',
                'urgent': 'Urgente'
            }

            with st.expander(f"{status_icons.get(task['status'], '')} {task['title']} - {priority_colors.get(task['priority'], '')} {priority_labels.get(task['priority'], 'Moyenne')}"):
                col1, col2 = st.columns([3, 1])

                with col1:
                    st.markdown(f"**Description:** {task.get('description', '_Aucune description_')}")
                    st.markdown(f"**Assigné à:** {task.get('assigned_to_email', 'Non assigné')}")
                    st.markdown(f"**Créé par:** {task.get('assigned_by_email', 'Inconnu')}")
                    st.markdown(f"**Échéance:** {task.get('due_date', 'Non définie')}")
                    st.markdown(f"**Statut:** {status_labels.get(task['status'], task['status'])}")
                    st.markdown(f"**Priorité:** {priority_labels.get(task['priority'], task['priority'])}")

                with col2:
                    # Changer le statut
                    if can_edit or task['assigned_to'] == user_id:
                        new_status = st.selectbox(
                            "Changer statut",
                            options=['todo', 'in_progress', 'done', 'blocked'],
                            index=['todo', 'in_progress', 'done', 'blocked'].index(task['status']),
                            format_func=lambda x: status_labels.get(x, x),
                            key=f"status_{task['id']}",
                            label_visibility="collapsed"
                        )

                        if st.button(" Sauver", key=f"save_{task['id']}"):
                            execute_update(
                                "UPDATE tasks SET status = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?",
                                (new_status, task['id'])
                            )
                            st.success(" Statut mis à jour")
                            st.rerun()

                    # Supprimer (owner/editor ou créateur)
                    if can_edit or task['assigned_by'] == user_id:
                        if st.button(" Supprimer", key=f"delete_{task['id']}"):
                            execute_update("DELETE FROM tasks WHERE id = ?", (task['id'],))
                            st.success(" Tâche supprimée")
                            st.rerun()

        # Statistiques
        st.divider()
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Total tâches", len(tasks))
        with col2:
            todo_count = len([t for t in tasks if t['status'] == 'todo'])
            st.metric("À faire", todo_count)
        with col3:
            in_progress_count = len([t for t in tasks if t['status'] == 'in_progress'])
            st.metric("En cours", in_progress_count)
        with col4:
            done_count = len([t for t in tasks if t['status'] == 'done'])
            st.metric("Terminées", done_count)

    else:
        st.info("📭 Aucune tâche trouvée avec ces filtres")

with tab2:
    st.header("Créer une nouvelle tâche")

    if not can_edit:
        st.warning(" Seuls les propriétaires et éditeurs peuvent créer des tâches")
    else:
        with st.form("create_task_form"):
            title = st.text_input("Titre de la tâche *", placeholder="Ex: Compléter le QQOQCCP")

            description = st.text_area(
                "Description",
                placeholder="Décrivez la tâche en détail...",
                height=100
            )

            col1, col2 = st.columns(2)

            with col1:
                # Liste des membres pour assignation
                member_options = ["Non assigné"] + [m['email'] for m in all_members]
                assigned_to_email = st.selectbox("Assigner à", member_options)

                priority = st.selectbox(
                    "Priorité",
                    options=['low', 'medium', 'high', 'urgent'],
                    index=1,
                    format_func=lambda x: {'low': ' Basse', 'medium': ' Moyenne', 'high': ' Haute', 'urgent': ' Urgente'}[x]
                )

            with col2:
                due_date = st.date_input("Échéance", min_value=date.today())

                status = st.selectbox(
                    "Statut initial",
                    options=['todo', 'in_progress'],
                    format_func=lambda x: {'todo': ' À faire', 'in_progress': ' En cours'}[x]
                )

            submit = st.form_submit_button(" Créer la tâche", type="primary", use_container_width=True)

            if submit:
                if not title:
                    st.error(" Le titre est obligatoire")
                else:
                    # Trouver l'ID de l'utilisateur assigné
                    assigned_to_id = None
                    if assigned_to_email != "Non assigné":
                        for member in all_members:
                            if member['email'] == assigned_to_email:
                                assigned_to_id = member['user_id']
                                break

                    execute_update(
                        """INSERT INTO tasks (project_id, title, description, assigned_to, assigned_by, status, priority, due_date)
                           VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                        (project_id, title, description, assigned_to_id, user_id, status, priority, str(due_date))
                    )

                    st.success(f" Tâche '{title}' créée !")
                    st.balloons()
                    st.rerun()

with tab3:
    st.header("Mes tâches")

    # Tâches assignées à l'utilisateur
    my_tasks_results = execute_query(
        """SELECT t.*, u.email as assigned_by_email
           FROM tasks t
           LEFT JOIN users u ON t.assigned_by = u.id
           WHERE t.project_id = ? AND t.assigned_to = ?
           ORDER BY CASE t.priority WHEN 'urgent' THEN 1 WHEN 'high' THEN 2 WHEN 'medium' THEN 3 WHEN 'low' THEN 4 END, t.due_date""",
        (project_id, user_id)
    )
    my_tasks = [row_to_dict(r) for r in my_tasks_results]

    if my_tasks:
        for task in my_tasks:
            status_icons = {'todo': '', 'in_progress': '', 'done': '', 'blocked': ''}
            priority_colors = {'low': '', 'medium': '', 'high': '', 'urgent': ''}

            with st.container():
                col1, col2, col3 = st.columns([3, 1, 1])

                with col1:
                    st.markdown(f"### {status_icons.get(task['status'], '')} {task['title']}")
                    st.caption(f"{task.get('description', '_Aucune description_')}")
                    st.caption(f"Assigné par: {task.get('assigned_by_email', 'Inconnu')} | Échéance: {task.get('due_date', 'Non définie')}")

                with col2:
                    st.markdown(f"**Priorité**")
                    st.markdown(f"{priority_colors.get(task['priority'], '')} {task['priority'].capitalize()}")

                with col3:
                    # Quick action buttons
                    if task['status'] != 'done':
                        if st.button(" Terminer", key=f"finish_{task['id']}"):
                            execute_update(
                                "UPDATE tasks SET status = 'done', updated_at = CURRENT_TIMESTAMP WHERE id = ?",
                                (task['id'],)
                            )
                            st.success(" Tâche terminée !")
                            st.rerun()

                st.divider()

        # Stats personnelles
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Mes tâches", len(my_tasks))
        with col2:
            my_todo = len([t for t in my_tasks if t['status'] in ['todo', 'in_progress']])
            st.metric("En attente", my_todo)
        with col3:
            my_done = len([t for t in my_tasks if t['status'] == 'done'])
            st.metric("Terminées", my_done)

    else:
        st.info("📭 Aucune tâche assignée pour le moment")
