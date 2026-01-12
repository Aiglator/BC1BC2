"""
Module de style et design personnalisé
Améliore l'apparence de l'interface Streamlit
"""
import streamlit as st


def apply_custom_style():
    """Applique le style personnalisé à l'application"""
    st.markdown("""
    <style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    /* Reset et base */
    * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    }

    /* Couleurs principales */
    :root {
        --primary: #4CAF50;
        --primary-dark: #388E3C;
        --secondary: #2196F3;
        --accent: #FF9800;
        --danger: #F44336;
        --success: #4CAF50;
        --warning: #FF9800;
        --info: #2196F3;
        --bg-main: #FFFFFF;
        --bg-secondary: #F5F7FA;
        --bg-tertiary: #E8EBF0;
        --text-primary: #1E293B;
        --text-secondary: #64748B;
        --border: #E2E8F0;
        --shadow-sm: 0 1px 3px rgba(0,0,0,0.08);
        --shadow-md: 0 4px 12px rgba(0,0,0,0.1);
        --shadow-lg: 0 8px 24px rgba(0,0,0,0.12);
    }

    /* Page principale */
    .main {
        background: var(--bg-secondary);
        padding: 2rem 1rem;
    }

    .block-container {
        max-width: 1400px;
        padding: 2rem 3rem;
        background: var(--bg-main);
        border-radius: 16px;
        box-shadow: var(--shadow-md);
    }

    /* Sidebar moderne */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #F8FAFC 0%, #FFFFFF 100%);
        border-right: 1px solid var(--border);
    }

    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        color: var(--text-primary);
        font-weight: 500;
    }

    /* Headers */
    h1, h2, h3 {
        color: var(--text-primary);
        font-weight: 700;
        letter-spacing: -0.02em;
    }

    h1 {
        font-size: 2.5rem;
        margin-bottom: 1.5rem;
        background: linear-gradient(135deg, #4CAF50 0%, #2196F3 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }

    /* Boutons améliorés */
    .stButton > button {
        background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        font-size: 0.95rem;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: var(--shadow-sm);
    }

    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: var(--shadow-md);
        background: linear-gradient(135deg, var(--primary-dark) 0%, var(--primary) 100%);
    }

    .stButton > button:active {
        transform: translateY(0);
    }

    /* Boutons secondaires */
    .stButton > button[kind="secondary"] {
        background: white;
        color: var(--text-primary);
        border: 2px solid var(--border);
    }

    .stButton > button[kind="secondary"]:hover {
        background: var(--bg-secondary);
        border-color: var(--primary);
    }

    /* Inputs et formulaires */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea,
    .stSelectbox > div > div {
        border-radius: 10px;
        border: 2px solid var(--border);
        padding: 0.75rem 1rem;
        font-size: 0.95rem;
        transition: all 0.2s ease;
        background: white;
    }

    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: var(--primary);
        box-shadow: 0 0 0 3px rgba(76, 175, 80, 0.1);
    }

    /* Labels */
    .stTextInput > label,
    .stTextArea > label,
    .stSelectbox > label {
        color: var(--text-primary);
        font-weight: 600;
        font-size: 0.9rem;
        margin-bottom: 0.5rem;
    }

    /* Formulaires */
    .stForm {
        background: var(--bg-secondary);
        padding: 2rem;
        border-radius: 16px;
        border: 1px solid var(--border);
        box-shadow: var(--shadow-sm);
    }

    /* Expanders (accordéons) */
    .streamlit-expanderHeader {
        background: white;
        border: 2px solid var(--border);
        border-radius: 12px;
        padding: 1rem 1.5rem;
        font-weight: 600;
        color: var(--text-primary);
        transition: all 0.2s ease;
    }

    .streamlit-expanderHeader:hover {
        border-color: var(--primary);
        background: var(--bg-secondary);
    }

    .streamlit-expanderContent {
        background: white;
        border: 2px solid var(--border);
        border-top: none;
        border-radius: 0 0 12px 12px;
        padding: 1.5rem;
    }

    /* Tabs modernes */
    .stTabs [data-baseweb="tab-list"] {
        gap: 12px;
        background: transparent;
        border-bottom: 2px solid var(--border);
    }

    .stTabs [data-baseweb="tab"] {
        background: transparent;
        border: none;
        border-radius: 8px 8px 0 0;
        padding: 0.875rem 1.5rem;
        font-weight: 600;
        color: var(--text-secondary);
        transition: all 0.2s ease;
    }

    .stTabs [data-baseweb="tab"]:hover {
        background: var(--bg-secondary);
        color: var(--text-primary);
    }

    .stTabs [aria-selected="true"] {
        background: var(--primary);
        color: white !important;
    }

    /* Métriques (stat cards) */
    [data-testid="stMetricValue"] {
        font-size: 2.25rem;
        font-weight: 700;
        color: var(--text-primary);
    }

    [data-testid="stMetricLabel"] {
        font-size: 0.875rem;
        font-weight: 600;
        color: var(--text-secondary);
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }

    /* Alertes */
    .stAlert {
        border-radius: 12px;
        border: none;
        padding: 1.25rem 1.5rem;
        border-left: 4px solid;
        box-shadow: var(--shadow-sm);
    }

    /* Success */
    [data-baseweb="notification"][kind="success"],
    .stSuccess {
        background: linear-gradient(135deg, #E8F5E9 0%, #F1F8F2 100%);
        border-left-color: var(--success);
        color: #2E7D32;
    }

    /* Info */
    [data-baseweb="notification"][kind="info"],
    .stInfo {
        background: linear-gradient(135deg, #E3F2FD 0%, #F0F7FF 100%);
        border-left-color: var(--info);
        color: #1565C0;
    }

    /* Warning */
    [data-baseweb="notification"][kind="warning"],
    .stWarning {
        background: linear-gradient(135deg, #FFF3E0 0%, #FFF8F0 100%);
        border-left-color: var(--warning);
        color: #E65100;
    }

    /* Error */
    [data-baseweb="notification"][kind="error"],
    .stError {
        background: linear-gradient(135deg, #FFEBEE 0%, #FFF0F0 100%);
        border-left-color: var(--danger);
        color: #C62828;
    }

    /* Tableaux (dataframes) */
    .dataframe {
        border: none !important;
        border-radius: 12px;
        overflow: hidden;
        box-shadow: var(--shadow-sm);
    }

    .dataframe thead tr th {
        background: var(--primary) !important;
        color: white !important;
        font-weight: 600;
        padding: 1rem !important;
        border: none !important;
    }

    .dataframe tbody tr {
        transition: background 0.2s ease;
    }

    .dataframe tbody tr:hover {
        background: var(--bg-secondary) !important;
    }

    .dataframe tbody tr td {
        padding: 0.875rem 1rem !important;
        border-bottom: 1px solid var(--border) !important;
    }

    /* Dividers */
    hr {
        margin: 2.5rem 0;
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent 0%, var(--border) 50%, transparent 100%);
    }

    /* Containers */
    .element-container {
        animation: fadeInUp 0.4s ease;
    }

    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    /* Badges personnalisés */
    .badge {
        display: inline-flex;
        align-items: center;
        padding: 6px 14px;
        border-radius: 20px;
        font-size: 0.875rem;
        font-weight: 600;
        margin: 0 4px;
        box-shadow: var(--shadow-sm);
    }

    .badge-owner {
        background: linear-gradient(135deg, #F44336 0%, #D32F2F 100%);
        color: white;
    }

    .badge-editor {
        background: linear-gradient(135deg, #FF9800 0%, #F57C00 100%);
        color: white;
    }

    .badge-viewer {
        background: linear-gradient(135deg, #4CAF50 0%, #388E3C 100%);
        color: white;
    }

    /* Scrollbar personnalisée */
    ::-webkit-scrollbar {
        width: 10px;
        height: 10px;
    }

    ::-webkit-scrollbar-track {
        background: var(--bg-secondary);
    }

    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, var(--primary) 0%, var(--primary-dark) 100%);
        border-radius: 10px;
    }

    ::-webkit-scrollbar-thumb:hover {
        background: var(--primary-dark);
    }

    /* Loading spinner */
    .stSpinner > div {
        border-top-color: var(--primary) !important;
    }

    /* Markdown content */
    .stMarkdown {
        color: var(--text-primary);
        line-height: 1.7;
    }

    .stMarkdown a {
        color: var(--primary);
        text-decoration: none;
        border-bottom: 2px solid transparent;
        transition: border-color 0.2s ease;
    }

    .stMarkdown a:hover {
        border-bottom-color: var(--primary);
    }

    /* Code blocks */
    code {
        background: var(--bg-secondary);
        padding: 0.25rem 0.5rem;
        border-radius: 6px;
        font-size: 0.9em;
        color: var(--danger);
    }

    pre {
        background: var(--bg-secondary);
        padding: 1.5rem;
        border-radius: 12px;
        border: 1px solid var(--border);
        overflow-x: auto;
    }

    /* Responsive */
    @media (max-width: 768px) {
        .block-container {
            padding: 1rem;
        }

        h1 {
            font-size: 2rem;
        }
    }
    </style>
    """, unsafe_allow_html=True)


