import streamlit as st
import plotly.graph_objects as go

from dashboard.utils import (
    calculate_market_health,
    model_reliability
)


def create_gauge(title, value, color):

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",

            value=value,

            title={
                "text": title,
                "font": {
                    "size": 22
                }
            },

            gauge={

                "axis": {
                    "range": [0, 100]
                },

                "bar": {
                    "color": color
                },

                "steps": [

                    {
                        "range": [0, 40],
                        "color": "#FEE2E2"
                    },

                    {
                        "range": [40, 70],
                        "color": "#FEF3C7"
                    },

                    {
                        "range": [70, 100],
                        "color": "#DCFCE7"
                    }

                ],

                "threshold": {

                    "line": {
                        "color": "black",
                        "width": 4
                    },

                    "value": value

                }

            }

        )
    )

    fig.update_layout(

        height=330,

        margin=dict(
            l=20,
            r=20,
            t=50,
            b=20
        )

    )

    return fig


def render_gauges(df, ici_score):

    market_health = calculate_market_health(
        df,
        ici_score
    )

    reliability = model_reliability()

    st.subheader("📊 AI Market Indicators")

    c1, c2, c3 = st.columns(3)

    with c1:

        st.plotly_chart(

            create_gauge(
                "Dynamic ICI",
                ici_score,
                "#2563EB"
            ),

            use_container_width=True

        )

    with c2:

        st.plotly_chart(

            create_gauge(
                "Market Health",
                market_health,
                "#16A34A"
            ),

            use_container_width=True

        )

    with c3:

        st.plotly_chart(

            create_gauge(
                "Model Reliability",
                reliability,
                "#7C3AED"
            ),

            use_container_width=True

        )