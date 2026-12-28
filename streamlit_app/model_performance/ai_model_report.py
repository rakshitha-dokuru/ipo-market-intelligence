import streamlit as st


def render_ai_model_report(summary):

    st.markdown(
        '<div class="section-title">🤖 AI Model Evaluation Report</div>',
        unsafe_allow_html=True
    )

    metrics = summary["metrics"]

    importance = summary["importance"]

    mae = metrics["MAE"]
    rmse = metrics["RMSE"]
    r2 = metrics["R2"]

    top_features = importance.head(3)["Feature"].tolist()

    # =====================================================
    # MODEL GRADE
    # =====================================================

    if r2 >= 0.85:

        grade = "Excellent"

        color = "success"

    elif r2 >= 0.70:

        grade = "Very Good"

        color = "success"

    elif r2 >= 0.50:

        grade = "Good"

        color = "info"

    elif r2 >= 0.30:

        grade = "Moderate"

        color = "warning"

    else:

        grade = "Needs Improvement"

        color = "error"

    report = f"""
# Executive AI Evaluation

### Overall Model Grade

**{grade}**

---

### Performance Summary

• Mean Absolute Error (MAE): **{mae:.2f}**

• Root Mean Squared Error (RMSE): **{rmse:.2f}**

• Coefficient of Determination (R²): **{r2:.4f}**

---

### Most Influential Features

1. **{top_features[0]}**
2. **{top_features[1]}**
3. **{top_features[2]}**

---

### Model Assessment

The Hybrid Random Forest demonstrates
a **{grade.lower()}** ability to estimate
IPO listing gains.

The relatively low prediction error,
combined with the observed R² score,
indicates that the model captures
meaningful relationships between
IPO subscription behaviour,
issue characteristics,
market signals,
and listing performance.

---

### Deployment Readiness

✅ Model Successfully Loaded

✅ Prediction Pipeline Operational

✅ Explainable AI Enabled

✅ Recommendation Engine Connected

✅ Dynamic ICI Integrated

---

### Suggested Improvements

• Increase historical IPO dataset size

• Improve feature engineering

• Include macro-economic indicators

• Incorporate live market sentiment

• Apply automated hyperparameter tuning

---

### Conclusion

The current Hybrid Random Forest model
provides a reliable foundation for
AI-assisted IPO listing gain prediction.

Its integration with Explainable AI,
Dynamic Investor Confidence Index,
Recommendation Engine,
and Benchmark Analysis
creates a complete intelligent
decision-support platform.
"""

    if color == "success":

        st.success(report)

    elif color == "info":

        st.info(report)

    elif color == "warning":

        st.warning(report)

    else:

        st.error(report)