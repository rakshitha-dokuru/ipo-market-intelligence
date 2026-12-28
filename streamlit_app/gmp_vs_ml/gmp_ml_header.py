import streamlit as st
from datetime import datetime


def render_gmp_ml_header():

    st.title("📊 IPOVision AI - GMP vs ML Intelligence Center")

    st.caption(
        "Comparative Analysis of Grey Market Premium and Machine Learning Predictions"
    )

    st.divider()

    current_time = datetime.now().strftime(
        "%d %b %Y | %I:%M %p"
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.success(
            "🟢 Evaluation Engine Online"
        )

    with c2:
        st.info(
            current_time
        )

    with c3:
        st.metric(
            "Comparison",
            "ML vs GMP"
        )

    with c4:
        st.success(
            "🤖 Hybrid RF Active"
        )

    st.divider()