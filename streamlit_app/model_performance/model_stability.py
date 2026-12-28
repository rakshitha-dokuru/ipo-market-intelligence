import streamlit as st
import plotly.graph_objects as go
import numpy as np


def render_model_stability(summary):

    st.markdown(
        '<div class="section-title">📈 Model Stability Analysis</div>',
        unsafe_allow_html=True
    )

    df = summary["predictions"]

    predictions = df["Prediction"]

    # =====================================================
    # PREDICTION DISTRIBUTION
    # =====================================================

    fig = go.Figure()

    fig.add_trace(

        go.Histogram(

            x=predictions,

            nbinsx=25,

            marker=dict(
                color="#2563EB"
            ),

            name="Predictions"

        )

    )

    fig.update_layout(

        template="plotly_white",

        title="Prediction Distribution",

        height=450,

        xaxis_title="Predicted Listing Gain",

        yaxis_title="Frequency"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

    st.divider()

    # =====================================================
    # STABILITY METRICS
    # =====================================================

    mean_prediction = predictions.mean()
    std_prediction = predictions.std()
    minimum_prediction = predictions.min()
    maximum_prediction = predictions.max()

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Mean Prediction",
        f"{mean_prediction:.2f}"
    )

    c2.metric(
        "Std. Deviation",
        f"{std_prediction:.2f}"
    )

    c3.metric(
        "Minimum",
        f"{minimum_prediction:.2f}"
    )

    c4.metric(
        "Maximum",
        f"{maximum_prediction:.2f}"
    )

    st.divider()

    # =====================================================
    # COEFFICIENT OF VARIATION
    # =====================================================

    cv = (std_prediction / abs(mean_prediction)) * 100 if mean_prediction != 0 else 0

    if cv < 20:

        stability = "Excellent"

        color = "success"

    elif cv < 35:

        stability = "Good"

        color = "info"

    elif cv < 50:

        stability = "Moderate"

        color = "warning"

    else:

        stability = "Low"

        color = "error"

    message = f"""
### 🤖 Model Stability Assessment

**Stability Rating:** {stability}

**Coefficient of Variation:** {cv:.2f}%

A lower coefficient of variation indicates
that the prediction behaviour of the model
is consistent across the evaluation dataset.
"""

    if color == "success":
        st.success(message)

    elif color == "info":
        st.info(message)

    elif color == "warning":
        st.warning(message)

    else:
        st.error(message)