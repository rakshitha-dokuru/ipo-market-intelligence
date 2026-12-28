"""
pdf_generator.py

Professional PDF Generator
for IPOVision AI
"""

import os
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


class PDFGenerator:

    def __init__(self):

        self.styles = getSampleStyleSheet()

    # =====================================================
    # GENERATE PDF
    # =====================================================

    def generate(self, report, output_path):

        doc = SimpleDocTemplate(output_path)

        elements = []

        title_style = self.styles["Title"]
        heading_style = self.styles["Heading2"]
        normal_style = self.styles["BodyText"]

        # =====================================================
        # COVER
        # =====================================================

        elements.append(
            Paragraph(
                "IPOVision AI",
                title_style
            )
        )

        elements.append(
            Paragraph(
                "Professional Investment Report",
                heading_style
            )
        )

        elements.append(Spacer(1, 20))

        # =====================================================
        # REPORT DETAILS
        # =====================================================

        details = [

            ["Generated On", report["generated_time"]],

            ["Prediction",
             f'{report["prediction"]:.2f}%'],

            ["Model Confidence",
             f'{report["confidence"]:.2f}%'],

            ["Dynamic ICI",
             f'{report["ici"]:.2f}'],

            ["Current GMP",
             f'{report["gmp"]:.2f}'],

            ["Recommendation",
             report["recommendation"]]

        ]

        table = Table(details, colWidths=[180, 250])

        table.setStyle(

            TableStyle([

                ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#2563EB")),

                ("TEXTCOLOR", (0,0), (-1,0), colors.white),

                ("GRID", (0,0), (-1,-1), 0.5, colors.grey),

                ("BOX", (0,0), (-1,-1), 1, colors.black),

                ("BACKGROUND", (0,1), (-1,-1), colors.whitesmoke),

                ("BOTTOMPADDING", (0,0), (-1,-1), 8)

            ])

        )

        elements.append(table)

        elements.append(Spacer(1, 20))

        # =====================================================
        # FEATURES
        # =====================================================

        elements.append(

            Paragraph(

                "Prediction Inputs",

                heading_style

            )

        )

        feature_rows = [["Feature", "Value"]]

        for key, value in report["features"].items():

            feature_rows.append([

                str(key),

                str(value)

            ])

        feature_table = Table(

            feature_rows,

            colWidths=[220, 180]

        )

        feature_table.setStyle(

            TableStyle([

                ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#2563EB")),

                ("TEXTCOLOR", (0,0), (-1,0), colors.white),

                ("GRID", (0,0), (-1,-1), 0.5, colors.grey),

                ("BOX", (0,0), (-1,-1), 1, colors.black),

                ("BOTTOMPADDING", (0,0), (-1,-1), 8)

            ])

        )

        elements.append(feature_table)

        elements.append(Spacer(1, 20))

        # =====================================================
        # EXECUTIVE SUMMARY
        # =====================================================

        elements.append(

            Paragraph(

                "Executive Summary",

                heading_style

            )

        )

        summary = f"""
The IPOVision AI platform predicts an expected
listing gain of <b>{report['prediction']:.2f}%</b>
with a model confidence of
<b>{report['confidence']:.2f}%</b>.

The Dynamic Investor Confidence Index (ICI)
is <b>{report['ici']:.2f}</b>.

Based on the integrated AI decision engine,
the final recommendation is:

<b>{report['recommendation']}</b>.
"""

        elements.append(

            Paragraph(

                summary,

                normal_style

            )

        )

        elements.append(Spacer(1, 20))

        # =====================================================
        # DISCLAIMER
        # =====================================================

        elements.append(

            Paragraph(

                "Disclaimer",

                heading_style

            )

        )

        disclaimer = """
This report has been generated automatically
by IPOVision AI.

The predictions are based on historical IPO
data and machine learning models.

This report should be considered an analytical
decision-support tool and should not be treated
as guaranteed financial advice.
"""

        elements.append(

            Paragraph(

                disclaimer,

                normal_style

            )

        )

        # =====================================================
        # BUILD PDF
        # =====================================================

        doc.build(elements)

        return output_path