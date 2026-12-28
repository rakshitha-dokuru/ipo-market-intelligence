import streamlit as st

from recommendation.recommendation_score import (
    get_recommendation,
    get_grade,
    get_summary
)


def render_recommendation_cards(result, score):

    prediction = result["prediction"]
    confidence = result["confidence"]
    ici = result["ici"]
    gmp = result["gmp"]

    recommendation = get_recommendation(score)

    grade = get_grade(score)

    summary = get_summary(score)

    # =====================================================
    # EXECUTIVE RECOMMENDATION
    # =====================================================

    st.markdown(
        '<div class="section-title">💼 Executive Recommendation</div>',
        unsafe_allow_html=True
    )

    if recommendation == "BUY":

        st.success(
            f"""
### 🟢 BUY

The IPO demonstrates strong investment potential.

**Investment Grade:** {grade}

{summary}
"""
        )

    elif recommendation == "WATCH":

        st.warning(
            f"""
### 🟡 WATCH

Monitor the IPO before investing.

**Investment Grade:** {grade}

{summary}
"""
        )

    else:

        st.error(
            f"""
### 🔴 AVOID

Current indicators suggest elevated investment risk.

**Investment Grade:** {grade}

{summary}
"""
        )

    st.divider()

    # =====================================================
    # KPI CARDS
    # =====================================================

    st.markdown(
        '<div class="section-title">📊 Investment Metrics</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        st.metric(
            "Expected Listing Gain",
            f"{prediction:.2f}%"
        )

    with c2:

        st.metric(
            "Model Confidence",
            f"{confidence}%"
        )

    with c3:

        st.metric(
            "Dynamic ICI",
            f"{ici:.2f}"
        )

    with c4:

        st.metric(
            "Current GMP",
            f"{gmp:.2f}"
        )

    st.divider()

    # =====================================================
    # EXECUTIVE SUMMARY
    # =====================================================

    st.markdown(
        '<div class="section-title">📄 Investment Summary</div>',
        unsafe_allow_html=True
    )

    st.info(

        f"""
### Recommendation Overview

• Recommendation : **{recommendation}**

• Investment Grade : **{grade}**

• Investment Score : **{score}/100**

• Predicted Listing Gain : **{prediction:.2f}%**

• Model Confidence : **{confidence}%**

• Dynamic ICI : **{ici:.2f}**

• Current GMP : **{gmp:.2f}**
"""

    )