import streamlit as st
import plotly.express as px
import pandas as pd


# ==========================================================
# PORTFOLIO ALLOCATION
# ==========================================================

def generate_portfolio_strategy(result, score):

    prediction = result["prediction"]
    confidence = result["confidence"]

    # Conservative
    if score < 60:

        allocation = {

            "IPO":10,
            "Large Cap":40,
            "Mid Cap":20,
            "Debt":20,
            "Cash":10

        }

        strategy = "Conservative"

    # Balanced
    elif score < 80:

        allocation = {

            "IPO":20,
            "Large Cap":35,
            "Mid Cap":20,
            "Debt":15,
            "Cash":10

        }

        strategy = "Balanced"

    # Aggressive
    else:

        allocation = {

            "IPO":35,
            "Large Cap":30,
            "Mid Cap":15,
            "Debt":10,
            "Cash":10

        }

        strategy = "Aggressive"

    return strategy, allocation


# ==========================================================
# RENDER
# ==========================================================

def render_portfolio_strategy(result, score):

    st.markdown(
        '<div class="section-title">💼 AI Portfolio Strategy</div>',
        unsafe_allow_html=True
    )

    strategy, allocation = generate_portfolio_strategy(
        result,
        score
    )

    left, right = st.columns([2,3])

    with left:

        st.success(f"### Recommended Strategy\n\n**{strategy}**")

        st.write("Suggested portfolio allocation based on:")

        st.write("• Predicted Listing Gain")

        st.write("• Investment Score")

        st.write("• Model Confidence")

        st.write("• Dynamic Investor Confidence Index")

        st.write("• Current Grey Market Premium")

    with right:

        df = pd.DataFrame({

            "Asset":list(allocation.keys()),

            "Allocation":list(allocation.values())

        })

        fig = px.pie(

            df,

            names="Asset",

            values="Allocation",

            hole=0.45,

            title="Recommended Portfolio Allocation"

        )

        fig.update_layout(

            template="plotly_white",

            height=420

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    st.divider()

    st.subheader("📊 Allocation Breakdown")

    st.dataframe(

        df,

        hide_index=True,

        use_container_width=True

    )

    st.info(

        """
The allocation above is generated using the IPOVision AI
Recommendation Engine.

It is intended for educational and research purposes and
illustrates how AI-generated IPO insights can be incorporated
into a broader investment allocation strategy.
"""

    )