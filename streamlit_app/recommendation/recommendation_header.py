import streamlit as st
from datetime import datetime


def render_recommendation_header(dynamic_ici=0.0):

    st.title("💼 IPOVision AI - Recommendation Center")

    st.caption(
        "AI-Powered Investment Recommendation & Portfolio Decision Support"
    )

    st.divider()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.success("🟢 Recommendation Engine Online")

    with col2:
        st.info(datetime.now().strftime("%d %b %Y | %I:%M %p"))

    with col3:
        st.metric("Dynamic ICI", f"{dynamic_ici:.2f}")

    with col4:
        st.success("🤖 Decision Engine Active")

    st.divider()