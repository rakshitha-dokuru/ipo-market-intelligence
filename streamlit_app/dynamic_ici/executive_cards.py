import streamlit as st


def render_executive_cards(summary):

    st.markdown(
        '<div class="section-title">📊 Executive Market Summary</div>',
        unsafe_allow_html=True
    )

    ici = summary["ICI"]

    status = summary["Status"]

    confidence = summary["Confidence"]

    # ============================================
    # MARKET OUTLOOK
    # ============================================

    if ici >= 75:

        outlook = "🟢 Strong Bullish"

    elif ici >= 60:

        outlook = "🟢 Bullish"

    elif ici >= 50:

        outlook = "🟡 Neutral"

    elif ici >= 35:

        outlook = "🟠 Bearish"

    else:

        outlook = "🔴 Strong Bearish"

    # ============================================
    # KPI CARDS
    # ============================================

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        st.metric(

            "Dynamic ICI",

            f"{ici:.2f}"

        )

    with c2:

        st.metric(

            "Market Status",

            status

        )

    with c3:

        st.metric(

            "AI Confidence",

            f"{confidence}%"

        )

    with c4:

        st.metric(

            "Market Outlook",

            outlook

        )

    st.divider()

    # ============================================
    # EXECUTIVE SUMMARY
    # ============================================

    st.info(

        f"""
### Executive Summary

Current Investor Confidence Index is **{ici:.2f}**.

Market Sentiment : **{status}**

AI Confidence : **{confidence}%**

Overall Market Outlook : **{outlook}**
"""

    )