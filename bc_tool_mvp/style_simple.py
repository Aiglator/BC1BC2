"""
Style dark simple et professionnel
"""
import streamlit as st

def apply_simple_dark_style():
    """Applique un style dark simple et sobre"""
    st.markdown("""
    <style>
    /* Variables de couleurs sobres */
    :root {
        --bg-primary: #1a1a1a;
        --bg-secondary: #2d2d2d;
        --bg-tertiary: #3d3d3d;
        --text-primary: #ffffff;
        --text-secondary: #b0b0b0;
        --border-color: #404040;
        --accent-blue: #4a9eff;
        --accent-green: #4caf50;
        --accent-orange: #ff9800;
        --accent-red: #f44336;
    }

    /* Background principal */
    .main {
        background-color: var(--bg-primary);
        color: var(--text-primary);
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: var(--bg-secondary);
    }

    /* Headers */
    h1, h2, h3, h4, h5, h6 {
        color: var(--text-primary);
        font-weight: 600;
    }

    /* Boutons */
    .stButton > button {
        background-color: var(--bg-tertiary);
        color: var(--text-primary);
        border: 1px solid var(--border-color);
        border-radius: 4px;
        padding: 0.5rem 1rem;
        transition: all 0.2s ease;
    }

    .stButton > button:hover {
        background-color: var(--bg-secondary);
        border-color: var(--accent-blue);
    }

    .stButton > button[kind="primary"] {
        background-color: var(--accent-blue);
        border-color: var(--accent-blue);
        color: white;
    }

    .stButton > button[kind="primary"]:hover {
        background-color: #3a8eef;
    }

    /* Inputs */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea,
    .stSelectbox > div > div > select,
    .stDateInput > div > div > input {
        background-color: var(--bg-tertiary);
        color: var(--text-primary);
        border: 1px solid var(--border-color);
        border-radius: 4px;
    }

    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: var(--accent-blue);
        box-shadow: 0 0 0 1px var(--accent-blue);
    }

    /* Tableaux */
    .stDataFrame {
        background-color: var(--bg-secondary);
    }

    /* Containers */
    .element-container {
        background-color: transparent;
    }

    /* Expanders */
    .streamlit-expanderHeader {
        background-color: var(--bg-secondary);
        border: 1px solid var(--border-color);
        border-radius: 4px;
    }

    .streamlit-expanderHeader:hover {
        border-color: var(--accent-blue);
    }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: var(--bg-secondary);
        padding: 8px;
        border-radius: 4px;
    }

    .stTabs [data-baseweb="tab"] {
        background-color: var(--bg-tertiary);
        border-radius: 4px;
        padding: 8px 16px;
        border: 1px solid var(--border-color);
    }

    .stTabs [aria-selected="true"] {
        background-color: var(--accent-blue);
        border-color: var(--accent-blue);
    }

    /* Metrics */
    [data-testid="stMetricValue"] {
        color: var(--text-primary);
    }

    /* Alertes */
    .stAlert {
        background-color: var(--bg-secondary);
        border: 1px solid var(--border-color);
        border-radius: 4px;
    }

    /* Dividers */
    hr {
        border-color: var(--border-color);
    }

    /* Scrollbar */
    ::-webkit-scrollbar {
        width: 10px;
        height: 10px;
    }

    ::-webkit-scrollbar-track {
        background: var(--bg-primary);
    }

    ::-webkit-scrollbar-thumb {
        background: var(--bg-tertiary);
        border-radius: 5px;
    }

    ::-webkit-scrollbar-thumb:hover {
        background: var(--accent-blue);
    }

    /* Badges de rôle */
    .role-badge {
        display: inline-block;
        padding: 4px 8px;
        border-radius: 4px;
        font-size: 0.85em;
        font-weight: 500;
        margin-left: 8px;
    }

    .role-owner {
        background-color: var(--accent-red);
        color: white;
    }

    .role-editor {
        background-color: var(--accent-orange);
        color: white;
    }

    .role-viewer {
        background-color: var(--accent-green);
        color: white;
    }

    /* Cards */
    .project-card {
        background-color: var(--bg-secondary);
        border: 1px solid var(--border-color);
        border-radius: 4px;
        padding: 16px;
        margin-bottom: 16px;
    }

    .member-card {
        background-color: var(--bg-tertiary);
        border: 1px solid var(--border-color);
        border-radius: 4px;
        padding: 12px;
        margin-bottom: 8px;
    }

    /* Tables */
    table {
        color: var(--text-primary);
    }

    thead tr th {
        background-color: var(--bg-tertiary) !important;
        color: var(--text-primary) !important;
    }

    tbody tr {
        background-color: var(--bg-secondary) !important;
    }

    tbody tr:hover {
        background-color: var(--bg-tertiary) !important;
    }
    </style>
    """, unsafe_allow_html=True)
