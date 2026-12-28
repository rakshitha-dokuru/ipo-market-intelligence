import streamlit as st
import pandas as pd
import plotly.express as px


def render_advanced_analytics(df):

    st.subheader("📈 Advanced IPO Analytics")

    # =====================================
    # ROW 1
    # =====================================

    left, right = st.columns(2)

    with left:

        fig = px.scatter(
            df,
            x="GMP_Proxy",
            y="Listing Gain",
            color="Listing Gain",
            size="Total",
            hover_name="IPO_Name",
            trendline="ols",
            title="GMP vs Listing Gain",
            color_continuous_scale="Viridis"
        )

        fig.update_layout(
            template="plotly_white",
            height=450
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with right:

        numeric_columns = [
            "QIB",
            "HNI",
            "RII",
            "Total",
            "Issue_Size(crores)",
            "Offer Price",
            "Listing Gain",
            "GMP_Proxy"
        ]

        corr = df[numeric_columns].corr()

        fig = px.imshow(
            corr,
            text_auto=".2f",
            color_continuous_scale="RdBu_r",
            title="Feature Correlation Heatmap"
        )

        fig.update_layout(
            template="plotly_white",
            height=450
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.divider()

    # =====================================
    # ROW 2
    # =====================================

    left, right = st.columns(2)

    with left:

        top10 = df.sort_values(
            "Listing Gain",
            ascending=False
        ).head(10)

        fig = px.bar(
            top10,
            x="IPO_Name",
            y="Listing Gain",
            color="Listing Gain",
            title="Top 10 Performing IPOs",
            color_continuous_scale="Greens"
        )

        fig.update_layout(
            template="plotly_white",
            height=450,
            xaxis_tickangle=-45
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with right:

        bottom10 = df.sort_values(
            "Listing Gain",
            ascending=True
        ).head(10)

        fig = px.bar(
            bottom10,
            x="IPO_Name",
            y="Listing Gain",
            color="Listing Gain",
            title="Bottom 10 Performing IPOs",
            color_continuous_scale="Reds"
        )

        fig.update_layout(
            template="plotly_white",
            height=450,
            xaxis_tickangle=-45
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.divider()

    st.subheader("📋 Performance Summary")

    summary = pd.DataFrame({

        "Metric":[
            "Highest Listing Gain",
            "Lowest Listing Gain",
            "Average Listing Gain",
            "Average GMP",
            "Average QIB Subscription",
            "Average Total Subscription"
        ],

        "Value":[

            round(df["Listing Gain"].max(),2),

            round(df["Listing Gain"].min(),2),

            round(df["Listing Gain"].mean(),2),

            round(df["GMP_Proxy"].mean(),2),

            round(df["QIB"].mean(),2),

            round(df["Total"].mean(),2)

        ]

    })

    st.dataframe(
        summary,
        use_container_width=True
    )