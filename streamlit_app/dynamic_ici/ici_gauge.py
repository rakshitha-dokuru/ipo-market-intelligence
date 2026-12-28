import streamlit as st
import plotly.graph_objects as go


def render_ici_gauge(summary):

    ici = summary["ICI"]

    status = summary["Status"]

    confidence = summary["Confidence"]

    st.markdown(
        '<div class="section-title">📈 Dynamic ICI Confidence Gauge</div>',
        unsafe_allow_html=True
    )

    fig = go.Figure(

        go.Indicator(

            mode="gauge+number+delta",

            value=ici,

            number={
                "suffix": "",
                "font": {"size": 48}
            },

            delta={
                "reference": 50,
                "increasing": {"color": "#16A34A"},
                "decreasing": {"color": "#DC2626"}
            },

            title={
                "text": "Investor Confidence Index",
                "font": {"size": 22}
            },

            gauge={

                "axis": {
                    "range": [0, 100],
                    "tickwidth": 2
                },

                "bar": {
                    "color": "#2563EB",
                    "thickness": 0.35
                },

                "steps": [

                    {
                        "range": [0, 35],
                        "color": "#FEE2E2"
                    },

                    {
                        "range": [35, 50],
                        "color": "#FED7AA"
                    },

                    {
                        "range": [50, 65],
                        "color": "#FEF3C7"
                    },

                    {
                        "range": [65, 80],
                        "color": "#DCFCE7"
                    },

                    {
                        "range": [80, 100],
                        "color": "#BBF7D0"
                    }

                ],

                "threshold": {

                    "line": {
                        "color": "#DC2626",
                        "width": 4
                    },

                    "thickness": 0.8,

                    "value": ici

                }

            }

        )

    )

    fig.update_layout(

        template="plotly_white",

        height=500,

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

    # ============================================
    # MARKET INTERPRETATION
    # ============================================

    if ici >= 80:

        message = (
            "Very strong investor confidence. "
            "Market conditions appear highly favourable."
        )

    elif ici >= 65:

        message = (
            "Investor confidence is positive. "
            "Market sentiment is supportive."
        )

    elif ici >= 50:

        message = (
            "Market sentiment is balanced. "
            "Investors should monitor developments."
        )

    elif ici >= 35:

        message = (
            "Investor confidence is weakening. "
            "Exercise additional caution."
        )

    else:

        message = (
            "Investor confidence is very weak. "
            "Risk levels are elevated."
        )

    st.success(
        f"""
### 📊 Market Interpretation

**Current Status:** {status}

**AI Confidence:** {confidence}%

{message}
"""
    )