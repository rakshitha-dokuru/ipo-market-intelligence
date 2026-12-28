import os
import sys
import pandas as pd
import streamlit as st

# =====================================================
# PROJECT PATH
# =====================================================

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
STREAMLIT_APP_DIR = os.path.dirname(CURRENT_DIR)
BASE_DIR = os.path.dirname(STREAMLIT_APP_DIR)

if STREAMLIT_APP_DIR not in sys.path:
    sys.path.append(STREAMLIT_APP_DIR)

# =====================================================
# IMPORT EXPLAINABILITY ENGINE
# =====================================================

from dashboard.engines.explainability_engine import ExplainabilityEngine


def render_feature_importance(result):

    if result is None:
        return

    st.markdown(
        '<div class="section-title">🧠 Explainable AI - SHAP Analysis</div>',
        unsafe_allow_html=True
    )

    engine = ExplainabilityEngine(BASE_DIR)

    feature_df = pd.DataFrame([result["features"]])

    # =====================================================
    # SHAP CHART
    # =====================================================

    fig = engine.feature_chart(feature_df)

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # =====================================================
    # TOP FEATURES
    # =====================================================

    st.subheader("🏆 Top Influential Features")

    top = engine.top_features(feature_df)

    c1, c2, c3 = st.columns(3)

    for column, (_, row) in zip(
        [c1, c2, c3],
        top.iterrows()
    ):
        with column:
            st.metric(
                row["Feature"],
                f"{row['SHAP']:.4f}"
            )

    st.divider()

    # =====================================================
    # EXECUTIVE EXPLANATION
    # =====================================================

    st.subheader("📄 AI Explanation")

    st.info(
        engine.executive_summary(feature_df)
    )

    st.divider()

    # =====================================================
    # FEATURE TABLE
    # =====================================================

    st.subheader("📊 SHAP Feature Contributions")

    shap_df = engine.feature_importance(feature_df)

    shap_df = shap_df.rename(
        columns={
            "SHAP": "Contribution"
        }
    )

    st.dataframe(
        shap_df,
        use_container_width=True,
        hide_index=True
    )