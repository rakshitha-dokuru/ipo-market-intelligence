import os
import sys
import pandas as pd
import streamlit as st
from dashboard.market_analytics import render_market_analytics
from dashboard.advanced_analytics import render_advanced_analytics
from dashboard.ai_insights import render_ai_insights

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

from config import PROCESSED_DATA

from dashboard.style import load_css
from dashboard.header import render_header
from dashboard.footer import render_footer

from dashboard.utils import load_dynamic_ici

from dashboard.executive_cards import render_executive_cards
from dashboard.gauges import render_gauges

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="IPOVision AI",
    page_icon="📈",
    layout="wide"
)

load_css()

# =====================================================
# LOAD DATA
# =====================================================

@st.cache_data
def load_dataset():

    df = pd.read_csv(PROCESSED_DATA)

    if "GMP_Proxy" not in df.columns:

        df["GMP_Proxy"] = (
            df["CMP(NSE)"] -
            df["Offer Price"]
        )

    return df


try:

    df = load_dataset()

except Exception as e:

    st.error(e)

    st.stop()

# =====================================================
# LOAD DYNAMIC ICI
# =====================================================

ici_score = load_dynamic_ici(BASE_DIR)

# =====================================================
# DASHBOARD
# =====================================================

render_header()

render_executive_cards(
    df,
    ici_score
)

st.divider()

render_gauges(
    df,
    ici_score
)

st.divider()

# =====================================================
# MARKET ANALYTICS
# =====================================================

render_market_analytics(df)

st.divider()

# =====================================================
# ADVANCED ANALYTICS
# =====================================================

render_advanced_analytics(df)

st.divider()

# =====================================================
# AI INSIGHTS
# =====================================================

render_ai_insights(
    df,
    ici_score
)

st.divider()

# =====================================================
# LATEST IPO RECORDS
# =====================================================

st.subheader("📋 Latest IPO Records")

latest = df.sort_values(
    "Date",
    ascending=False
).head(15)

st.dataframe(
    latest,
    use_container_width=True,
    hide_index=True
)

st.divider()

render_footer()