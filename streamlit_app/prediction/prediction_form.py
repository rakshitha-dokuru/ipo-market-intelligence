import streamlit as st
import os
import sys

# =====================================================
# PROJECT PATH
# =====================================================

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
STREAMLIT_APP_DIR = os.path.dirname(CURRENT_DIR)
BASE_DIR = os.path.dirname(STREAMLIT_APP_DIR)

if STREAMLIT_APP_DIR not in sys.path:
    sys.path.append(STREAMLIT_APP_DIR)

# =====================================================
# IMPORT ENGINE
# =====================================================

from dashboard.engines.prediction_engine import PredictionEngine


def render_prediction_form():

    engine = PredictionEngine(BASE_DIR)

    st.markdown(
        '<div class="section-title">📝 IPO Input Parameters</div>',
        unsafe_allow_html=True
    )

    left, right = st.columns(2)

    with left:

        qib = st.number_input(
            "🏛️ QIB Subscription",
            min_value=0.0,
            value=15.0,
            step=0.1
        )

        hni = st.number_input(
            "💼 HNI Subscription",
            min_value=0.0,
            value=8.0,
            step=0.1
        )

        rii = st.number_input(
            "👥 RII Subscription",
            min_value=0.0,
            value=2.0,
            step=0.1
        )

        total = st.number_input(
            "📊 Total Subscription",
            min_value=0.0,
            value=25.0,
            step=0.1
        )

    with right:

        issue_size = st.number_input(
            "💰 Issue Size (Crores)",
            min_value=0.0,
            value=1000.0,
            step=1.0
        )

        offer_price = st.number_input(
            "🏷️ Offer Price",
            min_value=0.0,
            value=300.0,
            step=1.0
        )

        current_gmp = st.number_input(
            "📈 Current GMP",
            min_value=0.0,
            value=30.0,
            step=1.0
        )

        dynamic_ici = engine.load_dynamic_ici()

        st.metric(
            "📌 Live Dynamic ICI",
            f"{dynamic_ici:.2f}"
        )

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("🎯 Predict Listing Gain"):

        try:

            result = engine.predict(

                qib=qib,

                hni=hni,

                rii=rii,

                total=total,

                issue_size=issue_size,

                offer_price=offer_price,

                current_gmp=current_gmp

            )
            st.session_state["prediction_result"] = result

            return result

        except Exception as e:

            st.error(str(e))

            return None

    return None