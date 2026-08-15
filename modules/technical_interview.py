import streamlit as st
from services.gemini_service import call_gemini
from services.scoring import record_score
from services.activity import bump_metric, log_activity

def render_technical_interview():
    st.title("🧠 Technical Domain Deep Dive")
    topic = st.selectbox("Choose Technical Domain", ["Data Structures & Algorithms", "DBMS & SQL", "Operating Systems", "Computer Networks", "System Design"])
    
    if st.button("Ask Technical Question"):
        t_question = call_gemini(f"Ask 1 technical interview question on {topic} for a 3rd year CS student.")
        st.session_state.tech_q = t_question
        
    if "tech_q" in st.session_state:
        st.success(f"**Question:** {st.session_state.tech_q}")
        user_ans = st.text_area("Your Explanation:", height=150)
        if st.button("Evaluate Explanation"):
            eval_res = call_gemini(
                f"Technical Question: {st.session_state.tech_q}\nStudent Answer: {user_ans}\n"
                "Provide correctness rating (1-10) and detailed explanation. "
                "End your response with a line in exactly this format: 'Score: X/10'."
            )
            category = "System Design" if topic == "System Design" else "Technical Knowledge"
            score = record_score([category], eval_res)
            bump_metric("technical_interviews")
            log_activity("Technical interview completed", topic, badge=f"{score:.0f}/10" if score is not None else None)
            st.write(eval_res)