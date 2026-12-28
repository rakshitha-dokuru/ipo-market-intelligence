import os
import sys

import pandas as pd
import streamlit as st

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
STREAMLIT_APP_DIR = os.path.dirname(CURRENT_DIR)
BASE_DIR = os.path.dirname(STREAMLIT_APP_DIR)

if STREAMLIT_APP_DIR not in sys.path:
    sys.path.append(STREAMLIT_APP_DIR)

from dashboard.engines.explainability_engine import ExplainabilityEngine


def render_shap_summary(feature_dataframe):

    st.markdown(
        '<div class="section-title">📊 Local SHAP Explainability</div>',
        unsafe_allow_html=True
    )

    engine = ExplainabilityEngine(BASE_DIR)

    fig = engine.feature_chart(feature_dataframe)

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    positive = engine.positive_contributors(feature_dataframe)

    negative = engine.negative_contributors(feature_dataframe)

    left, right = st.columns(2)

    with left:

        st.success("### 🟢 Positive Contributors")

        if len(positive):

            st.dataframe(

                positive[
                    [
                        "Feature",
                        "Value",
                        "SHAP"
                    ]
                ],

                hide_index=True,

                use_container_width=True

            )

        else:

            st.info("No positive contributors.")

    with right:

        st.error("### 🔴 Negative Contributors")

        if len(negative):

            st.dataframe(

                negative[
                    [
                        "Feature",
                        "Value",
                        "SHAP"
                    ]
                ],

                hide_index=True,

                use_container_width=True

            )

        else:

            st.info("No negative contributors.")