import streamlit as st
import pandas as pd
import plotly.express as px


def render_market_analytics(df):

    st.subheader("📊 Market Analytics")

    # =====================================
    # ROW 1
    # =====================================

    left, right = st.columns(2)

    # -------------------------------------
    # Listing Gain Distribution
    # -------------------------------------

    with left:

        fig_hist = px.histogram(
            df,
            x="Listing Gain",
            nbins=30,
            title="Listing Gain Distribution",
            color_discrete_sequence=["#2563EB"]
        )

        fig_hist.update_layout(
            template="plotly_white",
            height=420
        )

        st.plotly_chart(
            fig_hist,
            use_container_width=True
        )

    # -------------------------------------
    # IPO Success Donut
    # -------------------------------------

    with right:

        success = (df["Listing Gain"] > 0).sum()
        failure = (df["Listing Gain"] <= 0).sum()

        pie_df = pd.DataFrame({
            "Category": [
                "Successful IPOs",
                "Unsuccessful IPOs"
            ],
            "Count": [
                success,
                failure
            ]
        })

        fig_pie = px.pie(
            pie_df,
            names="Category",
            values="Count",
            hole=0.55,
            title="IPO Success Distribution",
            color_discrete_sequence=[
                "#16A34A",
                "#DC2626"
            ]
        )

        fig_pie.update_layout(
            template="plotly_white",
            height=420
        )

        st.plotly_chart(
            fig_pie,
            use_container_width=True
        )

    st.divider()

    # =====================================
    # ROW 2
    # =====================================

    left, right = st.columns(2)

    # -------------------------------------
    # Subscription Comparison
    # -------------------------------------

    with left:

        subscription_df = pd.DataFrame({

            "Category": [
                "QIB",
                "HNI",
                "RII"
            ],

            "Average Subscription": [

                df["QIB"].mean(),

                df["HNI"].mean(),

                df["RII"].mean()

            ]

        })

        fig_bar = px.bar(

            subscription_df,

            x="Category",

            y="Average Subscription",

            title="Average Subscription Category",

            color="Category"

        )

        fig_bar.update_layout(

            template="plotly_white",

            height=420

        )

        st.plotly_chart(

            fig_bar,

            use_container_width=True

        )

    # -------------------------------------
    # Issue Size Distribution
    # -------------------------------------

    with right:

        fig_issue = px.box(

            df,

            y="Issue_Size(crores)",

            title="Issue Size Distribution",

            color_discrete_sequence=["#7C3AED"]

        )

        fig_issue.update_layout(

            template="plotly_white",

            height=420

        )

        st.plotly_chart(

            fig_issue,

            use_container_width=True

        )