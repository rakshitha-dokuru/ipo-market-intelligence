import streamlit as st
import plotly.graph_objects as go
import numpy as np


def render_scatter_plot(summary):

    st.markdown(
        '<div class="section-title">🎯 Prediction vs Actual Analysis</div>',
        unsafe_allow_html=True
    )

    df = summary["predictions"]

    actual = df["Actual"]
    prediction = df["Prediction"]

    fig = go.Figure()

    # =====================================================
    # PREDICTIONS
    # =====================================================

    fig.add_trace(

        go.Scatter(

            x=actual,

            y=prediction,

            mode="markers",

            marker=dict(

                size=10,

                color=prediction,

                colorscale="Viridis",

                showscale=True,

                colorbar=dict(
                    title="Prediction"
                )

            ),

            name="Predictions"

        )

    )

    # =====================================================
    # PERFECT LINE
    # =====================================================

    minimum = min(actual.min(), prediction.min())
    maximum = max(actual.max(), prediction.max())

    fig.add_trace(

        go.Scatter(

            x=[minimum, maximum],

            y=[minimum, maximum],

            mode="lines",

            line=dict(

                color="red",

                dash="dash",

                width=3

            ),

            name="Perfect Prediction"

        )

    )

    fig.update_layout(

        template="plotly_white",

        height=600,

        title="Actual vs Predicted Listing Gain",

        xaxis_title="Actual Listing Gain",

        yaxis_title="Predicted Listing Gain",

        legend=dict(
            orientation="h",
            y=1.05
        )

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

    st.divider()

    # =====================================================
    # MODEL QUALITY
    # =====================================================

    r2 = summary["metrics"]["R2"]

    if r2 >= 0.80:

        message = "Excellent agreement between predictions and actual values."

        icon = "🟢"

    elif r2 >= 0.60:

        message = "Good predictive agreement with moderate variance."

        icon = "🟡"

    elif r2 >= 0.40:

        message = "Moderate predictive capability."

        icon = "🟠"

    else:

        message = "Weak predictive agreement."

        icon = "🔴"

    st.info(f"""
### {icon} Scatter Plot Interpretation

**R² Score:** {r2:.4f}

{message}

The closer the points lie to the red diagonal reference line,
the better the predictive performance of the Hybrid Random Forest model.
""")