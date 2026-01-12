"""
Module de style DARK MODE - Design moderne et élégant
"""
import streamlit as st


def apply_dark_style():
    """Applique le thème dark mode professionnel"""
    st.markdown("""
    <style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap');

    /* Variables Dark Mode */
    :root {
        --bg-primary: #0A0E1A;
        --bg-secondary: #1A1F35;
        --bg-tertiary: #252B42;
        --bg-card: #1F2538;
        --primary: #00D9FF;
        --primary-glow: rgba(0, 217, 255, 0.3);
        --secondary: #7B2FFF;
        --accent: #FF006E;
        --success: #00F5A0;
        --warning: #FFB800;
        --danger: #FF3864;
        --text-primary: #FFFFFF;
        --text-secondary: #A8B1CE;
        --text-muted: #6B7794;
        --border: #2A3150;
        --border-bright: #3E4768;
        --shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
        --shadow-lg: 0 20px 60px rgba(0, 0, 0, 0.6);
        --glow: 0 0 20px rgba(0, 217, 255, 0.3);
    }

    /* Reset global */
    * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    }

    /* Background principal */
    .main {
        background: linear-gradient(135deg, #0A0E1A 0%, #1A1F35 100%);
        background-attachment: fixed;
    }

    /* Effet de grille cyberpunk en arrière-plan */
    .main::before {
        content: '';
        position: fixed;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background-image:
            linear-gradient(rgba(0, 217, 255, 0.03) 1px, transparent 1px),
            linear-gradient(90deg, rgba(0, 217, 255, 0.03) 1px, transparent 1px);
        background-size: 50px 50px;
        pointer-events: none;
        z-index: 0;
    }

    /* Container principal */
    .block-container {
        max-width: 1600px;
        padding: 3rem;
        background: rgba(26, 31, 53, 0.6);
        backdrop-filter: blur(10px);
        border-radius: 24px;
        border: 1px solid var(--border);
        box-shadow: var(--shadow-lg);
        position: relative;
        z-index: 1;
    }

    /* Sidebar ultra dark */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0F1525 0%, #1A1F35 100%);
        border-right: 1px solid var(--border-bright);
        box-shadow: 4px 0 24px rgba(0, 0, 0, 0.3);
    }

    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        color: var(--text-primary);
        font-weight: 500;
    }

    /* Headers avec effet néon */
    h1, h2, h3 {
        color: var(--text-primary);
        font-weight: 800;
        letter-spacing: -0.03em;
        text-shadow: 0 0 30px rgba(0, 217, 255, 0.3);
    }

    h1 {
        font-size: 3rem;
        margin-bottom: 2rem;
        background: linear-gradient(135deg, #00D9FF 0%, #7B2FFF 50%, #FF006E 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        animation: gradientShift 3s ease infinite;
        background-size: 200% 200%;
    }

    @keyframes gradientShift {
        0%, 100% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
    }

    h2 {
        font-size: 2rem;
        color: var(--primary);
        margin-bottom: 1.5rem;
    }

    h3 {
        font-size: 1.5rem;
        color: var(--text-primary);
    }

    /* Boutons avec effet néon */
    .stButton > button {
        background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%);
        color: var(--text-primary);
        border: none;
        border-radius: 12px;
        padding: 1rem 2rem;
        font-weight: 700;
        font-size: 1rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 0 4px 20px rgba(0, 217, 255, 0.3);
        position: relative;
        overflow: hidden;
    }

    .stButton > button::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.2), transparent);
        transition: left 0.5s;
    }

    .stButton > button:hover::before {
        left: 100%;
    }

    .stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 30px rgba(0, 217, 255, 0.5), var(--glow);
    }

    .stButton > button:active {
        transform: translateY(-1px);
    }

    /* Boutons secondaires */
    .stButton > button[kind="secondary"] {
        background: var(--bg-card);
        color: var(--primary);
        border: 2px solid var(--primary);
        box-shadow: 0 0 20px rgba(0, 217, 255, 0.2);
    }

    .stButton > button[kind="secondary"]:hover {
        background: rgba(0, 217, 255, 0.1);
        box-shadow: 0 0 30px rgba(0, 217, 255, 0.4);
    }

    /* Inputs futuristes */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea,
    .stSelectbox > div > div,
    .stNumberInput > div > div > input {
        background: var(--bg-card);
        border: 2px solid var(--border-bright);
        border-radius: 12px;
        padding: 1rem 1.25rem;
        color: var(--text-primary);
        font-size: 1rem;
        transition: all 0.3s ease;
    }

    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus,
    .stNumberInput > div > div > input:focus {
        border-color: var(--primary);
        box-shadow: 0 0 20px rgba(0, 217, 255, 0.3);
        background: var(--bg-secondary);
    }

    /* Labels néon */
    .stTextInput > label,
    .stTextArea > label,
    .stSelectbox > label,
    .stNumberInput > label {
        color: var(--primary);
        font-weight: 700;
        font-size: 0.9rem;
        text-transform: uppercase;
        letter-spacing: 0.1em;
        margin-bottom: 0.75rem;
    }

    /* Formulaires */
    .stForm {
        background: var(--bg-card);
        padding: 2.5rem;
        border-radius: 20px;
        border: 2px solid var(--border-bright);
        box-shadow: var(--shadow);
        position: relative;
    }

    .stForm::before {
        content: '';
        position: absolute;
        top: -2px;
        left: -2px;
        right: -2px;
        bottom: -2px;
        background: linear-gradient(135deg, var(--primary), var(--secondary), var(--accent));
        border-radius: 20px;
        z-index: -1;
        opacity: 0;
        transition: opacity 0.3s;
    }

    .stForm:hover::before {
        opacity: 0.3;
    }

    /* Expanders cyberpunk */
    .streamlit-expanderHeader {
        background: var(--bg-card);
        border: 2px solid var(--border-bright);
        border-radius: 12px;
        padding: 1.25rem 1.75rem;
        font-weight: 700;
        color: var(--text-primary);
        transition: all 0.3s ease;
    }

    .streamlit-expanderHeader:hover {
        border-color: var(--primary);
        background: var(--bg-secondary);
        box-shadow: 0 0 20px rgba(0, 217, 255, 0.2);
    }

    .streamlit-expanderContent {
        background: var(--bg-secondary);
        border: 2px solid var(--border);
        border-top: none;
        border-radius: 0 0 12px 12px;
        padding: 2rem;
    }

    /* Tabs modernes */
    .stTabs [data-baseweb="tab-list"] {
        gap: 16px;
        background: transparent;
        border-bottom: 2px solid var(--border);
    }

    .stTabs [data-baseweb="tab"] {
        background: var(--bg-card);
        border: 2px solid var(--border);
        border-radius: 12px 12px 0 0;
        padding: 1rem 2rem;
        font-weight: 700;
        color: var(--text-secondary);
        transition: all 0.3s ease;
    }

    .stTabs [data-baseweb="tab"]:hover {
        background: var(--bg-secondary);
        border-color: var(--primary);
        color: var(--text-primary);
    }

    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, var(--primary), var(--secondary));
        border-color: var(--primary);
        color: var(--text-primary) !important;
        box-shadow: var(--glow);
    }

    /* Métriques avec glow */
    [data-testid="stMetricValue"] {
        font-size: 2.5rem;
        font-weight: 800;
        color: var(--text-primary);
        text-shadow: 0 0 20px rgba(0, 217, 255, 0.5);
    }

    [data-testid="stMetricLabel"] {
        font-size: 0.875rem;
        font-weight: 700;
        color: var(--text-secondary);
        text-transform: uppercase;
        letter-spacing: 0.1em;
    }

    /* Alertes néon */
    .stAlert {
        border-radius: 16px;
        border: none;
        padding: 1.5rem 2rem;
        border-left: 4px solid;
        box-shadow: var(--shadow);
        backdrop-filter: blur(10px);
    }

    .stSuccess {
        background: rgba(0, 245, 160, 0.1);
        border-left-color: var(--success);
        color: var(--success);
        box-shadow: 0 0 30px rgba(0, 245, 160, 0.2);
    }

    .stInfo {
        background: rgba(0, 217, 255, 0.1);
        border-left-color: var(--primary);
        color: var(--primary);
        box-shadow: 0 0 30px rgba(0, 217, 255, 0.2);
    }

    .stWarning {
        background: rgba(255, 184, 0, 0.1);
        border-left-color: var(--warning);
        color: var(--warning);
        box-shadow: 0 0 30px rgba(255, 184, 0, 0.2);
    }

    .stError {
        background: rgba(255, 56, 100, 0.1);
        border-left-color: var(--danger);
        color: var(--danger);
        box-shadow: 0 0 30px rgba(255, 56, 100, 0.2);
    }

    /* Tableaux futuristes */
    .dataframe {
        border: none !important;
        border-radius: 16px;
        overflow: hidden;
        box-shadow: var(--shadow);
        backdrop-filter: blur(10px);
    }

    .dataframe thead tr th {
        background: linear-gradient(135deg, var(--primary), var(--secondary)) !important;
        color: var(--text-primary) !important;
        font-weight: 700 !important;
        padding: 1.25rem !important;
        border: none !important;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }

    .dataframe tbody tr {
        background: var(--bg-card) !important;
        transition: all 0.2s ease;
    }

    .dataframe tbody tr:hover {
        background: var(--bg-secondary) !important;
        box-shadow: 0 0 20px rgba(0, 217, 255, 0.1);
    }

    .dataframe tbody tr td {
        padding: 1rem 1.25rem !important;
        border-bottom: 1px solid var(--border) !important;
        color: var(--text-primary) !important;
    }

    /* Dividers néon */
    hr {
        margin: 3rem 0;
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent 0%, var(--primary) 50%, transparent 100%);
        box-shadow: 0 0 10px rgba(0, 217, 255, 0.5);
    }

    /* Animations */
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    .element-container {
        animation: fadeInUp 0.5s ease;
    }

    /* Badges lumineux */
    .badge {
        display: inline-flex;
        align-items: center;
        padding: 8px 16px;
        border-radius: 24px;
        font-size: 0.875rem;
        font-weight: 700;
        margin: 0 6px;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }

    .badge-owner {
        background: linear-gradient(135deg, #FF3864 0%, #FF006E 100%);
        color: white;
        box-shadow: 0 0 20px rgba(255, 56, 100, 0.5);
    }

    .badge-editor {
        background: linear-gradient(135deg, #FFB800 0%, #FF8A00 100%);
        color: white;
        box-shadow: 0 0 20px rgba(255, 184, 0, 0.5);
    }

    .badge-viewer {
        background: linear-gradient(135deg, #00F5A0 0%, #00D9C0 100%);
        color: #0A0E1A;
        box-shadow: 0 0 20px rgba(0, 245, 160, 0.5);
    }

    /* Scrollbar cyberpunk */
    ::-webkit-scrollbar {
        width: 12px;
        height: 12px;
    }

    ::-webkit-scrollbar-track {
        background: var(--bg-primary);
    }

    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, var(--primary) 0%, var(--secondary) 100%);
        border-radius: 10px;
        border: 2px solid var(--bg-primary);
    }

    ::-webkit-scrollbar-thumb:hover {
        box-shadow: var(--glow);
    }

    /* Spinner */
    .stSpinner > div {
        border-top-color: var(--primary) !important;
    }

    /* Links */
    .stMarkdown a {
        color: var(--primary);
        text-decoration: none;
        border-bottom: 2px solid transparent;
        transition: all 0.2s;
    }

    .stMarkdown a:hover {
        border-bottom-color: var(--primary);
        text-shadow: var(--glow);
    }

    /* Code blocks */
    code {
        background: var(--bg-card);
        padding: 0.3rem 0.6rem;
        border-radius: 6px;
        font-size: 0.9em;
        font-family: 'JetBrains Mono', monospace;
        color: var(--primary);
        border: 1px solid var(--border);
    }

    pre {
        background: var(--bg-card);
        padding: 2rem;
        border-radius: 16px;
        border: 2px solid var(--border-bright);
        overflow-x: auto;
        box-shadow: var(--shadow);
    }

    /* Particules d'arrière-plan */
    .main::after {
        content: '';
        position: fixed;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background-image: radial-gradient(circle, rgba(0, 217, 255, 0.1) 1px, transparent 1px);
        background-size: 100px 100px;
        pointer-events: none;
        z-index: 0;
        animation: particleFloat 20s linear infinite;
    }

    @keyframes particleFloat {
        from { background-position: 0 0; }
        to { background-position: 100px 100px; }
    }

    /* Responsive */
    @media (max-width: 768px) {
        .block-container {
            padding: 1.5rem;
        }

        h1 {
            font-size: 2rem;
        }
    }
    </style>
    """, unsafe_allow_html=True)
