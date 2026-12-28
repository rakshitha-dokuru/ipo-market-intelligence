import streamlit as st


# ==========================================================
# INVESTMENT SCORE
# ==========================================================

def calculate_investment_score(
    prediction,
    confidence,
    ici,
    gmp
):
    """
    Calculates an overall investment score (0-100)
    using weighted business rules.
    """

    score = 0

    # --------------------------------------------------
    # Listing Gain (40 Marks)
    # --------------------------------------------------

    if prediction >= 40:
        score += 40

    elif prediction >= 30:
        score += 35

    elif prediction >= 20:
        score += 30

    elif prediction >= 15:
        score += 25

    elif prediction >= 10:
        score += 18

    elif prediction >= 5:
        score += 12

    else:
        score += 5

    # --------------------------------------------------
    # Model Confidence (25 Marks)
    # --------------------------------------------------

    score += confidence * 0.25

    # --------------------------------------------------
    # Dynamic ICI (20 Marks)
    # --------------------------------------------------

    score += ici * 0.20

    # --------------------------------------------------
    # GMP (15 Marks)
    # --------------------------------------------------

    if gmp >= 100:
        score += 15

    elif gmp >= 60:
        score += 12

    elif gmp >= 30:
        score += 9

    elif gmp >= 10:
        score += 6

    else:
        score += 3

    return round(min(score, 100), 2)


# ==========================================================
# RECOMMENDATION
# ==========================================================

def get_recommendation(score):

    if score >= 85:
        return "BUY"

    elif score >= 65:
        return "WATCH"

    return "AVOID"


# ==========================================================
# INVESTMENT GRADE
# ==========================================================

def get_grade(score):

    if score >= 95:
        return "A+"

    elif score >= 90:
        return "A"

    elif score >= 80:
        return "B+"

    elif score >= 70:
        return "B"

    elif score >= 60:
        return "C+"

    elif score >= 50:
        return "C"

    return "D"


# ==========================================================
# SCORE COLOR
# ==========================================================

def get_score_color(score):

    if score >= 85:
        return "#16A34A"

    elif score >= 65:
        return "#F59E0B"

    return "#DC2626"


# ==========================================================
# EXECUTIVE SUMMARY
# ==========================================================

def get_summary(score):

    if score >= 85:

        return (
            "Strong IPO fundamentals with high expected "
            "listing performance. Suitable for aggressive "
            "investment."
        )

    elif score >= 65:

        return (
            "Moderate investment opportunity. Investors "
            "should monitor market sentiment before applying."
        )

    return (
        "Weak investment outlook. High uncertainty and "
        "limited upside potential."
    )


# ==========================================================
# SCORE CARD
# ==========================================================

def render_score_card(score):

    color = "🟢"

    if score < 65:
        color = "🟡"

    if score < 50:
        color = "🔴"

    st.subheader("⭐ Investment Score")

    c1, c2 = st.columns([1, 3])

    with c1:
        st.metric(
            "Score",
            f"{score}/100"
        )

    with c2:

        st.progress(score / 100)

        st.write(f"Overall AI Investment Score {color}")