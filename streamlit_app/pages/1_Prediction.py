import os
import sys
import streamlit as st

# =====================================================
# PATHS
# =====================================================

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
STREAMLIT_APP_DIR = os.path.dirname(CURRENT_DIR)
BASE_DIR = os.path.dirname(STREAMLIT_APP_DIR)

if STREAMLIT_APP_DIR not in sys.path:
    sys.path.append(STREAMLIT_APP_DIR)

# =====================================================
# IMPORTS
# =====================================================

from dashboard.utils import load_dynamic_ici

from prediction.prediction_style import load_prediction_css

from prediction.prediction_header import render_prediction_header

from prediction.prediction_form import render_prediction_form

from prediction.prediction_cards import render_prediction_cards

from prediction.prediction_summary import render_prediction_summary

from prediction.feature_importance import render_feature_importance

from prediction.prediction_report import render_prediction_report

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(

    page_title="Prediction Center",

    page_icon="🤖",

    layout="wide"

)

# =====================================================
# LOAD STYLE
# =====================================================

load_prediction_css()

# =====================================================
# LOAD DYNAMIC ICI
# =====================================================

ici = load_dynamic_ici(BASE_DIR)

# =====================================================
# HEADER
# =====================================================

render_prediction_header(ici)

# =====================================================
# FORM
# =====================================================

result = render_prediction_form()

# =====================================================
# RESULTS
# =====================================================

if result is not None:

    render_prediction_cards(result)

    render_prediction_summary(result)

    render_feature_importance(result)

    render_prediction_report(result)