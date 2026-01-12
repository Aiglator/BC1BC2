"""
Script pour retirer tous les émoticons des fichiers Python
"""
import re
import os
from pathlib import Path

# Mapping des émoticons à retirer
EMOJI_REPLACEMENTS = {
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
    '': '',
}

def remove_emojis_from_file(filepath):
    """Retire les émojis d'un fichier"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        original_content = content

        # Remplacer chaque émoji
        for emoji, replacement in EMOJI_REPLACEMENTS.items():
            content = content.replace(emoji, replacement)

        # Si le contenu a changé, sauvegarder
        if content != original_content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"OK {filepath}")
            return True
        return False

    except Exception as e:
        print(f"ERREUR {filepath}: {e}")
        return False

def main():
    """Fonction principale"""
    base_dir = Path(__file__).parent

    # Fichiers Python à traiter
    python_files = []

    # Fichiers racine
    for file in base_dir.glob("*.py"):
        python_files.append(file)

    # Fichiers dans pages/
    pages_dir = base_dir / "pages"
    if pages_dir.exists():
        for file in pages_dir.glob("*.py"):
            python_files.append(file)

    print(f"Traitement de {len(python_files)} fichiers...")
    print("-" * 50)

    modified_count = 0
    for filepath in python_files:
        if remove_emojis_from_file(filepath):
            modified_count += 1

    print("-" * 50)
    print(f"\nTerminé ! {modified_count} fichiers modifiés.")

if __name__ == "__main__":
    main()
