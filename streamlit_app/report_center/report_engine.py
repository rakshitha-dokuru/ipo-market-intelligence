"""
report_engine.py

Central Report Engine
for IPOVision AI

Collects information from all modules
through Streamlit Session State.
"""

from datetime import datetime


class ReportEngine:

    def __init__(self):

        self.generated_time = datetime.now().strftime(
            "%d %B %Y | %I:%M %p"
        )

    # =====================================================
    # BUILD REPORT
    # =====================================================

    def build_report(self, session_state):

        prediction = session_state.get(
            "prediction_result",
            {}
        )

        recommendation = session_state.get(
            "recommendation",
            "N/A"
        )

        report = {

            # ------------------------------------------------
            # GENERAL
            # ------------------------------------------------

            "generated_time": self.generated_time,

            # ------------------------------------------------
            # PREDICTION
            # ------------------------------------------------

            "prediction":
                prediction.get("prediction", 0),

            "confidence":
                prediction.get("confidence", 0),

            "ici":
                prediction.get("ici", 50),

            "gmp":
                prediction.get("gmp", 0),

            "features":
                prediction.get("features", {}),

            # ------------------------------------------------
            # RECOMMENDATION
            # ------------------------------------------------

            "recommendation":
                recommendation,

            "investment_grade":
                session_state.get(
                    "investment_grade",
                    "N/A"
                ),

            "investment_score":
                session_state.get(
                    "investment_score",
                    0
                ),

            # ------------------------------------------------
            # DYNAMIC ICI
            # ------------------------------------------------

            "dynamic_ici":
                session_state.get(
                    "dynamic_ici_summary",
                    {}
                ),

            # ------------------------------------------------
            # EXPLAINABILITY
            # ------------------------------------------------

            "explainability":
                session_state.get(
                    "explainability",
                    {}
                ),

            # ------------------------------------------------
            # GMP BENCHMARK
            # ------------------------------------------------

            "gmp_summary":
                session_state.get(
                    "gmp_summary",
                    {}
                ),

            # ------------------------------------------------
            # MODEL PERFORMANCE
            # ------------------------------------------------

            "model_summary":
                session_state.get(
                    "model_summary",
                    {}
                )

        }

        return report

    # =====================================================
    # EXECUTIVE SUMMARY
    # =====================================================

    def executive_summary(self, report):

        return {

            "Prediction":
                report["prediction"],

            "Confidence":
                report["confidence"],

            "Recommendation":
                report["recommendation"],

            "Investment Grade":
                report["investment_grade"],

            "Investment Score":
                report["investment_score"],

            "Dynamic ICI":
                report["ici"]

        }