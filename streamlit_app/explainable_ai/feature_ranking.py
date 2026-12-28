import os
import sys
import streamlit as st

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
STREAMLIT_APP_DIR = os.path.dirname(CURRENT_DIR)
BASE_DIR = os.path.dirname(STREAMLIT_APP_DIR)

if STREAMLIT_APP_DIR not in sys.path:
    sys.path.append(STREAMLIT_APP_DIR)

from dashboard.engines.explainability_engine import ExplainabilityEngine


def render_feature_ranking(feature_dataframe):

    st.markdown(
        '<div class="section-title">🏆 SHAP Feature Ranking</div>',
        unsafe_allow_html=True
    )

    engine = ExplainabilityEngine(BASE_DIR)

    # Full dataframe from engine
    ranking = engine.feature_importance(feature_dataframe)

    ranking["Rank"] = range(1, len(ranking) + 1)

    # -----------------------------------------------------
    # Impact Level
    # -----------------------------------------------------

    def impact(score):

        if score >= 0.40:
            return "🟥 High"

        elif score >= 0.15:
            return "🟨 Medium"

        return "🟩 Low"

    ranking["Impact"] = ranking["SHAP"].apply(impact)

    # -----------------------------------------------------
    # DISPLAY COPY
    # -----------------------------------------------------

    display_df = ranking[
        [
            "Rank",
            "Feature",
            "Value",
            "SHAP",
            "Direction",
            "Impact",
        ]
    ]

    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True,
    )

    st.divider()

    st.subheader("⭐ Top 3 Most Influential Features")

    cols = st.columns(3)

    top3 = ranking.head(3)

    for col, (_, row) in zip(cols, top3.iterrows()):

        with col:

            st.metric(
                row["Feature"],
                f"{row['SHAP']:.4f}",
                row["Direction"],
            )

    # IMPORTANT:
    # Return the FULL dataframe
    # (contains Raw_SHAP)

    return ranking