class RecommendationEngine:

    def __init__(self):
        pass

    # =====================================================
    # GENERATE RECOMMENDATION
    # =====================================================

    def generate(self, prediction_result):

        prediction = prediction_result["prediction"]
        confidence = prediction_result["confidence"]
        ici = prediction_result["ici"]
        gmp = prediction_result["gmp"]
        features = prediction_result["features"]

        total_subscription = features["Total"]

        score = 0

        # ==========================================
        # Predicted Listing Gain
        # ==========================================

        if prediction >= 40:
            score += 5
        elif prediction >= 25:
            score += 4
        elif prediction >= 15:
            score += 3
        elif prediction >= 5:
            score += 2
        else:
            score += 1

        # ==========================================
        # Dynamic ICI
        # ==========================================

        if ici >= 80:
            score += 3
        elif ici >= 60:
            score += 2
        elif ici >= 40:
            score += 1

        # ==========================================
        # Model Confidence
        # ==========================================

        if confidence >= 95:
            score += 3
        elif confidence >= 90:
            score += 2
        elif confidence >= 80:
            score += 1

        # ==========================================
        # GMP
        # ==========================================

        if gmp >= 50:
            score += 3
        elif gmp >= 25:
            score += 2
        elif gmp >= 10:
            score += 1

        # ==========================================
        # Total Subscription
        # ==========================================

        if total_subscription >= 100:
            score += 3
        elif total_subscription >= 50:
            score += 2
        elif total_subscription >= 20:
            score += 1

        # ==========================================
        # FINAL DECISION
        # ==========================================

        if score >= 14:

            recommendation = "🟢 STRONG BUY"
            risk = "LOW"

        elif score >= 11:

            recommendation = "🟢 BUY"
            risk = "LOW"

        elif score >= 8:

            recommendation = "🟡 WATCH"
            risk = "MEDIUM"

        else:

            recommendation = "🔴 HOLD"
            risk = "HIGH"

        explanation = [

            f"Predicted Listing Gain : {prediction:.2f}%",
            f"Dynamic ICI : {ici}",
            f"Model Confidence : {confidence}%",
            f"Current GMP : {gmp}",
            f"Total Subscription : {total_subscription}",
            f"Risk Level : {risk}"

        ]

        return {

            "recommendation": recommendation,
            "risk": risk,
            "score": score,
            "prediction": prediction,
            "confidence": confidence,
            "ici": ici,
            "gmp": gmp,
            "explanation": explanation

        }