def display_role_badge(role: str) -> str:
    """Retourne un badge HTML pour un rôle"""
    role_config = {
        'owner': ('', 'Propriétaire', 'badge-owner'),
        'editor': ('', 'Éditeur', 'badge-editor'),
        'viewer': ('', 'Lecteur', 'badge-viewer')
    }

    if role in role_config:
        icon, label, css_class = role_config[role]
        return f'<span class="badge {css_class}">{icon} {label}</span>'
    return f'<span class="badge">{role}</span>'


def display_project_card(project: dict, is_owner: bool = True):
    """Affiche une carte de projet stylisée"""
    role_badge = ""
    if 'role' in project and project['role'] != 'owner':
        role_badge = display_role_badge(project['role'])

    owner_info = ""
    if 'owner_email' in project and not is_owner:
        owner_info = f"<br><small> Par {project['owner_email']}</small>"

    return f"""
    <div style="
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #4CAF50;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        margin-bottom: 1rem;
        transition: transform 0.2s;
    " onmouseover="this.style.transform='translateY(-2px)'" onmouseout="this.style.transform='translateY(0)'">
        <h3 style="margin: 0 0 0.5rem 0; color: #333;"> {project['name']}</h3>
        <p style="color: #666; margin: 0.5rem 0;">
            <strong>Client:</strong> {project.get('client', 'Non défini')} |
            <strong>Version:</strong> {project.get('version', '1.0')}
        </p>
        {role_badge}
        {owner_info}
    </div>
    """


def display_stat_card(title: str, value: str, icon: str, color: str = "#4CAF50"):
    """Affiche une carte de statistique"""
    return f"""
    <div style="
        background: linear-gradient(135deg, {color}15 0%, {color}05 100%);
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid {color};
        text-align: center;
    ">
        <div style="font-size: 2rem;">{icon}</div>
        <div style="font-size: 2.5rem; font-weight: 700; color: {color}; margin: 0.5rem 0;">{value}</div>
        <div style="color: #666; font-weight: 500;">{title}</div>
    </div>
    """
