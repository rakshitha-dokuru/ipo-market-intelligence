"""
csv_export.py

Professional CSV Export
for IPOVision AI
"""

import pandas as pd


class CSVExporter:

    def __init__(self):
        pass

    # =====================================================
    # GENERATE CSV
    # =====================================================

    def generate(self, report, output_path):

        rows = []

        # -------------------------------------------------
        # REPORT SUMMARY
        # -------------------------------------------------

        rows.append({
            "Section": "Summary",
            "Field": "Generated Time",
            "Value": report["generated_time"]
        })

        rows.append({
            "Section": "Summary",
            "Field": "Prediction (%)",
            "Value": report["prediction"]
        })

        rows.append({
            "Section": "Summary",
            "Field": "Confidence (%)",
            "Value": report["confidence"]
        })

        rows.append({
            "Section": "Summary",
            "Field": "Dynamic ICI",
            "Value": report["ici"]
        })

        rows.append({
            "Section": "Summary",
            "Field": "Current GMP",
            "Value": report["gmp"]
        })

        rows.append({
            "Section": "Summary",
            "Field": "Recommendation",
            "Value": report["recommendation"]
        })

        # -------------------------------------------------
        # INPUT FEATURES
        # -------------------------------------------------

        for feature, value in report["features"].items():

            rows.append({

                "Section": "Prediction Features",

                "Field": feature,

                "Value": value

            })

        # -------------------------------------------------
        # CREATE DATAFRAME
        # -------------------------------------------------

        df = pd.DataFrame(rows)

        # -------------------------------------------------
        # SAVE
        # -------------------------------------------------

        df.to_csv(

            output_path,

            index=False

        )

        return output_path