
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="IPO Market Intelligence Platform",
    layout="wide"
)

st.title("📈 IPO Market Intelligence Platform")

st.markdown(
"""
AI-Driven IPO Analysis, Prediction and Investor Intelligence Dashboard
"""
)

st.divider()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total IPOs",
        "635"
    )

with col2:
    st.metric(
        "Average Listing Gain",
        "16.55%"
    )

with col3:
    st.metric(
        "Success Rate",
        "68.35%"
    )

with col4:
    st.metric(
        "High Risk IPOs",
        "162"
    )

st.divider()

st.subheader("Project Modules")

modules = pd.DataFrame({

    "Module":[
        "Prediction Engine",
        "Dynamic ICI",
        "GMP Analytics",
        "IPO Comparison",
        "Explainable AI",
        "Recommendation Engine"
    ],

    "Status":[
        "Completed",
        "Completed",
        "Completed",
        "Completed",
        "Completed",
        "Completed"
    ]
})

st.dataframe(
    modules,
    use_container_width=True
)