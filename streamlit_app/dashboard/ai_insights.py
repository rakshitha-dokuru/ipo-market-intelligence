import streamlit as st

from dashboard.utils import (
    calculate_success_rate,
    calculate_average_gain,
    calculate_average_gmp,
    market_status,
    risk_level,
    ai_recommendation
)


def render_ai_insights(df, ici_score):

    success_rate = calculate_success_rate(df)

    avg_gain = calculate_average_gain(df)

    avg_gmp = calculate_average_gmp(df)

    status = market_status(success_rate)

    risk = risk_level(avg_gain)

    recommendation = ai_recommendation(
        ici_score,
        success_rate
    )

    # ==================================================
    # EXECUTIVE INSIGHTS
    # ==================================================

    st.subheader("🤖 AI Executive Insights")

    left, right = st.columns(2)

    with left:

        st.success(f"""
### Market Intelligence

**Market Status**

{status}

---

**Investor Confidence**

Dynamic ICI : **{ici_score}**

---

**Average Listing Gain**

{avg_gain}%

---

**Average GMP**

{avg_gmp}
""")

    with right:

        st.info(f"""
### AI Recommendation

**Recommendation**

{recommendation}

---

**Risk Level**

{risk}

---

**IPO Success Rate**

{success_rate}%

---

**Dynamic ICI**

{ici_score}
""")

    st.divider()

    # ==================================================
    # KEY OBSERVATIONS
    # ==================================================

    st.subheader("📌 AI Generated Observations")

    observations = [

        f"✔ {success_rate}% of IPOs generated positive listing gains.",

        f"✔ Dynamic Investor Confidence Index is currently {ici_score}.",

        f"✔ Average Listing Gain is {avg_gain}% across all IPOs.",

        f"✔ Average GMP Proxy is {avg_gmp}.",

        "✔ QIB participation remains the strongest predictive feature.",

        "✔ Subscription behaviour significantly influences listing performance.",

        "✔ Hybrid Random Forest continues to outperform rule-based prediction."

    ]

    for item in observations:

        st.markdown(item)

    st.divider()

    # ==================================================
    # FINAL AI SUMMARY
    # ==================================================

    st.subheader("🧠 AI Summary")

    st.markdown(f"""
The IPO market is currently **{status.lower()}** with a Dynamic Investor
Confidence Index of **{ici_score}**.

The Hybrid Random Forest model suggests that IPO subscription behaviour,
market confidence, and GMP remain the strongest indicators of listing-day
performance.

Overall AI Recommendation: **{recommendation}**

Risk Level: **{risk}**
""")