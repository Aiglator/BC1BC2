"""
Module de gestion de la base de données SQLite
Crée et gère toutes les tables nécessaires au projet BC1/BC2
"""
import sqlite3
import json
from typing import Optional, List, Dict, Any
from datetime import datetime


DB_FILE = "bc_tool.db"


def get_connection():
    """Retourne une connexion SQLite"""
    conn = sqlite3.connect(DB_FILE, check_same_thread=False)
    conn.row_factory = sqlite3.Row  # Pour accéder aux colonnes par nom
    return conn


def init_db():
    """Initialise toutes les tables de la base de données"""
    conn = get_connection()
    cursor = conn.cursor()

    # Table utilisateurs
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            first_name TEXT,
            last_name TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Ajouter colonnes first_name et last_name si elles n'existent pas (bases existantes)
    try:
        cursor.execute("ALTER TABLE users ADD COLUMN first_name TEXT")
    except sqlite3.OperationalError:
        pass

    try:
        cursor.execute("ALTER TABLE users ADD COLUMN last_name TEXT")
    except sqlite3.OperationalError:
        pass

    # Table projets
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            context TEXT,
            client TEXT,
            start_date TEXT,
            end_date TEXT,
            version TEXT DEFAULT '1.0',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    # Table QQOQCCP
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS qqoqccp (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER NOT NULL,
            qui TEXT,
            quoi TEXT,
            ou TEXT,
            quand TEXT,
            comment TEXT,
            combien TEXT,
            pourquoi TEXT,
            ai_synthesis TEXT,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
        )
    """)

    # Table PESTEL
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pestel (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER NOT NULL,
            category TEXT NOT NULL,
            observation TEXT,
            impact TEXT,
            decision TEXT,
            summary TEXT,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
        )
    """)

    # Ajouter la colonne summary si elle n'existe pas dÇ¸jÇÿ (bases existantes)
    try:
        cursor.execute("ALTER TABLE pestel ADD COLUMN summary TEXT")
    except sqlite3.OperationalError:
        pass

    # Table SWOT
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS swot (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER NOT NULL,
            category TEXT NOT NULL,
            content TEXT NOT NULL,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
        )
    """)

    # Table risques
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS risks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            probability INTEGER NOT NULL,
            severity INTEGER NOT NULL,
            prevention TEXT,
            plan_b TEXT,
            owner TEXT,
            status TEXT DEFAULT 'Identifié',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
        )
    """)

    # Table collaboration - Membres du projet
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS project_members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            role TEXT DEFAULT 'viewer',
            invited_by INTEGER,
            invited_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
            FOREIGN KEY (invited_by) REFERENCES users(id),
            UNIQUE(project_id, user_id)
        )
    """)

    # Table activité projet (historique)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS project_activity (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            action TEXT NOT NULL,
            details TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
           FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE,
           FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    # Table pour les notes de collaboration / chat
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS project_chat (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER NOT NULL,
            user_id INTEGER,
            author_type TEXT DEFAULT 'user',
            message TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    # Table pour les rÇ¸sumÇ¸s croises entre analyses (PESTEL <-> SWOT)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS analysis_links (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER UNIQUE NOT NULL,
            pestel_resume TEXT,
            swot_resume TEXT,
            pestel_to_swot TEXT,
            swot_to_pestel TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
        )
    """)

    # Table pour les commentaires sur les sections
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS section_comments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER NOT NULL,
            section_name TEXT NOT NULL,
            user_id INTEGER NOT NULL,
            comment TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    # Table pour les notifications
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notifications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            project_id INTEGER NOT NULL,
            type TEXT NOT NULL,
            title TEXT NOT NULL,
            message TEXT NOT NULL,
            is_read INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id),
            FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
        )
    """)

    # Table pour les résumés automatiques par section
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS section_summaries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER NOT NULL,
            section_name TEXT NOT NULL,
            summary TEXT NOT NULL,
            auto_generated INTEGER DEFAULT 1,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE,
            UNIQUE(project_id, section_name)
        )
    """)

    conn.commit()
    conn.close()


def execute_query(query: str, params: tuple = ()) -> List[sqlite3.Row]:
    """Execute une requête SELECT et retourne les résultats"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(query, params)
    results = cursor.fetchall()
    conn.close()
    return results


def execute_update(query: str, params: tuple = ()) -> int:
    """Execute une requête INSERT/UPDATE/DELETE et retourne le lastrowid"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(query, params)
    conn.commit()
    last_id = cursor.lastrowid
    conn.close()
    return last_id


def row_to_dict(row: sqlite3.Row) -> Dict[str, Any]:
    """Convertit une Row SQLite en dictionnaire"""
    return dict(zip(row.keys(), row))


# Initialisation au chargement du module
init_db()
