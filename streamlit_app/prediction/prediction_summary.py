import streamlit as st


def render_prediction_summary(result):

    if result is None:
        return

    prediction = result["prediction"]
    confidence = result["confidence"]
    ici = result["ici"]
    gmp = result["gmp"]

    # =====================================================
    # RECOMMENDATION
    # =====================================================

    if prediction >= 20:
        recommendation = "BUY"
        market_view = "Bullish"
        outlook = "Strong"

    elif prediction >= 10:
        recommendation = "WATCH"
        market_view = "Neutral"
        outlook = "Moderate"

    else:
        recommendation = "AVOID"
        market_view = "Bearish"
        outlook = "Weak"

    st.markdown(
        '<div class="section-title">🧠 AI Executive Summary</div>',
        unsafe_allow_html=True
    )

    st.info(
        f"""
### AI Generated Analysis

The Hybrid Random Forest model predicts an estimated **listing gain of {prediction:.2f}%**.

Current **Dynamic Investor Confidence Index** is **{ici:.2f}**, indicating a **{market_view.lower()} market sentiment**.

The current **Grey Market Premium (GMP)** is **{gmp:.2f}**, which supports the prediction.

The model reports an estimated **confidence of {confidence}%**.

### Final Recommendation

**{recommendation}**

### Overall Outlook

**{outlook} IPO Opportunity**
"""
    )

    st.divider()

    st.subheader("📌 Key AI Observations")

    observations = [

        f"✔ Predicted Listing Gain : {prediction:.2f}%",

        f"✔ Dynamic ICI : {ici:.2f}",

        f"✔ Current GMP : {gmp:.2f}",

        f"✔ Model Confidence : {confidence}%",

        "✔ Institutional subscriptions remain one of the strongest predictive indicators.",

        "✔ Dynamic ICI is automatically integrated into the prediction pipeline.",

        "✔ Prediction generated using the Hybrid Random Forest model."

    ]

    for obs in observations:
        st.markdown(obs)