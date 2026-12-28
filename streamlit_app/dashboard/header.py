import streamlit as st

def render_header():

    st.markdown(
        """
# 📈 IPOVision AI

### Hybrid Explainable AI Framework
        """
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        st.success("🟢 System Online")

    with c2:
        st.info("🕒 Header Test")

    with c3:
        st.success("🤖 Hybrid Random Forest")