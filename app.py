import streamlit as st
import os

# 1. Streamlit Page Configuration
st.set_page_config(
    page_title="CareerMentor AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Load Custom CSS
def load_css(css_path):
    if os.path.exists(css_path):
        with open(css_path, "r") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css("assets/custom_styles.css")

# 3. Import Feature Modules
from config.settings import init_session_state
from modules.home import render_home
from modules.career_assistant import render_career_assistant
from modules.resume_analyzer import render_resume_analyzer
from modules.ats_checker import render_ats_checker
from modules.mock_interview import render_mock_interview
from modules.coding_interview import render_coding_interview
from modules.technical_interview import render_technical_interview
from modules.dashboard import render_dashboard
from modules.settings_tab import render_settings

# Initialize Session State Variables
init_session_state()

if "current_page" not in st.session_state:
    st.session_state.current_page = "Home"

# 4. Sidebar Rendering
# Inside app.py (Sidebar section):
with st.sidebar:
    # Render Logo with explicit width and crisp rendering
    logo_path = "assets/logo.png"
    if os.path.exists(logo_path):
        st.image(logo_path, width=230)
    else:
        st.markdown("### 🤖 **CareerMentor AI**")

    st.markdown("---")

    # Navigation Menu Buttons
    pages = {
        "🏠 Home": "Home",
        "💬 AI Career Assistant": "AI Career Assistant",
        "📄 Resume Analyzer": "Resume Analyzer",
        "🎯 ATS Score Checker": "ATS Score Checker",
        "🎤 Mock Interview": "Mock Interview",
        "💻 Coding Interview": "Coding Interview",
        "🧠 Technical Interview": "Technical Interview",
        "📊 Dashboard": "Dashboard",
        "⚙️ Settings": "Settings"
    }

    for label, page_name in pages.items():
        if st.button(label, key=f"nav_{page_name}"):
            st.session_state.current_page = page_name
            st.rerun()

# 5. Main Page Router
page_map = {
    "Home": render_home,
    "AI Career Assistant": render_career_assistant,
    "Resume Analyzer": render_resume_analyzer,
    "ATS Score Checker": render_ats_checker,
    "Mock Interview": render_mock_interview,
    "Coding Interview": render_coding_interview,
    "Technical Interview": render_technical_interview,
    "Dashboard": render_dashboard,
    "Settings": render_settings
}

# Render Active Page
current_page_func = page_map.get(st.session_state.current_page, render_home)
current_page_func()
