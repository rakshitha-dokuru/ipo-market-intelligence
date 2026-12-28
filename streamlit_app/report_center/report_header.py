import streamlit as st
from datetime import datetime


def render_report_header(report_data):

    current_time = datetime.now().strftime("%d %B %Y | %I:%M %p")

    prediction = report_data.get("prediction", 0.0)
    confidence = report_data.get("confidence", 0.0)
    ici = report_data.get("ici", 50.0)
    recommendation = report_data.get("recommendation", "N/A")

    # =====================================================
    # HEADER
    # =====================================================

    st.markdown(
    f"""
    <div class="report-header">
    <h1>📄 IPOVision AI – Professional Report Center</h1>
    <h4>Comprehensive AI-Based IPO Investment Analysis & Export Center</h4>
    </div>
    """,
    unsafe_allow_html=True
    )

    # =====================================================
    # STATUS CARDS
    # =====================================================

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        st.success("🤖 AI Engine Ready")

    with c2:

        st.info(current_time)

    with c3:

        st.metric(
            "Dynamic ICI",
            f"{ici:.2f}"
        )

    with c4:

        st.metric(
            "Confidence",
            f"{confidence:.1f}%"
        )

    st.divider()

    # =====================================================
    # EXECUTIVE SNAPSHOT
    # =====================================================

    st.markdown(
        '<div class="section-title">📋 Executive Snapshot</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3 = st.columns(3)

    with c1:

        st.metric(
            "Expected Listing Gain",
            f"{prediction:.2f}%"
        )

    with c2:

        st.metric(
            "Investment Recommendation",
            recommendation
        )

    with c3:

        status = "Ready"

        if recommendation == "BUY":
            status = "Excellent"

        elif recommendation == "WATCH":
            status = "Monitor"

        elif recommendation == "AVOID":
            status = "High Risk"

        st.metric(
            "Report Status",
            status
        )

    st.divider()