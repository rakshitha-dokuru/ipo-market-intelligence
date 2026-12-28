import streamlit as st
import plotly.express as px


def render_ici_components(engine):

    st.markdown(
        '<div class="section-title">📊 Dynamic ICI Component Analysis</div>',
        unsafe_allow_html=True
    )

    df = engine.component_dataframe()

    # ==========================================================
    # COMPONENT BAR CHART
    # ==========================================================

    fig = px.bar(

        df,

        x="Score",

        y="Component",

        orientation="h",

        color="Score",

        text="Score",

        color_continuous_scale="Viridis",

        title="Investor Confidence Components"

    )

    fig.update_traces(

        texttemplate="%{text:.2f}",

        textposition="outside"

    )

    fig.update_layout(

        template="plotly_white",

        height=450,

        xaxis_title="Contribution Score",

        yaxis_title="",

        coloraxis_showscale=False,

        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        )

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

    st.divider()

    # ==========================================================
    # COMPONENT TABLE
    # ==========================================================

    st.subheader("📋 Component Breakdown")

    display_df = df.copy()

    display_df["Weight"] = [

        "30%",

        "25%",

        "20%",

        "15%",

        "10%"

    ]

    display_df["Impact"] = display_df["Score"].apply(

        lambda x:

        "🟢 Strong"

        if x >= 70

        else "🟡 Moderate"

        if x >= 50

        else "🔴 Weak"

    )

    st.dataframe(

        display_df,

        hide_index=True,

        use_container_width=True

    )

    st.divider()

    # ==========================================================
    # TOP CONTRIBUTOR
    # ==========================================================

    best = df.sort_values(

        "Score",

        ascending=False

    ).iloc[0]

    worst = df.sort_values(

        "Score"

    ).iloc[0]

    left, right = st.columns(2)

    with left:

        st.success(

            f"""
### 🟢 Strongest Contributor

**{best['Component']}**

Score : **{best['Score']:.2f}**
"""

        )

    with right:

        st.warning(

            f"""
### 🟠 Weakest Contributor

**{worst['Component']}**

Score : **{worst['Score']:.2f}**
"""

        )