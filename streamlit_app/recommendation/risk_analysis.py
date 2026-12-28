import streamlit as st
import plotly.graph_objects as go


# ==========================================================
# RISK SCORE
# ==========================================================

def calculate_risk_score(result, score):

    prediction = result["prediction"]
    confidence = result["confidence"]
    ici = result["ici"]

    risk = 100 - score

    if prediction < 10:
        risk += 10

    if confidence < 80:
        risk += 5

    if ici < 50:
        risk += 5

    risk = max(0, min(100, risk))

    return round(risk, 2)


# ==========================================================
# RISK LEVEL
# ==========================================================

def get_risk_level(risk_score):

    if risk_score <= 25:
        return "🟢 Low"

    elif risk_score <= 50:
        return "🟡 Moderate"

    elif risk_score <= 75:
        return "🟠 High"

    return "🔴 Very High"


# ==========================================================
# RISK COLOR
# ==========================================================

def get_risk_color(risk_score):

    if risk_score <= 25:
        return "#16A34A"

    elif risk_score <= 50:
        return "#F59E0B"

    elif risk_score <= 75:
        return "#EA580C"

    return "#DC2626"


# ==========================================================
# RISK DRIVERS
# ==========================================================

def identify_risk_drivers(result):

    drivers = []

    if result["prediction"] < 10:
        drivers.append("Low predicted listing gain")

    if result["confidence"] < 80:
        drivers.append("Moderate model confidence")

    if result["ici"] < 50:
        drivers.append("Weak investor confidence")

    if result["gmp"] < 20:
        drivers.append("Weak Grey Market Premium")

    if not drivers:
        drivers.append("No major investment risks identified.")

    return drivers


# ==========================================================
# RISK GAUGE
# ==========================================================

def render_risk_analysis(result, score):

    st.markdown(
        '<div class="section-title">⚠️ Investment Risk Analysis</div>',
        unsafe_allow_html=True
    )

    risk_score = calculate_risk_score(result, score)

    level = get_risk_level(risk_score)

    color = get_risk_color(risk_score)

    left, right = st.columns([2, 3])

    with left:

        fig = go.Figure(

            go.Indicator(

                mode="gauge+number",

                value=risk_score,

                title={"text": "Risk Score"},

                gauge={

                    "axis": {"range": [0, 100]},

                    "bar": {"color": color},

                    "steps": [

                        {"range": [0, 25], "color": "#DCFCE7"},

                        {"range": [25, 50], "color": "#FEF3C7"},

                        {"range": [50, 75], "color": "#FED7AA"},

                        {"range": [75, 100], "color": "#FEE2E2"}

                    ]

                }

            )

        )

        fig.update_layout(height=350)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with right:

        st.metric(
            "Risk Level",
            level
        )

        st.markdown("### Risk Drivers")

        for driver in identify_risk_drivers(result):

            st.write(f"• {driver}")

        st.divider()

        if risk_score <= 25:

            st.success(
                "Overall investment risk appears low based on the available indicators."
            )

        elif risk_score <= 50:

            st.warning(
                "Investment carries moderate risk. Monitor market conditions carefully."
            )

        else:

            st.error(
                "Investment risk is elevated. Proceed with caution."
            )