import os
import sys
import streamlit as st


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

from recommendation.recommendation_style import load_recommendation_css
from recommendation.recommendation_header import render_recommendation_header
from recommendation.recommendation_score import (
    calculate_investment_score,
    render_score_card
)
from recommendation.recommendation_cards import (
    render_recommendation_cards
)
from recommendation.risk_analysis import (
    render_risk_analysis
)
from recommendation.portfolio_strategy import (
    render_portfolio_strategy
)
from recommendation.recommendation_score import (
    get_recommendation,
    get_grade
)

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(

    page_title="Recommendation Center",

    page_icon="💼",

    layout="wide"

)



# =====================================================
# LOAD CSS
# =====================================================

load_recommendation_css()

# =====================================================
# HEADER
# =====================================================

dynamic_ici = 0.0

if "prediction_result" in st.session_state:

    dynamic_ici = st.session_state["prediction_result"]["ici"]

render_recommendation_header(dynamic_ici)

# =====================================================
# CHECK PREDICTION
# =====================================================

if "prediction_result" not in st.session_state:

    st.warning("""

## No Prediction Available

Please visit the **Prediction Center**
and generate a prediction first.

The Recommendation Center automatically
uses your latest prediction.

""")

    st.stop()

# =====================================================
# LOAD RESULT
# =====================================================

result = st.session_state["prediction_result"]

# =====================================================
# SCORE
# =====================================================

score = calculate_investment_score(

    result["prediction"],

    result["confidence"],

    result["ici"],

    result["gmp"]

)

# =====================================================
# SAVE FOR OTHER MODULES
# =====================================================

recommendation = get_recommendation(score)
grade = get_grade(score)

st.session_state["recommendation"] = recommendation
st.session_state["investment_grade"] = grade
st.session_state["investment_score"] = score

# =====================================================
# SCORE CARD
# =====================================================

render_score_card(score)

st.divider()

# =====================================================
# EXECUTIVE RECOMMENDATION
# =====================================================

render_recommendation_cards(

    result,

    score

)

# =====================================================
# RISK ANALYSIS
# =====================================================

render_risk_analysis(

    result,

    score

)

# =====================================================
# PORTFOLIO STRATEGY
# =====================================================

render_portfolio_strategy(

    result,

    score

)

# =====================================================
# SUCCESS
# =====================================================

st.success(
    "✅ Recommendation generated successfully using the IPOVision AI Decision Engine."
)