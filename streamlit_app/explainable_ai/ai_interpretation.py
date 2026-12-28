import streamlit as st


def render_ai_interpretation(result, importance_df):

    st.markdown(
        '<div class="section-title">🧠 Executive AI Interpretation</div>',
        unsafe_allow_html=True
    )

    prediction = result["prediction"]
    confidence = result["confidence"]

    positive = importance_df[
        importance_df["Raw_SHAP"] > 0
    ].head(3)

    negative = importance_df[
        importance_df["Raw_SHAP"] < 0
    ].head(3)

    st.info(
        f"""
### Executive Summary

The Hybrid Random Forest model predicts an estimated
**Listing Gain of {prediction:.2f}%**
with a model confidence of **{confidence}%**.

The prediction is primarily influenced by the following factors.
"""
    )

    left, right = st.columns(2)

    with left:

        st.success("### 🟢 Factors Increasing Prediction")

        if len(positive):

            for _, row in positive.iterrows():

                st.markdown(
                    f"""
- **{row['Feature']}**
  - Value : `{row['Value']}`
  - SHAP Contribution : `{row['Raw_SHAP']:.4f}`
"""
                )

        else:

            st.write("No positive contributors.")

    with right:

        st.error("### 🔴 Factors Reducing Prediction")

        if len(negative):

            for _, row in negative.iterrows():

                st.markdown(
                    f"""
- **{row['Feature']}**
  - Value : `{row['Value']}`
  - SHAP Contribution : `{row['Raw_SHAP']:.4f}`
"""
                )

        else:

            st.write("No negative contributors.")

    st.divider()

    if prediction >= 20:

        recommendation = "BUY"
        colour = "🟢"

    elif prediction >= 10:

        recommendation = "WATCH"
        colour = "🟡"

    else:

        recommendation = "AVOID"
        colour = "🔴"

    st.markdown(
        f"""
### 📌 Executive Recommendation

**Recommendation:** {colour} **{recommendation}**

The explainability analysis indicates that the prediction
is mainly driven by the highest-ranked SHAP features.
The positive and negative contributors above explain
how the model arrived at its final prediction.
"""
    )