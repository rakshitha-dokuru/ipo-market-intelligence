import os
import sys
import streamlit as st

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
STREAMLIT_APP_DIR = os.path.dirname(CURRENT_DIR)

if STREAMLIT_APP_DIR not in sys.path:
    sys.path.append(STREAMLIT_APP_DIR)

BASE_DIR = os.path.dirname(STREAMLIT_APP_DIR)

from gmp_vs_ml.gmp_ml_style import load_gmp_ml_css
from gmp_vs_ml.gmp_ml_header import render_gmp_ml_header
from gmp_vs_ml.gmp_ml_engine import GMPMLEngine
from gmp_vs_ml.executive_cards import render_executive_cards
from gmp_vs_ml.comparison_chart import render_comparison_chart
from gmp_vs_ml.error_analysis import render_error_analysis
from gmp_vs_ml.performance_metrics import render_performance_metrics
from gmp_vs_ml.ai_interpretation import render_ai_interpretation

st.set_page_config(
    page_title="GMP vs ML",
    page_icon="📊",
    layout="wide"
)

load_gmp_ml_css()

render_gmp_ml_header()

engine = GMPMLEngine(BASE_DIR)

summary = engine.executive_summary()

# =====================================================
# SAVE FOR OTHER MODULES
# =====================================================

st.session_state["gmp_metrics"] = summary

try:

    metrics = summary["metrics"]

except Exception:

    metrics = {}

st.session_state["gmp_summary"] = {

    "winner": metrics.get("Winner", "Hybrid RF"),

    "ml_mae": metrics.get("ML MAE", 0),

    "gmp_mae": metrics.get("GMP MAE", 0),

    "ml_r2": metrics.get("ML R2", 0),

    "gmp_r2": metrics.get("GMP R2", 0)

}

# =====================================================
# RENDER PAGE
# =====================================================

render_executive_cards(summary)

render_comparison_chart(summary)

render_error_analysis(summary)

render_performance_metrics(summary)

render_ai_interpretation(summary)

st.success(
    "✅ GMP vs ML Intelligence analysis completed successfully."
)