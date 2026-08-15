import re
import streamlit as st
from pypdf import PdfReader
from services.gemini_service import call_gemini
from services.activity import bump_metric, log_activity, record_resume_insights


def extract_resume_text(uploaded_file) -> str:
    """Extract plain text from an uploaded PDF or TXT resume file."""
    if uploaded_file.type == "application/pdf" or uploaded_file.name.lower().endswith(".pdf"):
        reader = PdfReader(uploaded_file)
        pages_text = [page.extract_text() or "" for page in reader.pages]
        return "\n".join(pages_text).strip()
    else:
        # TXT (or anything else) - decode as plain text
        return uploaded_file.read().decode("utf-8", errors="ignore").strip()


def _parse_bullets(section_text: str) -> list:
    bullets = []
    for line in section_text.strip().split("\n"):
        line = line.strip()
        line = re.sub(r"^[-*•]\s*", "", line)
        line = re.sub(r"^\d+[\.\)]\s*", "", line)
        if line:
            bullets.append(line)
    return bullets


def _parse_insights(analysis_text: str):
    """Pulls bullet lists out from under '## Strengths' and '## Areas to Improve' headers."""
    strengths_match = re.search(
        r"##\s*Strengths\s*\n(.*?)(?=\n##|\Z)", analysis_text, re.IGNORECASE | re.DOTALL
    )
    improve_match = re.search(
        r"##\s*Areas to Improve\s*\n(.*?)(?=\n##|\Z)", analysis_text, re.IGNORECASE | re.DOTALL
    )
    strengths = _parse_bullets(strengths_match.group(1)) if strengths_match else []
    improvements = _parse_bullets(improve_match.group(1)) if improve_match else []
    return strengths, improvements


def render_resume_analyzer():
    st.title("📄 Resume Analyzer & Improver")
    uploaded_file = st.file_uploader("Upload your Resume (PDF / TXT)", type=["pdf", "txt"])

    if uploaded_file and st.button("Analyze Resume", type="primary"):
        with st.spinner("AI is parsing and evaluating your resume..."):
            resume_text = extract_resume_text(uploaded_file)

            if not resume_text:
                st.error(
                    "Couldn't extract any text from that file. If it's a scanned/image-based "
                    "PDF, try exporting it as a text-based PDF, or paste it as a .txt file instead."
                )
                return

            prompt = (
                "Analyze this candidate resume. Respond using exactly these markdown headers, "
                "each followed by a bulleted list (use '-' bullets):\n\n"
                "## Strengths\n(3 bullet points)\n\n"
                "## Areas to Improve\n(3 bullet points)\n\n"
                "## Rewrite Suggestions\n(5 bullet points)\n\n"
                f"Resume:\n{resume_text}"
            )
            analysis = call_gemini(prompt)

            strengths, improvements = _parse_insights(analysis)
            if strengths or improvements:
                record_resume_insights(uploaded_file.name, strengths, improvements)

            bump_metric("resumes_analyzed")
            log_activity("Resume analyzed", uploaded_file.name)

            st.markdown("### 📊 Evaluation Report")
            st.write(analysis)

            with st.expander("📄 View extracted resume text"):
                st.text(resume_text)

                