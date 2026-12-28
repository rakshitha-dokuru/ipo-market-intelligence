import streamlit as st
from datetime import datetime


def render_prediction_header(dynamic_ici):

    current_time = datetime.now().strftime("%d %B %Y | %I:%M %p")

    st.markdown(
        f"""
<div class="pred-header">

<h1 style="color:white;margin-bottom:8px;">

🤖 IPOVision AI – Prediction Center

</h1>

<h4 style="color:#DBEAFE;font-weight:400;">

AI-Powered IPO Listing Gain Prediction using Hybrid Random Forest

</h4>

</div>
""",
        unsafe_allow_html=True,
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        st.success("🟢 AI System Online")

    with c2:

        st.info(f"🕒 {current_time}")

    with c3:

        st.metric(
            "📈 Dynamic ICI",
            f"{dynamic_ici:.2f}"
        )

    with c4:

        st.metric(
            "🤖 AI Engine",
            "Hybrid RF"
        )

    st.markdown("<br>", unsafe_allow_html=True)