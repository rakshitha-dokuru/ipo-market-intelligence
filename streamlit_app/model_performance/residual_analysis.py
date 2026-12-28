import streamlit as st
import plotly.graph_objects as go
import numpy as np


def render_residual_analysis(summary):

    st.markdown(
        '<div class="section-title">📉 Residual Analysis</div>',
        unsafe_allow_html=True
    )

    df = summary["predictions"]

    residual = df["Residual"]
    prediction = df["Prediction"]

    # =====================================================
    # SCATTER + HISTOGRAM
    # =====================================================

    c1, c2 = st.columns(2)

    with c1:

        fig = go.Figure()

        fig.add_trace(

            go.Scatter(

                x=prediction,

                y=residual,

                mode="markers",

                marker=dict(

                    size=9,

                    color=residual,

                    colorscale="RdBu",

                    showscale=True

                ),

                name="Residual"

            )

        )

        fig.add_hline(

            y=0,

            line_dash="dash",

            line_color="red"

        )

        fig.update_layout(

            template="plotly_white",

            title="Residual vs Prediction",

            xaxis_title="Prediction",

            yaxis_title="Residual",

            height=450

        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with c2:

        fig = go.Figure()

        fig.add_trace(

            go.Histogram(

                x=residual,

                nbinsx=25,

                marker=dict(

                    color="#2563EB"

                )

            )

        )

        fig.update_layout(

            template="plotly_white",

            title="Residual Distribution",

            xaxis_title="Residual",

            yaxis_title="Frequency",

            height=450

        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.divider()

    # =====================================================
    # STATISTICS
    # =====================================================

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Mean Residual",
        f"{residual.mean():.2f}"
    )

    c2.metric(
        "Std Dev",
        f"{residual.std():.2f}"
    )

    c3.metric(
        "Maximum",
        f"{residual.max():.2f}"
    )

    c4.metric(
        "Minimum",
        f"{residual.min():.2f}"
    )

    st.divider()

    # =====================================================
    # AI INTERPRETATION
    # =====================================================

    mean = abs(residual.mean())

    std = residual.std()

    if mean < 1 and std < 5:

        st.success("""
### 🤖 AI Residual Interpretation

The residuals are centered close to zero and exhibit
low variance.

This indicates:

- Minimal systematic prediction bias
- Stable regression behaviour
- Good model generalization

Overall, the Hybrid Random Forest demonstrates
consistent predictive performance.
""")

    elif mean < 5:

        st.warning("""
### 📊 AI Residual Interpretation

The residuals are reasonably centered but show
moderate variability.

The model performs well overall, although
certain IPOs exhibit larger prediction errors.

Additional feature engineering may further
improve prediction accuracy.
""")

    else:

        st.error("""
### ⚠ AI Residual Interpretation

Residuals display noticeable bias and
high variability.

This suggests the model is underperforming
for parts of the dataset.

Further tuning or additional predictive
features should be considered.
""")