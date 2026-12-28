import streamlit as st


def render_executive_cards(summary):

    st.markdown(
        '<div class="section-title">📊 Executive Performance Summary</div>',
        unsafe_allow_html=True
    )

    metrics = summary["metrics"]

    winner = summary["winner"]

    recommendation = summary["recommendation"]

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        st.metric(

            "ML MAE",

            metrics["ML MAE"]

        )

    with c2:

        st.metric(

            "GMP MAE",

            metrics["GMP MAE"]

        )

    with c3:

        st.metric(

            "ML R²",

            metrics["ML R²"]

        )

    with c4:

        st.metric(

            "Overall Winner",

            recommendation

        )

    st.divider()

    # ===========================================

    st.info(f"""
### Executive Summary

**Total IPOs Evaluated:** {winner['Total']}

Machine Learning produced lower prediction error
for **{winner['ML']} IPOs ({winner['ML %']}%)**.

Grey Market Premium performed better
for **{winner['GMP']} IPOs ({winner['GMP %']}%)**.

Both methods produced identical performance
for **{winner['Tie']} IPOs ({winner['Tie %']}%)**.
""")