import os
import sys
import streamlit as st

# ==========================================================
# PATHS
# ==========================================================

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
STREAMLIT_APP_DIR = os.path.dirname(CURRENT_DIR)

if STREAMLIT_APP_DIR not in sys.path:
    sys.path.append(STREAMLIT_APP_DIR)

BASE_DIR = os.path.dirname(STREAMLIT_APP_DIR)

# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(

    page_title="Dynamic ICI Center",

    page_icon="📈",

    layout="wide"

)

# ==========================================================
# IMPORTS
# ==========================================================

from dynamic_ici.dynamic_ici_style import (
    load_dynamic_ici_css
)

from dynamic_ici.dynamic_ici_header import (
    render_dynamic_ici_header
)

from dynamic_ici.executive_cards import (
    render_executive_cards
)

from dynamic_ici.ici_engine import (
    DynamicICIEngine
)

from dynamic_ici.ici_gauge import (
    render_ici_gauge
)

from dynamic_ici.ici_components import (
    render_ici_components
)

from dynamic_ici.ici_trend import (
    render_ici_trend
)

from dynamic_ici.ici_interpretation import (
    render_ici_interpretation
)

# ==========================================================
# LOAD CSS
# ==========================================================

load_dynamic_ici_css()

# ==========================================================
# LOAD ENGINE
# ==========================================================

engine = DynamicICIEngine(BASE_DIR)

summary = engine.executive_summary()

# ==========================================================
# SAVE FOR OTHER MODULES
# ==========================================================

st.session_state["dynamic_ici"] = summary["ICI"]

st.session_state["dynamic_ici_summary"] = summary

# ==========================================================
# HEADER
# ==========================================================

render_dynamic_ici_header(

    summary["ICI"]

)

# ==========================================================
# EXECUTIVE CARDS
# ==========================================================

render_executive_cards(

    summary

)

# ==========================================================
# GAUGE
# ==========================================================

render_ici_gauge(

    summary

)

# ==========================================================
# COMPONENT ANALYSIS
# ==========================================================

render_ici_components(

    engine

)

# ==========================================================
# TREND ANALYSIS
# ==========================================================

render_ici_trend(

    summary

)

# ==========================================================
# AI INTERPRETATION
# ==========================================================

render_ici_interpretation(

    summary

)

# ==========================================================
# FOOTER
# ==========================================================

st.success(

    "✅ Dynamic Investor Confidence analysis generated successfully using the IPOVision AI Analytics Engine."

)