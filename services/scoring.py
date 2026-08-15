"""
Shared helper for tracking real performance scores across interview modules
(Mock Interview, Coding Interview, Technical Interview) so the Dashboard can
show an actual radar chart of the user's session history instead of static
demo numbers.
"""
import re
import streamlit as st

SESSION_KEY = "performance_scores"

CATEGORIES = [
    "Problem Solving",
    "Communication",
    "Technical Knowledge",
    "System Design",
    "Behavioral",
]


def _ensure_state():
    if SESSION_KEY not in st.session_state:
        st.session_state[SESSION_KEY] = {cat: [] for cat in CATEGORIES}


def extract_score(feedback_text: str):
    """
    Pulls a 'Score: X/10' style rating out of AI-generated feedback text.
    Returns a float 0-10, or None if no score pattern was found.
    """
    if not feedback_text:
        return None
    match = re.search(r"score\s*[:\-]?\s*(\d+(?:\.\d+)?)\s*/\s*10", feedback_text, re.IGNORECASE)
    if not match:
        return None
    try:
        value = float(match.group(1))
        return max(0.0, min(10.0, value))
    except ValueError:
        return None


def record_score(categories, feedback_text: str):
    """
    Extracts a score from feedback_text and appends it to every category
    listed in `categories` (a list of strings from CATEGORIES).
    Returns the extracted score (or None if none was found).
    """
    _ensure_state()
    score = extract_score(feedback_text)
    if score is None:
        return None
    for cat in categories:
        if cat in st.session_state[SESSION_KEY]:
            st.session_state[SESSION_KEY][cat].append(score)
    return score


def get_average_scores():
    """
    Returns {category: average_score_out_of_100_or_None}.
    None means the user hasn't attempted anything in that category yet.
    """
    _ensure_state()
    averages = {}
    for cat, values in st.session_state[SESSION_KEY].items():
        if values:
            avg_out_of_10 = sum(values) / len(values)
            averages[cat] = round(avg_out_of_10 * 10, 1)  # scale to 0-100 for the chart
        else:
            averages[cat] = None
    return averages


def has_any_scores():
    _ensure_state()
    return any(len(v) > 0 for v in st.session_state[SESSION_KEY].values())