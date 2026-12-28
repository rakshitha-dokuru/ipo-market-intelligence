"""
executive_report.py

AI Executive Investment Report
for IPOVision AI
"""

import streamlit as st


def render_executive_report(report):

    prediction = report["prediction"]
    confidence = report["confidence"]
    ici = report["ici"]
    gmp = report["gmp"]
    recommendation = report["recommendation"]

    # =====================================================
    # REPORT TITLE
    # =====================================================

    st.markdown(
        '<div class="section-title">🤖 AI Executive Investment Report</div>',
        unsafe_allow_html=True
    )

    # =====================================================
    # INVESTMENT GRADE
    # =====================================================

    if recommendation == "BUY":

        grade = "A"

        risk = "Low"

        outlook = "Strong Bullish"

        color = "success"

    elif recommendation == "WATCH":

        grade = "B"

        risk = "Moderate"

        outlook = "Neutral"

        color = "warning"

    else:

        grade = "C"

        risk = "High"

        outlook = "Bearish"

        color = "error"

    report_text = f"""
# 📄 IPOVision AI Executive Investment Report

---

## 🎯 Executive Summary

The IPOVision AI Decision Engine predicts an expected listing gain of **{prediction:.2f}%**
with a model confidence of **{confidence:.2f}%**.

The Dynamic Investor Confidence Index (ICI) is **{ici:.2f}**,
indicating the current market confidence level.

The observed Grey Market Premium (GMP) is **{gmp:.2f}**.

---

## 💼 Investment Recommendation

**Recommendation:** {recommendation}

**Investment Grade:** {grade}

**Risk Level:** {risk}

**Market Outlook:** {outlook}

---

## 📈 AI Interpretation

The Hybrid Random Forest model evaluated
subscription statistics,
issue characteristics,
market indicators,
and engineered features
to estimate the expected IPO listing performance.

The integrated Decision Engine combines:

• Hybrid Random Forest Prediction

• Dynamic Investor Confidence Index

• Grey Market Premium Analysis

• Recommendation Engine

to provide a comprehensive investment assessment.

---

## ⚠ Risk Assessment

Although the model demonstrates strong predictive capability,
IPO investments remain exposed to:

• Market volatility

• Regulatory changes

• Listing-day demand fluctuations

• Macroeconomic conditions

Investors should combine this analytical report
with independent financial research before making
investment decisions.

---

## 🏁 Final Conclusion

Based on the integrated AI pipeline,
the overall recommendation for this IPO is:

# {recommendation}

This report has been generated automatically
by IPOVision AI using machine learning,
dynamic confidence analysis,
and intelligent decision support techniques.
"""

    # =====================================================
    # DISPLAY
    # =====================================================

    if color == "success":

        st.success(report_text)

    elif color == "warning":

        st.warning(report_text)

    else:

        st.error(report_text)