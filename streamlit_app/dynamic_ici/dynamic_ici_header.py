import streamlit as st
from datetime import datetime


def render_dynamic_ici_header(current_ici):

    st.title("📈 IPOVision AI - Dynamic ICI Center")

    st.caption(
        "AI-Powered Investor Confidence Index & Market Sentiment Analytics"
    )

    st.divider()

    current_time = datetime.now().strftime(
        "%d %b %Y | %I:%M %p"
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.success(
            "🟢 Dynamic ICI Engine Online"
        )

    with col2:

        st.info(
            current_time
        )

    with col3:

        st.metric(
            "Current Dynamic ICI",
            f"{current_ici:.2f}"
        )

    with col4:

        if current_ici >= 75:

            status = "🟢 Very Bullish"

        elif current_ici >= 60:

            status = "🟢 Bullish"

        elif current_ici >= 50:

            status = "🟡 Neutral"

        elif current_ici >= 35:

            status = "🟠 Bearish"

        else:

            status = "🔴 Very Bearish"

        st.success(status)

    st.divider()