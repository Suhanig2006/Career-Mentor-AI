import streamlit as st

def render_settings():
    st.title("⚙️ System Settings & API Credentials")
    
    st.session_state.user_name = st.text_input("Your Name", value=st.session_state.user_name)
    
    st.markdown("---")
    st.subheader("🔑 API Key Configuration")
    
    st.session_state.api_key_gemini = st.text_input(
        "Google Gemini API Key", 
        value=st.session_state.api_key_gemini, 
        type="password"
    )
    
    st.session_state.api_key_ibm = st.text_input(
        "IBM Cloud / watsonx API Key", 
        value=st.session_state.api_key_ibm, 
        type="password"
    )
    
    st.session_state.ibm_project_id = st.text_input(
        "IBM watsonx Project ID", 
        value=st.session_state.get("ibm_project_id", ""), 
        type="password"
    )
    
    if st.button("Save Settings", type="primary"):
        st.success("Settings saved successfully!")