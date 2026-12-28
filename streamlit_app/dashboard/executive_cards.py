import streamlit as st

from dashboard.utils import (
    calculate_average_gain,
    calculate_average_gmp,
    calculate_success_rate,
    get_best_ipo,
    get_worst_ipo,
    model_reliability
)


def render_executive_cards(df, ici_score):

    total_ipos = len(df)

    avg_gain = calculate_average_gain(df)

    avg_gmp = calculate_average_gmp(df)

    success_rate = calculate_success_rate(df)

    best_ipo, best_gain = get_best_ipo(df)

    worst_ipo, worst_gain = get_worst_ipo(df)

    reliability = model_reliability()

    st.subheader("📊 Executive Market Overview")

    c1, c2, c3, c4, c5 = st.columns(5)

    with c1:

        st.metric(
            "📦 Total IPOs",
            total_ipos
        )

    with c2:

        st.metric(
            "📈 Avg Listing Gain",
            f"{avg_gain}%"
        )

    with c3:

        st.metric(
            "🎯 Dynamic ICI",
            ici_score
        )

    with c4:

        st.metric(
            "✅ Success Rate",
            f"{success_rate}%"
        )

    with c5:

        st.metric(
            "💹 Avg GMP",
            avg_gmp
        )

    st.write("")

    c6, c7, c8 = st.columns(3)

    with c6:

        st.metric(
            "🏆 Best IPO",
            best_ipo,
            f"{best_gain}%"
        )

    with c7:

        st.metric(
            "📉 Lowest IPO",
            worst_ipo,
            f"{worst_gain}%"
        )

    with c8:

        st.metric(
            "🤖 Model Reliability",
            f"{reliability}%"
        )