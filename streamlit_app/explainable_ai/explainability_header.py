import streamlit as st
from datetime import datetime


def render_explainability_header():

    current_time = datetime.now().strftime("%d %B %Y | %I:%M %p")

    st.markdown(
        """
<div class="exp-header">

<h1 style="color:white;margin-bottom:8px;">

🧠 Explainable AI Center

</h1>

<h4 style="color:#E0E7FF;font-weight:400;">

Interpreting Hybrid Random Forest Predictions using SHAP (SHapley Additive Explanations)

</h4>

</div>
""",
        unsafe_allow_html=True,
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        st.success("🟢 Explainability Active")

    with c2:

        st.info(f"🕒 {current_time}")

    with c3:

        st.metric(
            "🌲 Model",
            "Random Forest"
        )

    with c4:

        st.metric(
            "🧩 Explainer",
            "TreeSHAP"
        )

    st.markdown("<br>", unsafe_allow_html=True)