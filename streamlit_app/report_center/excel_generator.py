"""
excel_generator.py

Professional Excel Generator
for IPOVision AI
"""

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill


class ExcelGenerator:

    def __init__(self):

        self.header_fill = PatternFill(
            fill_type="solid",
            start_color="2563EB",
            end_color="2563EB"
        )

        self.header_font = Font(
            color="FFFFFF",
            bold=True
        )

    # =====================================================
    # HEADER STYLE
    # =====================================================

    def style_header(self, worksheet):

        for cell in worksheet[1]:

            cell.fill = self.header_fill

            cell.font = self.header_font

    # =====================================================
    # GENERATE EXCEL
    # =====================================================

    def generate(self, report, output_path):

        wb = Workbook()

        # =====================================================
        # SUMMARY SHEET
        # =====================================================

        ws = wb.active

        ws.title = "Summary"

        ws.append(["Field", "Value"])

        summary_rows = [

            ("Generated Time", report["generated_time"]),

            ("Prediction (%)", report["prediction"]),

            ("Model Confidence (%)", report["confidence"]),

            ("Dynamic ICI", report["ici"]),

            ("Current GMP", report["gmp"]),

            ("Recommendation", report["recommendation"])

        ]

        for row in summary_rows:

            ws.append(row)

        self.style_header(ws)

        # =====================================================
        # FEATURES SHEET
        # =====================================================

        ws2 = wb.create_sheet("Prediction Features")

        ws2.append(["Feature", "Value"])

        for key, value in report["features"].items():

            ws2.append([key, value])

        self.style_header(ws2)

        # =====================================================
        # EXECUTIVE SHEET
        # =====================================================

        ws3 = wb.create_sheet("Executive Summary")

        ws3.append(["Section", "Details"])

        ws3.append([
            "Overview",
            "Professional AI-generated IPO investment report."
        ])

        ws3.append([
            "Prediction",
            f"Expected Listing Gain: {report['prediction']:.2f}%"
        ])

        ws3.append([
            "Recommendation",
            report["recommendation"]
        ])

        ws3.append([
            "Dynamic ICI",
            report["ici"]
        ])

        ws3.append([
            "Model Confidence",
            f"{report['confidence']:.2f}%"
        ])

        ws3.append([
            "Disclaimer",
            "Generated using IPOVision AI. Not financial advice."
        ])

        self.style_header(ws3)

        # =====================================================
        # AUTO WIDTH
        # =====================================================

        for sheet in wb.worksheets:

            for column in sheet.columns:

                max_length = 0

                column_letter = column[0].column_letter

                for cell in column:

                    try:

                        if len(str(cell.value)) > max_length:

                            max_length = len(str(cell.value))

                    except Exception:

                        pass

                adjusted_width = max_length + 4

                sheet.column_dimensions[column_letter].width = adjusted_width

        # =====================================================
        # SAVE
        # =====================================================

        wb.save(output_path)

        return output_path