import os
import sys
import streamlit as st

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
STREAMLIT_APP_DIR = os.path.dirname(CURRENT_DIR)

if STREAMLIT_APP_DIR not in sys.path:
    sys.path.append(STREAMLIT_APP_DIR)

BASE_DIR = os.path.dirname(STREAMLIT_APP_DIR)

from model_performance.model_performance_style import load_model_performance_css
from model_performance.model_performance_header import render_model_performance_header
from model_performance.model_performance_engine import ModelPerformanceEngine
from model_performance.performance_cards import render_performance_cards
from model_performance.scatter_plot import render_scatter_plot
from model_performance.residual_analysis import render_residual_analysis
from model_performance.feature_importance import render_feature_importance
from model_performance.model_stability import render_model_stability
from model_performance.ai_model_report import render_ai_model_report

st.set_page_config(
    page_title="Model Performance",
    page_icon="📈",
    layout="wide"
)

load_model_performance_css()

engine = ModelPerformanceEngine(BASE_DIR)

summary = engine.executive_summary()

# =====================================================
# SAVE FOR OTHER MODULES
# =====================================================

st.session_state["model_metrics"] = summary

try:

    metrics = summary["metrics"]

except Exception:

    metrics = {}

st.session_state["model_summary"] = {

    "mae": metrics.get("MAE", 0),

    "rmse": metrics.get("RMSE", 0),

    "r2": metrics.get("R2", 0),

    "samples": metrics.get("Samples", 0),

    "features": metrics.get("Features", 0)

}

try:

    importance = summary["importance"]

    st.session_state["feature_importance"] = importance

except Exception:

    pass

# =====================================================
# RENDER PAGE
# =====================================================

render_model_performance_header(summary)

render_performance_cards(summary)

render_scatter_plot(summary)

render_residual_analysis(summary)

render_feature_importance(summary)

render_model_stability(summary)

render_ai_model_report(summary)
st.success(
    "✅ Model Performance analysis completed successfully."
)