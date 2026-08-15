"""
Shared helper for tracking dashboard metrics (resumes analyzed, avg ATS score,
interview counts) and a recent activity feed, for the current session.
Everything here resets when the Streamlit session ends/refreshes -- there's
no database yet, so this is session-only by design.
"""
import streamlit as st
from datetime import datetime

METRICS_KEY = "dashboard_metrics"
ACTIVITY_KEY = "activity_log"
MAX_ACTIVITY_ITEMS = 8


def _ensure_state():
    if METRICS_KEY not in st.session_state:
        st.session_state[METRICS_KEY] = {
            "resumes_analyzed": 0,
            "ats_scores": [],
            "mock_interviews": 0,
            "coding_interviews": 0,
            "technical_interviews": 0,
        }
    if ACTIVITY_KEY not in st.session_state:
        st.session_state[ACTIVITY_KEY] = []


def bump_metric(key: str, amount: int = 1):
    _ensure_state()
    st.session_state[METRICS_KEY][key] = st.session_state[METRICS_KEY].get(key, 0) + amount


def record_ats_score(score: float):
    _ensure_state()
    st.session_state[METRICS_KEY]["ats_scores"].append(score)


def log_activity(title: str, detail: str = "", badge: str = None):
    """Adds an item to the top of the recent activity feed (most recent first)."""
    _ensure_state()
    st.session_state[ACTIVITY_KEY].insert(0, {
        "time": datetime.now().strftime("%I:%M %p"),
        "title": title,
        "detail": detail,
        "badge": badge,
    })
    st.session_state[ACTIVITY_KEY] = st.session_state[ACTIVITY_KEY][:MAX_ACTIVITY_ITEMS]


def get_metrics():
    _ensure_state()
    m = st.session_state[METRICS_KEY]
    avg_ats = round(sum(m["ats_scores"]) / len(m["ats_scores"])) if m["ats_scores"] else None
    return {
        "resumes_analyzed": m["resumes_analyzed"],
        "avg_ats_score": avg_ats,
        "mock_interviews": m["mock_interviews"],
        "coding_interviews": m["coding_interviews"],
        "technical_interviews": m["technical_interviews"],
    }


def get_activity_log():
    _ensure_state()
    return st.session_state[ACTIVITY_KEY]


# ---- Latest resume insights (Strengths / Areas to Improve) for the dashboard ----
INSIGHTS_KEY = "resume_insights"


def record_resume_insights(filename: str, strengths: list, improvements: list):
    """Stores the most recent resume analysis's strengths/improvements for the dashboard."""
    st.session_state[INSIGHTS_KEY] = {
        "filename": filename,
        "strengths": strengths,
        "improvements": improvements,
    }


def get_resume_insights():
    return st.session_state.get(INSIGHTS_KEY)
