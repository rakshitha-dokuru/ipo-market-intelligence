import streamlit as st
from datetime import datetime


def render_model_performance_header(summary):

    current_time = datetime.now().strftime("%d %B %Y | %I:%M %p")

    metrics = summary["metrics"]

    st.markdown(
        """
        <div style="
            background:linear-gradient(90deg,#0F172A,#2563EB);
            padding:30px;
            border-radius:18px;
            color:white;
            margin-bottom:20px;
        ">

        <h1 style="margin-bottom:8px;">
            📈 IPOVision AI – Model Performance Center
        </h1>

        <h4 style="
            color:#DBEAFE;
            font-weight:400;
            margin-top:0px;
        ">
            Comprehensive Machine Learning Model Evaluation Dashboard
        </h4>

        </div>
        """,
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.success("🤖 Hybrid Random Forest")

    with c2:
        st.info(current_time)

    with c3:
        st.metric(
            "Features",
            metrics["Features"]
        )

    with c4:
        st.metric(
            "Training Samples",
            metrics["Samples"]
        )

    st.divider()

    # =====================================================
    # MODEL INFORMATION
    # =====================================================

    st.markdown(
        '<div class="section-title">📋 Model Information</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Algorithm",
            "Hybrid RF"
        )

        st.metric(
            "Prediction Target",
            "Listing Gain"
        )

    with col2:

        st.metric(
            "Features Used",
            metrics["Features"]
        )

        st.metric(
            "Status",
            "Production"
        )

    with col3:

        st.metric(
            "Framework",
            "Scikit-Learn"
        )

        st.metric(
            "Explainability",
            "TreeSHAP"
        )

    st.divider()