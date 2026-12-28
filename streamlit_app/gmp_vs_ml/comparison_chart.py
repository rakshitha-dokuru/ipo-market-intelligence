import streamlit as st
import plotly.graph_objects as go


def render_comparison_chart(summary):

    st.markdown(
        '<div class="section-title">📈 Actual vs ML vs GMP Comparison</div>',
        unsafe_allow_html=True
    )

    df = summary["predictions"].copy()

    # Show at most first 50 IPOs for readability
    if len(df) > 50:
        df = df.head(50)

    x = list(range(1, len(df) + 1))

    fig = go.Figure()

    # =====================================================
    # ACTUAL
    # =====================================================

    fig.add_trace(

        go.Scatter(

            x=x,

            y=df["Actual"],

            mode="lines",

            name="Actual Listing Gain",

            line=dict(
                color="#111827",
                width=3
            )

        )

    )

    # =====================================================
    # ML
    # =====================================================

    fig.add_trace(

        go.Scatter(

            x=x,

            y=df["ML Prediction"],

            mode="lines",

            name="Hybrid RF",

            line=dict(
                color="#2563EB",
                width=3
            )

        )

    )

    # =====================================================
    # GMP
    # =====================================================

    fig.add_trace(

        go.Scatter(

            x=x,

            y=df["GMP Prediction"],

            mode="lines",

            name="Grey Market Premium",

            line=dict(
                color="#16A34A",
                width=3,
                dash="dash"
            )

        )

    )

    fig.update_layout(

        template="plotly_white",

        height=550,

        title="Prediction Comparison",

        xaxis_title="IPO Index",

        yaxis_title="Listing Gain (%)",

        hovermode="x unified",

        legend=dict(
            orientation="h",
            y=1.08
        )

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

    st.divider()

    # =====================================================
    # QUICK INSIGHT
    # =====================================================

    ml_error = df["ML Error"].mean()

    gmp_error = df["GMP Error"].mean()

    if ml_error < gmp_error:

        st.success(f"""
### 🤖 AI Insight

Across the evaluated IPOs, the **Hybrid Random Forest**
tracks the actual listing gains more closely than
Grey Market Premium.

Average ML Error : **{ml_error:.2f}**

Average GMP Error : **{gmp_error:.2f}**
""")

    else:

        st.warning(f"""
### 📊 AI Insight

Grey Market Premium currently performs
slightly better than the Hybrid RF model
for this dataset.

Average ML Error : **{ml_error:.2f}**

Average GMP Error : **{gmp_error:.2f}**
""")