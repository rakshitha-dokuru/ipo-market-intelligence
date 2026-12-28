import streamlit as st
import plotly.graph_objects as go


def render_ici_trend(summary):

    st.markdown(
        '<div class="section-title">📈 Dynamic ICI Trend Analysis</div>',
        unsafe_allow_html=True
    )

    trend = summary["Trend"]

    periods = [

        "T-11","T-10","T-9","T-8",
        "T-7","T-6","T-5","T-4",
        "T-3","T-2","T-1","Current"

    ]

    fig = go.Figure()

    # ===========================================
    # ICI LINE
    # ===========================================

    fig.add_trace(

        go.Scatter(

            x=periods,

            y=trend,

            mode="lines+markers",

            line=dict(

                color="#2563EB",

                width=4

            ),

            marker=dict(

                size=9,

                color="#2563EB"

            ),

            name="Dynamic ICI"

        )

    )

    # ===========================================
    # BULLISH ZONE
    # ===========================================

    fig.add_hrect(

        y0=65,

        y1=100,

        fillcolor="#DCFCE7",

        opacity=0.35,

        line_width=0,

        annotation_text="Bullish Zone",

        annotation_position="top left"

    )

    # ===========================================
    # NEUTRAL ZONE
    # ===========================================

    fig.add_hrect(

        y0=50,

        y1=65,

        fillcolor="#FEF3C7",

        opacity=0.30,

        line_width=0,

        annotation_text="Neutral",

        annotation_position="top left"

    )

    # ===========================================
    # BEARISH ZONE
    # ===========================================

    fig.add_hrect(

        y0=0,

        y1=50,

        fillcolor="#FEE2E2",

        opacity=0.30,

        line_width=0,

        annotation_text="Bearish Zone",

        annotation_position="top left"

    )

    # ===========================================
    # CURRENT POINT
    # ===========================================

    fig.add_trace(

        go.Scatter(

            x=[periods[-1]],

            y=[trend[-1]],

            mode="markers",

            marker=dict(

                size=16,

                color="#DC2626",

                symbol="star"

            ),

            name="Current ICI"

        )

    )

    fig.update_layout(

        template="plotly_white",

        height=500,

        title="Investor Confidence Trend",

        xaxis_title="Observation",

        yaxis_title="ICI Score",

        yaxis=dict(

            range=[0,100]

        ),

        legend=dict(

            orientation="h",

            y=1.05

        )

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

    st.divider()

    # ===========================================
    # TREND ANALYSIS
    # ===========================================

    change = trend[-1] - trend[0]

    if change > 10:

        message = (
            "Investor confidence has improved "
            "significantly over the observed period."
        )

        icon = "🟢"

    elif change > 0:

        message = (
            "Investor confidence is gradually improving."
        )

        icon = "🟡"

    elif change == 0:

        message = (
            "Investor confidence remains stable."
        )

        icon = "🔵"

    else:

        message = (
            "Investor confidence has weakened."
        )

        icon = "🔴"

    st.info(

        f"""
### {icon} Trend Interpretation

Overall Change : **{change:.2f}**

{message}
"""

    )