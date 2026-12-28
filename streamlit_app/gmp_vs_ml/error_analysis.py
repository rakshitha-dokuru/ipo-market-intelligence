import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd


def render_error_analysis(summary):

    st.markdown(
        '<div class="section-title">📉 Prediction Error Analysis</div>',
        unsafe_allow_html=True
    )

    df = summary["predictions"].copy()

    # =====================================================
    # ERROR DISTRIBUTION HISTOGRAM
    # =====================================================

    c1, c2 = st.columns(2)

    with c1:

        fig = go.Figure()

        fig.add_trace(
            go.Histogram(
                x=df["ML Error"],
                nbinsx=20,
                name="ML Error",
                opacity=0.75
            )
        )

        fig.update_layout(
            title="Hybrid RF Error Distribution",
            template="plotly_white",
            height=400,
            xaxis_title="Absolute Error",
            yaxis_title="Frequency"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with c2:

        fig = go.Figure()

        fig.add_trace(
            go.Histogram(
                x=df["GMP Error"],
                nbinsx=20,
                name="GMP Error",
                opacity=0.75
            )
        )

        fig.update_layout(
            title="GMP Error Distribution",
            template="plotly_white",
            height=400,
            xaxis_title="Absolute Error",
            yaxis_title="Frequency"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.divider()

    # =====================================================
    # BOX PLOT
    # =====================================================

    error_df = pd.DataFrame({

        "Method":

            ["Hybrid RF"] * len(df)

            +

            ["GMP"] * len(df),

        "Error":

            list(df["ML Error"])

            +

            list(df["GMP Error"])

    })

    fig = px.box(

        error_df,

        x="Method",

        y="Error",

        color="Method",

        title="Prediction Error Comparison"

    )

    fig.update_layout(

        template="plotly_white",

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

    ml_mean = df["ML Error"].mean()

    gmp_mean = df["GMP Error"].mean()

    ml_std = df["ML Error"].std()

    gmp_std = df["GMP Error"].std()

    stats = pd.DataFrame({

        "Metric":[

            "Average Error",

            "Maximum Error",

            "Minimum Error",

            "Standard Deviation"

        ],

        "Hybrid RF":[

            round(ml_mean,2),

            round(df["ML Error"].max(),2),

            round(df["ML Error"].min(),2),

            round(ml_std,2)

        ],

        "Grey Market Premium":[

            round(gmp_mean,2),

            round(df["GMP Error"].max(),2),

            round(df["GMP Error"].min(),2),

            round(gmp_std,2)

        ]

    })

    st.subheader("📋 Error Statistics")

    st.dataframe(

        stats,

        use_container_width=True,

        hide_index=True

    )

    st.divider()

    # =====================================================
    # AI OBSERVATION
    # =====================================================

    if ml_mean < gmp_mean:

        st.success(f"""
### 🤖 AI Observation

The Hybrid Random Forest demonstrates **lower average prediction
error** than Grey Market Premium.

**Hybrid RF Average Error:** {ml_mean:.2f}

**GMP Average Error:** {gmp_mean:.2f}

This indicates that the ML model provides more accurate
listing gain estimates on the evaluated dataset.
""")

    else:

        st.warning(f"""
### 📊 AI Observation

Grey Market Premium currently demonstrates lower average
prediction error.

Hybrid RF Average Error : {ml_mean:.2f}

GMP Average Error : {gmp_mean:.2f}

Additional feature engineering may further improve
model performance.
""")