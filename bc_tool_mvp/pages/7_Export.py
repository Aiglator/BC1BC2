"""
Page Export/Import JSON
Export complet du projet + Import pour restaurer ou créer un projet
"""
import streamlit as st
from projects import get_project_full_data, import_project_from_json
import json

st.set_page_config(page_title="Export/Import", page_icon="", layout="wide")

# Vérifier authentification
if 'user' not in st.session_state or st.session_state.user is None:
    st.error(" Vous devez être connecté")
    st.stop()

st.title(" Export / Import de Projet")

# Tabs
tab1, tab2 = st.tabs([" Export JSON", " Import JSON"])

with tab1:
    st.header("Exporter le projet actif en JSON")

    if not st.session_state.active_project_id:
        st.warning(" Aucun projet actif. Sélectionnez un projet d'abord.")
    else:
        project_id = st.session_state.active_project_id

        # Récupérer toutes les données du projet
        full_data = get_project_full_data(project_id)

        if not full_data:
            st.error(" Erreur lors de la récupération des données")
        else:
            st.success(f" Projet : **{full_data['project']['name']}**")

            # Afficher un aperçu
            with st.expander(" Aperçu des données à exporter"):
                st.json(full_data)

            # Générer le JSON
            json_str = json.dumps(full_data, indent=2, ensure_ascii=False)

            # Bouton de téléchargement
            st.download_button(
                label=" Télécharger le JSON",
                data=json_str,
                file_name=f"project_{full_data['project']['name'].replace(' ', '_')}.json",
                mime="application/json",
                type="primary",
                use_container_width=True
            )

            st.info(" Ce fichier contient toutes les données du projet : QQOQCCP, PESTEL, SWOT, Risques")

with tab2:
    st.header("Importer un projet depuis JSON")

    st.markdown("""
    **Fonctionnement :**
    - Uploadez un fichier JSON exporté précédemment
    - Un nouveau projet sera créé avec toutes les données
    - Le projet importé sera automatiquement activé
    """)

    uploaded_file = st.file_uploader("Sélectionnez un fichier JSON", type=['json'])

    if uploaded_file is not None:
        try:
            # Lire le fichier JSON
            json_data = json.load(uploaded_file)

            # Afficher un aperçu
            with st.expander(" Aperçu des données à importer"):
                st.json(json_data)

            # Bouton d'import
            if st.button(" Importer le projet", type="primary", use_container_width=True):
                with st.spinner(" Import en cours..."):
                    try:
                        user_id = st.session_state.user['id']
                        new_project_id = import_project_from_json(user_id, json_data)

                        st.success(f" Projet importé avec succès !")
                        st.balloons()

                        # Activer le projet importé
                        st.session_state.active_project_id = new_project_id

                        st.info(" Redirection vers le projet...")
                        st.switch_page("pages/2_Projects.py")

                    except Exception as e:
                        st.error(f" Erreur lors de l'import : {str(e)}")

        except json.JSONDecodeError:
            st.error(" Fichier JSON invalide")
        except Exception as e:
            st.error(f" Erreur : {str(e)}")

st.divider()

st.markdown("""
### 📖 Cas d'usage

**Export :**
- Sauvegarder un projet complet
- Partager un projet avec un collaborateur
- Archiver un projet terminé

**Import :**
- Restaurer un projet sauvegardé
- Dupliquer un projet existant
- Importer un template de projet
""")
