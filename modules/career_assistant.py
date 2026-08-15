import streamlit as st
from services.gemini_service import call_gemini

def render_career_assistant():
    st.title("🤖 AI Career Assistant")
    st.caption("Powered by Google Gemini 1.5 & IBM watsonx")
    
    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])
            
    user_query = st.chat_input("Ask anything about interview prep, career choices, or job strategies...")
    if user_query:
        st.session_state.chat_history.append({"role": "user", "content": user_query})
        with st.chat_message("user"):
            st.write(user_query)
            
        with st.chat_message("assistant"):
            prompt = f"You are CareerMentor AI, an expert career coach. Answer this query concisely: {user_query}"
            response = call_gemini(prompt)
            st.write(response)
            st.session_state.chat_history.append({"role": "assistant", "content": response})