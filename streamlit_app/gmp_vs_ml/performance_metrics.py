import streamlit as st
import pandas as pd


def render_performance_metrics(summary):

    st.markdown(
        '<div class="section-title">📊 Model Performance Metrics</div>',
        unsafe_allow_html=True
    )

    metrics = summary["metrics"]

    comparison = pd.DataFrame({

        "Metric":[
            "Mean Absolute Error",
            "Root Mean Squared Error",
            "R² Score"
        ],

        "Hybrid RF":[
            metrics["ML MAE"],
            metrics["ML RMSE"],
            metrics["ML R²"]
        ],

        "Grey Market Premium":[
            metrics["GMP MAE"],
            metrics["GMP RMSE"],
            metrics["GMP R²"]
        ]

    })

    st.dataframe(

        comparison,

        use_container_width=True,

        hide_index=True

    )

    st.divider()

    better = []

    if metrics["ML MAE"] < metrics["GMP MAE"]:
        better.append("✅ Lower MAE")

    if metrics["ML RMSE"] < metrics["GMP RMSE"]:
        better.append("✅ Lower RMSE")

    if metrics["ML R²"] > metrics["GMP R²"]:
        better.append("✅ Higher R²")

    st.success(f"""

### Performance Summary

The Hybrid Random Forest demonstrates superiority in:

{chr(10).join(better)}

Overall evaluation indicates that the ML model provides
more reliable IPO listing gain predictions than using
Grey Market Premium alone.

""")