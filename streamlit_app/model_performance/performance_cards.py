import streamlit as st


def render_performance_cards(summary):

    st.markdown(
        '<div class="section-title">🏆 Model Performance Summary</div>',
        unsafe_allow_html=True
    )

    metrics = summary["metrics"]

    mae = metrics["MAE"]
    rmse = metrics["RMSE"]
    r2 = metrics["R2"]

    # =====================================================
    # MODEL RATING
    # =====================================================

    if r2 >= 0.90:
        rating = "★★★★★"
        grade = "Excellent"

    elif r2 >= 0.75:
        rating = "★★★★☆"
        grade = "Very Good"

    elif r2 >= 0.60:
        rating = "★★★☆☆"
        grade = "Good"

    elif r2 >= 0.40:
        rating = "★★☆☆☆"
        grade = "Moderate"

    else:
        rating = "★☆☆☆☆"
        grade = "Needs Improvement"

    # =====================================================
    # KPI CARDS
    # =====================================================

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        st.metric(
            "📉 Mean Absolute Error",
            f"{mae:.2f}"
        )

    with c2:

        st.metric(
            "📊 RMSE",
            f"{rmse:.2f}"
        )

    with c3:

        st.metric(
            "🎯 R² Score",
            f"{r2:.4f}"
        )

    with c4:

        st.metric(
            "🏆 Model Grade",
            grade
        )

    st.divider()

    # =====================================================
    # EXECUTIVE SUMMARY
    # =====================================================

    st.info(f"""
### 🤖 AI Executive Summary

**Overall Rating:** {rating}

**Performance Grade:** {grade}

The Hybrid Random Forest model demonstrates an
overall **{grade.lower()}** predictive capability.

Key Performance Indicators:

- Mean Absolute Error : **{mae:.2f}**
- Root Mean Squared Error : **{rmse:.2f}**
- R² Score : **{r2:.4f}**

These metrics summarize the overall predictive
quality of the trained model on the evaluation
dataset.
""")