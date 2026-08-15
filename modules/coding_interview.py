# modules/coding_interview.py
import streamlit as st
from services.gemini_service import call_gemini
from services.scoring import record_score
from services.activity import bump_metric, log_activity

def render_coding_interview():
    st.title("💻 Coding Interview Simulator")
    
    # Use session state to persist the current problem and analysis
    if "current_coding_problem" not in st.session_state:
        st.session_state.current_coding_problem = None
        st.session_state.coding_analysis = None
        st.session_state.user_code = ""

    # Problem level selector
    level = st.selectbox("Select Difficulty:", ["Easy", "Medium", "Hard"], index=1)
    topic = st.selectbox("Select Topic:", ["Arrays & Hashing", "Linked Lists", "Trees", "Dynamic Programming", "Sorting"])

    # Problem generation button
    if st.button("Generate Coding Problem", type="primary"):
        st.session_state.coding_analysis = None
        st.session_state.user_code = ""
        with st.spinner(f"Generating an interactive {level} {topic} problem..."):
            prompt = f"Generate a technical coding interview problem. Difficulty: {level}. Topic: {topic}. Provide the clear problem description, example inputs and outputs, and clear constraints. Do not provide the solution or code. Keep it concise."
            problem_text = call_gemini(prompt)
            st.session_state.current_coding_problem = problem_text

    # 1. Display generated problem
    if st.session_state.current_coding_problem:
        st.markdown("---")
        st.subheader("📝 Problem Description")
        st.markdown(st.session_state.current_coding_problem)

        # 2. User input area for code
        st.markdown("---")
        st.subheader("💻 Write Your Code Here")
        user_code = st.text_area("Python or your preferred language", value=st.session_state.user_code, height=350, placeholder="Write your solution code here...")
        st.session_state.user_code = user_code

        # 3. Solution check and feedback
        if st.button("Check Solution and Get Feedback", type="primary"):
            if not st.session_state.user_code.strip():
                st.warning("Please write your code first.")
                return

            with st.spinner("Analyzing your solution code..."):
                analysis_prompt = (
                    f"Given this problem:\n\n"
                    f"{st.session_state.current_coding_problem}\n\n"
                    f"Evaluate the user's provided code:\n\n"
                    f"{st.session_state.user_code}\n\n"
                    "Analyze the code for correctness (does it solve the problem?), edge case handling, "
                    "time complexity, space complexity, and provide constructive feedback for improvement. "
                    "Do not provide the full solution code, just actionable feedback. Highlight strong knowledge. "
                    "End your response with a line in exactly this format: 'Score: X/10'."
                )
                analysis_text = call_gemini(analysis_prompt)
                score = record_score(["Problem Solving"], analysis_text)
                bump_metric("coding_interviews")
                log_activity("Coding interview completed", f"{level} · {topic}", badge=f"{score:.0f}/10" if score is not None else None)
                st.session_state.coding_analysis = analysis_text

    # 4. Display Gemini analysis
    if st.session_state.coding_analysis:
        st.markdown("---")
        st.subheader("💡 Expert AI Feedback")
        st.markdown(st.session_state.coding_analysis)
        