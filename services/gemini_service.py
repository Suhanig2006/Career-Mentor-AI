import streamlit as st
from google import genai

# gemini-1.5-flash has been fully retired by Google (all Gemini 1.0/1.5 models
# now return 404 Not Found). Google has since also locked the entire Gemini 2.x
# family behind "existing usage only" for new API keys, so new keys must use a
# Gemini 3.x model. gemini-3.5-flash-lite is stable, fast, and works for new keys.
MODEL_NAME = "gemini-3.5-flash-lite"


def call_gemini(prompt: str, model_name: str = MODEL_NAME) -> str:
    """
    Calls the Google Gemini API with the given prompt using the current
    google-genai SDK. (The old google-generativeai package used here before
    was deprecated by Google in 2025 and gemini-1.5-flash was shut down.)
    """
    api_key = st.session_state.get("api_key_gemini", "")

    if not api_key:
        return "⚠️ [Google Gemini Engine]: Google API Key is not set. Please add it in the Settings tab."

    try:
        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model=model_name,
            contents=prompt,
        )

        if response and response.text:
            return response.text
        else:
            return "⚠️ [Google Gemini Engine]: No response content generated."

    except Exception as e:
        return f"❌ Google Gemini API Error: {str(e)}"