import streamlit as st


def render_ici_interpretation(summary):

    st.markdown(
        '<div class="section-title">🤖 AI Market Intelligence</div>',
        unsafe_allow_html=True
    )

    ici = summary["ICI"]

    confidence = summary["Confidence"]

    status = summary["Status"]

    components = summary["Components"]

    highest = max(
        components,
        key=components.get
    )

    lowest = min(
        components,
        key=components.get
    )

    # ==========================================================
    # MARKET OUTLOOK
    # ==========================================================

    if ici >= 80:

        outlook = "Very Strong Bullish"

        recommendation = "Strong BUY"

        color = "success"

    elif ici >= 65:

        outlook = "Bullish"

        recommendation = "BUY"

        color = "success"

    elif ici >= 50:

        outlook = "Neutral"

        recommendation = "WATCH"

        color = "warning"

    elif ici >= 35:

        outlook = "Bearish"

        recommendation = "CAUTION"

        color = "warning"

    else:

        outlook = "Very Bearish"

        recommendation = "AVOID"

        color = "error"

    # ==========================================================
    # EXECUTIVE SUMMARY
    # ==========================================================

    message = f"""
### Executive AI Interpretation

**Current Dynamic ICI:** {ici:.2f}

**Market Status:** {status}

**Overall Outlook:** {outlook}

**AI Confidence:** {confidence}%

---

### Key Drivers

✅ Strongest Contributor:
**{highest}**

⚠ Weakest Contributor:
**{lowest}**

---

### AI Recommendation

**{recommendation}**

The Dynamic Investor Confidence Index suggests that current
market sentiment is **{status.lower()}**.

Investor behaviour is primarily influenced by
**{highest.lower()}**, while
**{lowest.lower()}** is currently limiting
overall confidence.

The Recommendation Engine therefore classifies
the current IPO environment as **{outlook.lower()}**.
"""

    if color == "success":

        st.success(message)

    elif color == "warning":

        st.warning(message)

    else:

        st.error(message)

    st.divider()

    # ==========================================================
    # COMPONENT OBSERVATIONS
    # ==========================================================

    st.subheader("📋 AI Component Observations")

    for component, score in components.items():

        if score >= 75:

            icon = "🟢"

            comment = "Very Strong"

        elif score >= 60:

            icon = "🟢"

            comment = "Strong"

        elif score >= 50:

            icon = "🟡"

            comment = "Moderate"

        elif score >= 35:

            icon = "🟠"

            comment = "Weak"

        else:

            icon = "🔴"

            comment = "Very Weak"

        st.write(
            f"{icon} **{component}** : {score:.2f} ({comment})"
        )

    st.divider()

    st.info(
        """
### About Dynamic ICI

The Dynamic Investor Confidence Index (ICI) is an AI-derived
market confidence indicator that combines multiple market
signals including:

- News Sentiment
- Social Sentiment
- Grey Market Premium
- Subscription Behaviour
- Overall Market Conditions

This index provides a holistic view of investor confidence
rather than relying on any single indicator.
"""
    )