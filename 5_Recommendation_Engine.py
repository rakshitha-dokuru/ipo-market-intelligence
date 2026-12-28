import streamlit as st
import pandas as pd
import joblib
import os

st.title("IPO Recommendation Engine")

# =========================
# LOAD MODEL
# =========================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(__file__)
    )
)

MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "hybrid_rf_model.pkl"
)

model = joblib.load(MODEL_PATH)

# =========================
# USER INPUTS
# =========================

st.subheader("Enter IPO Details")

qib = st.number_input(
    "QIB Subscription",
    value=15.0
)

hni = st.number_input(
    "HNI Subscription",
    value=8.0
)

rii = st.number_input(
    "RII Subscription",
    value=2.0
)

total = st.number_input(
    "Total Subscription",
    value=25.0
)

issue_size = st.number_input(
    "Issue Size (Crores)",
    value=1000.0
)

offer_price = st.number_input(
    "Offer Price",
    value=300.0
)

ici = st.slider(
    "Investor Confidence Index (ICI)",
    0,
    100,
    70
)

gmp = st.number_input(
    "GMP Proxy",
    value=30.0
)

# =========================
# PREDICTION
# =========================

if st.button("Generate Recommendation"):

    sample = pd.DataFrame({
        "QIB":[qib],
        "HNI":[hni],
        "RII":[rii],
        "Total":[total],
        "Issue_Size(crores)":[issue_size],
        "Offer Price":[offer_price],
        "ICI_v2":[ici],
        "GMP_Proxy":[gmp]
    })

    prediction = model.predict(sample)[0]

    st.metric(
        "Predicted Listing Gain (%)",
        round(prediction,2)
    )

    # =====================
    # RECOMMENDATION LOGIC
    # =====================

    if prediction >= 40:

        recommendation = "STRONG BUY"
        color = "🟢"

    elif prediction >= 20:

        recommendation = "BUY"
        color = "🔵"

    elif prediction >= 5:

        recommendation = "NEUTRAL"
        color = "🟡"

    else:

        recommendation = "AVOID"
        color = "🔴"

    st.success(
        f"{color} Recommendation: {recommendation}"
    )

    st.subheader("Decision Explanation")

    st.write(
        f"""
        Predicted Listing Gain: {prediction:.2f}%

        Recommendation: {recommendation}

        Based on:
        - QIB Subscription = {qib}
        - HNI Subscription = {hni}
        - RII Subscription = {rii}
        - Total Subscription = {total}
        - ICI Score = {ici}
        - GMP Proxy = {gmp}
        """
    )

# =========================
# RECOMMENDATION GUIDE
# =========================

st.subheader("Recommendation Guide")

guide = pd.DataFrame({
    "Predicted Gain":[
        "> 40%",
        "20% - 40%",
        "5% - 20%",
        "< 5%"
    ],
    "Recommendation":[
        "Strong Buy",
        "Buy",
        "Neutral",
        "Avoid"
    ]
})

st.dataframe(guide)