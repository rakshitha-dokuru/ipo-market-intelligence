import streamlit as st


def render_model_information():

    st.markdown(
        '<div class="section-title">🤖 Model Information</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        st.metric(
            "Model",
            "Hybrid RF"
        )

        st.metric(
            "Trees",
            "300"
        )

    with c2:

        st.metric(
            "Prediction",
            "Regression"
        )

        st.metric(
            "Features",
            "8"
        )

    with c3:

        st.metric(
            "Explainability",
            "TreeSHAP"
        )

        st.metric(
            "Scaler",
            "StandardScaler"
        )

    with c4:

        st.metric(
            "Dynamic ICI",
            "Enabled"
        )

        st.metric(
            "Version",
            "v2.0"
        )

    st.divider()

    st.markdown(
        """
### 📘 Model Overview

The prediction system uses a **Hybrid Random Forest Regressor**
trained on historical IPO data.

The model estimates the expected **IPO Listing Gain (%)**
using subscription statistics, pricing information,
Dynamic Investor Confidence Index (ICI),
and Grey Market Premium (GMP).

Model predictions are interpreted using
**SHAP (TreeExplainer)** to provide transparent,
feature-level explanations for every prediction.
"""
    )