import os
import sys
import streamlit as st
import pandas as pd

# =====================================================
# PATHS
# =====================================================

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
STREAMLIT_APP_DIR = os.path.dirname(CURRENT_DIR)

if STREAMLIT_APP_DIR not in sys.path:
    sys.path.append(STREAMLIT_APP_DIR)

# =====================================================
# IMPORT MODULES
# =====================================================

from explainable_ai.explainability_style import load_explainability_css
from explainable_ai.explainability_header import render_explainability_header
from explainable_ai.model_information import render_model_information
from explainable_ai.shap_summary import render_shap_summary
from explainable_ai.feature_ranking import render_feature_ranking
from explainable_ai.ai_interpretation import render_ai_interpretation
from explainable_ai.shap_waterfall import render_shap_waterfall
# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Explainable AI Center",
    page_icon="🧠",
    layout="wide"
)

# =====================================================
# LOAD CSS
# =====================================================

load_explainability_css()

# =====================================================
# HEADER
# =====================================================

render_explainability_header()

# =====================================================
# CHECK SESSION
# =====================================================

if "prediction_result" not in st.session_state:

    st.warning("""
## No Prediction Available

Please generate an IPO prediction first.

Prediction Center

↓

Predict Listing Gain

↓

Return to this page.

The Explainable AI Center automatically explains
your most recent prediction.
""")

    st.stop()

# =====================================================
# LOAD PREDICTION
# =====================================================

result = st.session_state["prediction_result"]

feature_df = pd.DataFrame([

    result["features"]

])

# =====================================================
# MODEL INFO
# =====================================================

render_model_information()

# =====================================================
# SHAP SUMMARY
# =====================================================

render_shap_summary(feature_df)

# =====================================================
# FEATURE RANKING
# =====================================================

importance_df = render_feature_ranking(feature_df)

render_ai_interpretation(
    result,
    importance_df
)

render_shap_waterfall(
    feature_df,
    result["prediction"]
)

# =====================================================
# SAVE FOR OTHER MODULES
# =====================================================

top_features = []

try:
    top_features = importance_df.head(3)["Feature"].tolist()
except Exception:
    top_features = []

st.session_state["explainability"] = {

    "feature_ranking": importance_df,

    "top_features": top_features,

    "prediction": result["prediction"],

    "confidence": result["confidence"]

}

# =====================================================
# FOOTER
# =====================================================

st.success(
    "✅ Explainability generated successfully using TreeSHAP."
)