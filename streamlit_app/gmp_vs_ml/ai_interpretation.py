import streamlit as st


def render_ai_interpretation(summary):

    st.markdown(
        '<div class="section-title">🤖 AI Evaluation Report</div>',
        unsafe_allow_html=True
    )

    metrics = summary["metrics"]

    winner = summary["winner"]

    recommendation = summary["recommendation"]

    ml_mae = metrics["ML MAE"]
    gmp_mae = metrics["GMP MAE"]

    ml_rmse = metrics["ML RMSE"]
    gmp_rmse = metrics["GMP RMSE"]

    ml_r2 = metrics["ML R²"]
    gmp_r2 = metrics["GMP R²"]

    # ==========================================================
    # MODEL QUALITY
    # ==========================================================

    if recommendation == "Machine Learning":

        st.success(f"""
## Executive AI Interpretation

The Hybrid Random Forest model consistently outperformed
Grey Market Premium across the evaluation dataset.

### Key Findings

• Lower Mean Absolute Error

• Lower Root Mean Squared Error

• Better goodness-of-fit (R²)

• More accurate prediction across
{winner["ML"]} IPOs.

### Statistical Summary

Hybrid RF MAE : **{ml_mae:.2f}**

GMP MAE : **{gmp_mae:.2f}**

Hybrid RF RMSE : **{ml_rmse:.2f}**

GMP RMSE : **{gmp_rmse:.2f}**

Hybrid RF R² : **{ml_r2:.4f}**

GMP R² : **{gmp_r2:.4f}**

The evaluation demonstrates that
Machine Learning provides a more
robust prediction framework than
relying solely on Grey Market Premium.
""")

    else:

        st.warning(f"""
## Executive AI Interpretation

Grey Market Premium currently demonstrates
better predictive capability than the Hybrid RF model.

Although the ML model captures important
IPO characteristics, further optimization
is recommended.

Potential improvements include:

• Hyperparameter tuning

• Additional market features

• Larger historical dataset

• Enhanced sentiment modelling

Current Metrics

Hybrid RF MAE : **{ml_mae:.2f}**

GMP MAE : **{gmp_mae:.2f}**

Hybrid RF R² : **{ml_r2:.4f}**

GMP R² : **{gmp_r2:.4f}**
""")

    st.divider()

    # ==========================================================
    # FINAL CONCLUSION
    # ==========================================================

    st.info(f"""
### 📋 Final Evaluation

Total IPOs Evaluated : **{winner["Total"]}**

Machine Learning Wins : **{winner["ML"]}**

GMP Wins : **{winner["GMP"]}**

Ties : **{winner["Tie"]}**

---

This benchmark demonstrates the comparative
performance of a traditional market indicator
(Grey Market Premium) and an AI-based
Hybrid Random Forest prediction model.

The results support data-driven investment
decision making by identifying the prediction
approach with superior statistical performance.
""")