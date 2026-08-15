import streamlit as st
import plotly.graph_objects as go
from services.scoring import get_average_scores, has_any_scores, CATEGORIES
from services.activity import get_metrics, get_activity_log, get_resume_insights


def render_dashboard():
    st.title("📈 Dashboard")
    st.caption("Track your progress across resumes, ATS checks, and interviews (this session).")

    # ---- Metric cards row ----
    metrics = get_metrics()
    cols = st.columns(5)
    card_specs = [
        ("📄 Resumes Analyzed", metrics["resumes_analyzed"], ""),
        ("🎯 Avg ATS Score", f'{metrics["avg_ats_score"]}/100' if metrics["avg_ats_score"] is not None else "—", ""),
        ("🎤 Mock Interviews", metrics["mock_interviews"], ""),
        ("💻 Coding Interviews", metrics["coding_interviews"], ""),
        ("🧠 Technical Interviews", metrics["technical_interviews"], ""),
    ]
    for col, (label, value, sub) in zip(cols, card_specs):
        with col:
            st.markdown(
                f"""
                <div style="background:#131A26;border:1px solid #1E293B;border-radius:12px;
                            padding:16px 14px;text-align:center;">
                    <div style="color:#94A3B8;font-size:13px;margin-bottom:6px;">{label}</div>
                    <div style="color:#F8FAFC;font-size:26px;font-weight:700;">{value}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<div style='height:24px'></div>", unsafe_allow_html=True)

    left, right = st.columns([3, 2])

    # ---- Skills Breakdown radar ----
    with left:
        st.subheader("🕸️ Skills Breakdown")

        if not has_any_scores():
            st.info(
                "No session data yet. Try **Mock Interview**, **Coding Interview**, or "
                "**Technical Interview** — each scored response plots a point here."
            )

        averages = get_average_scores()
        plot_values = [averages[cat] if averages[cat] is not None else 0 for cat in CATEGORIES]
        missing = [cat for cat in CATEGORIES if averages[cat] is None]

        fig = go.Figure()
        fig.add_trace(go.Scatterpolar(
            r=plot_values,
            theta=CATEGORIES,
            fill='toself',
            name='Your Scores',
            line_color='#6366F1',
            fillcolor='rgba(99,102,241,0.35)'
        ))
        fig.update_layout(
            polar=dict(
                bgcolor='rgba(0,0,0,0)',
                radialaxis=dict(visible=True, range=[0, 100], gridcolor='#1E293B', linecolor='#1E293B'),
                angularaxis=dict(gridcolor='#1E293B', linecolor='#1E293B'),
            ),
            showlegend=False,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#E2E8F0'),
            margin=dict(l=40, r=40, t=20, b=20),
        )
        st.plotly_chart(fig, use_container_width=True)

        if missing:
            st.caption(
                "No attempts yet in: " + ", ".join(missing) +
                ". (Technical Interview → topic 'System Design' feeds System Design; "
                "any other topic feeds Technical Knowledge.)"
            )

    # ---- Recent activity ----
    with right:
        st.subheader("🕒 Recent Activity")
        activity = get_activity_log()

        if not activity:
            st.caption("Nothing yet this session. Completed actions will show up here.")
        else:
            for item in activity:
                badge_html = (
                    f'<span style="background:#6366F1;color:#fff;font-size:12px;font-weight:600;'
                    f'padding:2px 10px;border-radius:999px;">{item["badge"]}</span>'
                    if item["badge"] else ""
                )
                st.markdown(
                    f"""
                    <div style="background:#131A26;border:1px solid #1E293B;border-radius:10px;
                                padding:12px 14px;margin-bottom:10px;display:flex;
                                justify-content:space-between;align-items:center;">
                        <div>
                            <div style="color:#F8FAFC;font-size:14px;font-weight:600;">{item["title"]}</div>
                            <div style="color:#94A3B8;font-size:12px;">{item["detail"]} · {item["time"]}</div>
                        </div>
                        <div>{badge_html}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    # ---- Resume Insights (from the most recently analyzed resume) ----
    st.markdown("<div style='height:24px'></div>", unsafe_allow_html=True)
    st.subheader("💡 Resume Insights")

    insights = get_resume_insights()
    if not insights or (not insights["strengths"] and not insights["improvements"]):
        st.info("Analyze a resume in **Resume Analyzer** to see your strengths and improvement areas here.")
    else:
        st.caption(f"From: {insights['filename']}")
        col_s, col_i = st.columns(2)

        with col_s:
            for point in insights["strengths"]:
                st.markdown(
                    f"""
                    <div style="background:#0F2A1C;border:1px solid #14532D;border-radius:10px;
                                padding:12px 14px;margin-bottom:10px;">
                        <div style="color:#4ADE80;font-size:12px;font-weight:700;letter-spacing:0.03em;">
                            ⭐ STRENGTH
                        </div>
                        <div style="color:#F8FAFC;font-size:14px;margin-top:4px;">{point}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

        with col_i:
            for point in insights["improvements"]:
                st.markdown(
                    f"""
                    <div style="background:#2A1D0F;border:1px solid #78350F;border-radius:10px;
                                padding:12px 14px;margin-bottom:10px;">
                        <div style="color:#FB923C;font-size:12px;font-weight:700;letter-spacing:0.03em;">
                            📈 IMPROVE
                        </div>
                        <div style="color:#F8FAFC;font-size:14px;margin-top:4px;">{point}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                