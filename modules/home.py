# modules/home.py
import streamlit as st

def render_home():
    st.markdown("""
        <h1 class="hero-title">
             Your <span class="gradient-text">Career.</span> Our <span class="gradient-text">AI.</span> Limitless Possibilities.
        </h1>
        <p class="hero-subtitle">
            CareerMentor AI is your all-in-one platform to learn, practice, improve, 
            and achieve your dream career with the power of AI.
        </p>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.subheader("What would you like to do today?")

    # Row 1: Guidance & Resume Features
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="icon-container">💬</div>
            <h3>Ask AI Anything</h3>
            <p>Get career guidance, interview strategies, and suggestions instantly.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Start AI Assistant", key="start_ai"):
            st.session_state.current_page = "AI Career Assistant"
            st.rerun()

    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="icon-container">📄</div>
            <h3>Analyze Resume</h3>
            <p>Get detailed feedback and formatting suggestions for your resume.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Upload Resume", key="upload_resume"):
            st.session_state.current_page = "Resume Analyzer"
            st.rerun()

    with col3:
        st.markdown("""
        <div class="feature-card">
            <div class="icon-container">🎯</div>
            <h3>Check ATS Score</h3>
            <p>Compare your resume against job descriptions to optimize match rate.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Check Score", key="check_ats"):
            st.session_state.current_page = "ATS Score Checker"
            st.rerun()

    # Row 2: Interview Simulators
    col4, col5, col6 = st.columns(3)

    with col4:
        st.markdown("""
        <div class="feature-card">
            <div class="icon-container">🎤</div>
            <h3>Mock Interview</h3>
            <p>Practice HR and behavioral interview questions with real-time feedback.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Start Interview", key="start_mock"):
            st.session_state.current_page = "Mock Interview"
            st.rerun()

    with col5:
        st.markdown("""
        <div class="feature-card">
            <div class="icon-container">💻</div>
            <h3>Coding Interview</h3>
            <p>Solve data structures & algorithms problems with AI evaluation.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Solve Code", key="solve_code"):
            st.session_state.current_page = "Coding Interview"
            st.rerun()

    with col6:
        st.markdown("""
        <div class="feature-card">
            <div class="icon-container">🧠</div>
            <h3>Technical Interview</h3>
            <p>Test your core technical knowledge in CS subjects and system design.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Practice Technical", key="practice_tech"):
            st.session_state.current_page = "Technical Interview"
            st.rerun()

    st.markdown("---")
    st.subheader("💡 AI Tip of the Day")
    st.markdown("> **STAR Method:** When answering behavioral interview questions, structure your response as **Situation, Task, Action, and Result**. Spend 60% of your time explaining your specific Actions!")