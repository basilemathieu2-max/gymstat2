# app.py - Page d'accueil et login
import streamlit as st
st.set_page_config(
    page_title="GymStat",
    page_icon="💪",
    layout="centered",
    initial_sidebar_state="auto",
)

st.markdown("""
<style>
    .block-container {
        padding-top: 1rem !important;
        padding-bottom: 2rem !important;
        padding-left: 0.5rem !important;
        padding-right: 0.5rem !important;
        max-width: 100% !important;
    }
    h1 { font-size: 1.6rem !important; }
    h2 { font-size: 1.3rem !important; }
    h3 { font-size: 1.1rem !important; }

    .stButton > button,
    .stDownloadButton > button,
    .stFormSubmitButton > button {
        width: 100% !important;
        min-height: 3rem !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
        border-radius: 10px !important;
    }
    .stSelectbox div[data-baseweb="select"],
    .stMultiSelect div[data-baseweb="select"],
    .stNumberInput input,
    .stTextInput input,
    .stTextArea textarea {
        font-size: 1rem !important;
        min-height: 2.75rem !important;
    }
    .stRadio label, .stCheckbox label {
        font-size: 1rem !important;
        padding: 0.35rem 0 !important;
    }
    [data-testid="column"] { padding: 0 0.25rem !important; }
    .stDataFrame, .stTable { overflow-x: auto !important; }
    .stAlert { padding: 0.6rem 0.8rem !important; font-size: 0.95rem !important; }
    footer { visibility: hidden; }
    #MainMenu { visibility: hidden; }

    /* Mobile : réduire encore */
    @media (max-width: 640px) {
        .block-container {
            padding-left: 0.25rem !important;
            padding-right: 0.25rem !important;
        }
        h1 { font-size: 1.4rem !important; }
        .stButton > button { min-height: 3.25rem !important; }
    }
</style>
""", unsafe_allow_html=True)
import datetime
from utils import *

st.set_page_config(page_title="GymStat", layout="centered")
# Cacher la sidebar si l'utilisateur n'est pas connecté
if not st.session_state.get('logged_in', False):
    st.markdown("""
    <style>
        [data-testid="stSidebar"],
        [data-testid="stSidebarCollapsedControl"],
        [data-testid="collapsedControl"] {
            display: none !important;
        }
    </style>
    """, unsafe_allow_html=True)

# --- INITIALISATION SESSION ---
if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False
if 'username' not in st.session_state:
    st.session_state['username'] = ""

# --- LOGIN ---
if not st.session_state['logged_in']:
    st.markdown('<div style="text-align:center; padding:2rem 0;"><h1>GymStat</h1><p><em>Ton coach fitness personnel</em></p></div>', unsafe_allow_html=True)    
    users = load_json(USERS_FILE)
    tab1, tab2 = st.tabs(["🔑 Connexion", "✨ Créer un compte"])
    
    with tab1:
        u = st.text_input("Nom d'utilisateur", key="login_u")
        p = st.text_input("Mot de passe", type="password", key="login_p")
        if st.button("Se connecter", key="btn_login"):
            if not u or not p:
                st.warning("Remplis tous les champs.")
            elif u in users and verify_password(p, users[u]):
                st.session_state['logged_in'] = True
                st.session_state['username'] = u
                st.rerun()
            else:
                st.error("Identifiants incorrects.")
    
    with tab2:
        new_u = st.text_input("Nouveau nom", key="new_u")
        new_p = st.text_input("Nouveau mot de passe", type="password", key="new_p")
        if st.button("Créer le compte", key="btn_create"):
            if not new_u or not new_p:
                st.warning("Remplis tous les champs.")
            elif new_u in users:
                st.error("Cet utilisateur existe déjà.")
            else:
                users[new_u] = hash_password(new_p)
                save_json(USERS_FILE, users)
                st.session_state['logged_in'] = True
                st.session_state['username'] = new_u
                st.rerun()

# --- ACCUEIL (si connecté) ---
else:
    st.title(f"🏠 Bienvenue, {st.session_state['username']}")
    
    all_data = load_json(DATA_FILE)
    user_data = all_data.get(st.session_state['username'], {})
    objectifs = user_data.get('objectifs')
    
    if objectifs:
        st.write("### 🎯 Tes objectifs")
        col1, col2 = st.columns(2)
        col1.metric("🔥 Calories", f"{objectifs['calories']} kcal")
        col2.metric("💪 Protéines", f"{objectifs['proteines']} g")
        col1.metric("🍞 Glucides", f"{objectifs['glucides']} g")
        col2.metric("🥑 Lipides", f"{objectifs['lipides']} g")
    else:
        st.warning("⚠️ Tu n'as pas encore défini d'objectifs.")
        st.info("👉 Va dans **Calculateur** (menu de gauche) pour calculer tes macros.")
    
    st.divider()
    st.write("### 📊 Accès rapide")
    st.info("Utilise le menu latéral (à gauche) pour accéder à toutes les fonctionnalités : Nutrition, Entraînement, Sommeil, Progrès, Programmes.")
    
    if st.button("🚪 Déconnexion"):
        st.session_state['logged_in'] = False
        st.session_state['username'] = ""
        st.rerun()