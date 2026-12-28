import os
import sys
import streamlit as st

# =====================================================
# PATH SETUP
# =====================================================

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
STREAMLIT_APP_DIR = os.path.dirname(CURRENT_DIR)

if STREAMLIT_APP_DIR not in sys.path:
    sys.path.append(STREAMLIT_APP_DIR)

# =====================================================
# IMPORT MODULES
# =====================================================

from report_center.report_style import load_report_css
from report_center.report_header import render_report_header
from report_center.report_engine import ReportEngine
from report_center.executive_report import render_executive_report
from report_center.report_download import ReportDownload

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Report Center",
    page_icon="📄",
    layout="wide"
)

# =====================================================
# LOAD CSS
# =====================================================

load_report_css()

# =====================================================
# CHECK PREDICTION
# =====================================================

if "prediction_result" not in st.session_state:

    st.warning("""
# No Prediction Available

Please visit the **Prediction Center** first.

Generate an IPO prediction before creating reports.
""")

    st.stop()

# =====================================================
# BUILD REPORT
# =====================================================

engine = ReportEngine()

report = engine.build_report(st.session_state)

# =====================================================
# HEADER
# =====================================================

render_report_header(report)

# =====================================================
# EXECUTIVE REPORT
# =====================================================

render_executive_report(report)

# =====================================================
# PREDICTION DETAILS
# =====================================================

st.markdown(
    '<div class="section-title">📊 Prediction Summary</div>',
    unsafe_allow_html=True
)

c1, c2, c3, c4 = st.columns(4)

with c1:

    st.metric(
        "Prediction",
        f"{report['prediction']:.2f}%"
    )

with c2:

    st.metric(
        "Confidence",
        f"{report['confidence']:.2f}%"
    )

with c3:

    st.metric(
        "Dynamic ICI",
        f"{report['ici']:.2f}"
    )

with c4:

    st.metric(
        "Current GMP",
        f"{report['gmp']:.2f}"
    )

st.divider()

# =====================================================
# INPUT FEATURES
# =====================================================

st.markdown(
    '<div class="section-title">🧠 Prediction Features</div>',
    unsafe_allow_html=True
)

feature_rows = []

for feature, value in report["features"].items():

    feature_rows.append({

        "Feature": feature,

        "Value": value

    })

st.dataframe(
    feature_rows,
    use_container_width=True,
    hide_index=True
)

st.divider()

# =====================================================
# DOWNLOAD CENTER
# =====================================================

download = ReportDownload()

download.render(report)

# =====================================================
# FOOTER
# =====================================================

st.success(
    "✅ IPOVision AI Professional Report generated successfully."
)