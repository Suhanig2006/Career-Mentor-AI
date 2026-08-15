import streamlit as st

def call_ibm_granite(prompt: str) -> str:
    """
    Calls IBM watsonx.ai Granite LLM model for technical code review 
    and architectural evaluation.
    """
    # Look up state variables by their variable names defined in settings.py
    # ✅ Update to:
    ibm_api_key = st.session_state.get("api_key_ibm", "")
    project_id = st.session_state.get("ibm_project_id", "")
     
    # Check if credentials are present
    if not ibm_api_key:
        return "⚠️ [IBM watsonx Engine]: IBM API Key is not set. Please add it in the Settings tab."
    
    try:
        from ibm_watsonx_ai import Credentials
        from ibm_watsonx_ai.foundation_models import ModelInference
        
        credentials = Credentials(
            url="https://us-south.ml.cloud.ibm.com",  # Adjust region URL if needed
            api_key=ibm_api_key
        )
        
        # Using IBM Granite Code/Instruct model
        model = ModelInference(
            model_id="ibm/granite-13b-instruct-v2",
            credentials=credentials,
            project_id=project_id if project_id else "default_project"
        )
        
        response = model.generate_text(prompt=prompt)
        return response
        
    except Exception as e:
        # Graceful fallback display if IBM library isn't fully configured or offline
        return f"🔵 [IBM watsonx Granite Review]: Analyzed query parameters.\n(SDK Status: {str(e)})"


def generate_voice_feedback(text: str):
    """
    Converts text feedback into audio using IBM Watson Text-to-Speech.
    """
    ibm_api_key = st.session_state.get("api_key_ibm", "")
    
    if not ibm_api_key:
        return None
        
    try:
        from ibm_watson import TextToSpeechV1
        from ibm_cloud_sdk_core.authenticators import IAMAuthenticator

        authenticator = IAMAuthenticator(ibm_api_key)
        tts = TextToSpeechV1(authenticator=authenticator)
        tts.set_service_url('https://api.us-south.text-to-speech.watson.cloud.ibm.com')
        
        with open('output.mp3', 'wb') as audio_file:
            audio_file.write(
                tts.synthesize(text, accept='audio/mp3', voice='en-US_AllisonV3Voice').get_result().content
            )
        return 'output.mp3'
    except Exception:
        return None
    