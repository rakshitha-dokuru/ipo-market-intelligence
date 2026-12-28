import streamlit as st


def render_prediction_cards(result):

    if result is None:
        return

    prediction = result["prediction"]
    confidence = result["confidence"]

    # ==========================================
    # RECOMMENDATION
    # ==========================================

    if prediction >= 20:
        recommendation = "🟢 BUY"
        risk = "🟢 LOW"

    elif prediction >= 10:
        recommendation = "🟡 WATCH"
        risk = "🟡 MEDIUM"

    else:
        recommendation = "🔴 AVOID"
        risk = "🔴 HIGH"

    st.markdown(
        '<div class="section-title">🎯 AI Prediction Results</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        st.metric(
            "📈 Predicted Listing Gain",
            f"{prediction:.2f}%"
        )

    with c2:

        st.metric(
            "🤖 Model Confidence",
            f"{confidence}%"
        )

    with c3:

        st.metric(
            "💡 Recommendation",
            recommendation
        )

    with c4:

        st.metric(
            "⚠️ Risk Level",
            risk
        )

    st.divider()

    # ==========================================
    # EXECUTIVE INSIGHT
    # ==========================================

    if prediction >= 20:

        st.success(
            """
### 🟢 Strong IPO Opportunity

The Hybrid Random Forest model predicts a **strong listing gain**.

Institutional participation and market indicators suggest
a favorable IPO outlook.
"""
        )

    elif prediction >= 10:

        st.info(
            """
### 🟡 Moderate IPO Opportunity

The model predicts a **moderate listing gain**.

The IPO appears fundamentally healthy, but investors
should continue monitoring subscription momentum
and current GMP.
"""
        )

    else:

        st.warning(
            """
### 🔴 High-Risk IPO

The model predicts a **low expected listing gain**.

Exercise caution before investing. Consider monitoring
future subscription updates and market sentiment.
"""
        )