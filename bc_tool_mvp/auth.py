"""
Module d'authentification
Gère l'inscription, la connexion et les sessions utilisateurs
"""
import bcrypt
from typing import Optional, Dict, Any
from db import execute_query, execute_update, row_to_dict


def hash_password(password: str) -> str:
    """Hash un mot de passe avec bcrypt"""
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed.decode('utf-8')


def verify_password(password: str, password_hash: str) -> bool:
    """Vérifie un mot de passe contre son hash"""
    return bcrypt.checkpw(password.encode('utf-8'), password_hash.encode('utf-8'))


def create_user(email: str, password: str) -> Optional[int]:
    """
    Crée un nouvel utilisateur
    Retourne l'ID de l'utilisateur ou None si l'email existe déjà
    """
    # Vérifier si l'email existe déjà
    existing = execute_query("SELECT id FROM users WHERE email = ?", (email,))
    if existing:
        return None

    # Créer l'utilisateur
    password_hash = hash_password(password)
    user_id = execute_update(
        "INSERT INTO users (email, password_hash) VALUES (?, ?)",
        (email, password_hash)
    )
    return user_id


def authenticate_user(email: str, password: str) -> Optional[Dict[str, Any]]:
    """
    Authentifie un utilisateur
    Retourne les infos utilisateur ou None si échec
    """
    results = execute_query(
        "SELECT id, email, password_hash, first_name, last_name FROM users WHERE email = ?",
        (email,)
    )

    if not results:
        return None

    user_row = results[0]
    user = row_to_dict(user_row)

    if not verify_password(password, user['password_hash']):
        return None

    # Ne pas retourner le hash du mot de passe
    del user['password_hash']
    return user


def get_user_by_id(user_id: int) -> Optional[Dict[str, Any]]:
    """Récupère un utilisateur par son ID"""
    results = execute_query(
        "SELECT id, email, first_name, last_name, created_at FROM users WHERE id = ?",
        (user_id,)
    )

    if not results:
        return None

    return row_to_dict(results[0])
