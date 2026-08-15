import streamlit as st
from services.gemini_service import call_gemini
from services.scoring import record_score
from services.activity import bump_metric, log_activity

def render_mock_interview():
    st.title("🎤 Behavioral Mock Interview (STAR Method)")
    role = st.selectbox("Select Target Job Role", ["Software Engineer", "Data Analyst", "AI/ML Engineer", "Product Manager"])
    
    if st.button("Generate Interview Question", type="primary"):
        question = call_gemini(f"Generate 1 high-impact behavioral interview question for a {role} position.")
        st.session_state.current_b_q = question
        
    if "current_b_q" in st.session_state:
        st.info(f"**Question:** {st.session_state.current_b_q}")
        ans = st.text_area("Your Response (STAR Format)", height=150)
        if st.button("Submit Answer for Evaluation"):
            feedback = call_gemini(
                f"Question: {st.session_state.current_b_q}\nCandidate Answer: {ans}\n"
                "Rate out of 10 and give STAR feedback. "
                "End your response with a line in exactly this format: 'Score: X/10'."
            )
            score = record_score(["Behavioral", "Communication"], feedback)
            bump_metric("mock_interviews")
            log_activity("Mock interview completed", role, badge=f"{score:.0f}/10" if score is not None else None)
            st.markdown("### 📝 AI Feedback Scorecard")
            st.write(feedback)