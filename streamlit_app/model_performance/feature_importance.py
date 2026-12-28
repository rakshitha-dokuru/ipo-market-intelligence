import streamlit as st
import plotly.express as px


def render_feature_importance(summary):

    st.markdown(
        '<div class="section-title">🌟 Global Feature Importance</div>',
        unsafe_allow_html=True
    )

    importance = summary["importance"]

    fig = px.bar(
        importance,
        x="Importance",
        y="Feature",
        orientation="h",
        color="Importance",
        color_continuous_scale="Blues"
    )

    fig.update_layout(
        template="plotly_white",
        height=500,
        title="Random Forest Feature Importance",
        yaxis=dict(categoryorder="total ascending")
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    st.dataframe(
        importance,
        use_container_width=True,
        hide_index=True
    )