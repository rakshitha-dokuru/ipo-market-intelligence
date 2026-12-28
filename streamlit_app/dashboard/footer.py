import streamlit as st
from datetime import datetime


def render_footer():

    current_year = datetime.now().year

    st.divider()

    st.markdown(
        f"""
<div style="
background:#0F172A;
padding:20px;
border-radius:15px;
text-align:center;
margin-top:20px;
">

<h3 style="color:white;margin-bottom:5px;">
📈 IPOVision AI v2.0
</h3>

<p style="color:#CBD5E1;font-size:16px;">
Hybrid Explainable AI Framework for IPO Market Intelligence
and Listing Gain Prediction
</p>

<hr style="border:1px solid #334155;">

<p style="color:#94A3B8;font-size:14px;">

Developed using

Machine Learning • Explainable AI • Streamlit • Plotly

</p>

<p style="color:#94A3B8;font-size:14px;">

© {current_year} IPOVision AI

</p>

</div>
""",
        unsafe_allow_html=True
    )