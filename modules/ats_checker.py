import re
import streamlit as st
from services.gemini_service import call_gemini
from services.activity import record_ats_score, log_activity


def _extract_ats_score(text: str):
    match = re.search(r"ats\s*score\s*[:\-]?\s*(\d+(?:\.\d+)?)\s*(?:/\s*100|%)?", text, re.IGNORECASE)
    if not match:
        return None
    try:
        return max(0.0, min(100.0, float(match.group(1))))
    except ValueError:
        return None


def render_ats_checker():
    st.title("📊 ATS Keyword Matcher & Score Checker")
    col_a, col_b = st.columns(2)

    with col_a:
        resume_text = st.text_area("Paste Resume Text", height=200)
    with col_b:
        jd_text = st.text_area("Paste Job Description (JD)", height=200)

    if st.button("Calculate ATS Match", type="primary"):
        if resume_text and jd_text:
            with st.spinner("Calculating ATS score and extracting keyword gaps..."):
                prompt = (
                    f"Compare Resume:\n{resume_text}\n\nAgainst JD:\n{jd_text}\n\n"
                    "Provide: 1. ATS Score percentage out of 100. 2. Missing Technical Keywords. "
                    "3. Soft Skills Gap. State the score on its own line in exactly this format: "
                    "'ATS Score: X/100'."
                )
                res = call_gemini(prompt)

                score = _extract_ats_score(res)
                if score is not None:
                    record_ats_score(score)
                log_activity("ATS score checked", f"{score:.0f}/100" if score is not None else "")

                st.markdown("### 🎯 ATS Match Analysis")
                st.write(res)
        else:
            st.warning("Please fill in both fields.")