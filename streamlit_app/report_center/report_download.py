"""
report_download.py

Professional Report Download Center
for IPOVision AI
"""

import os
import streamlit as st

from report_center.pdf_generator import PDFGenerator
from report_center.excel_generator import ExcelGenerator
from report_center.csv_export import CSVExporter


class ReportDownload:

    def __init__(self):

        self.pdf = PDFGenerator()

        self.excel = ExcelGenerator()

        self.csv = CSVExporter()

    # =====================================================
    # DOWNLOAD CENTER
    # =====================================================

    def render(self, report):

        st.markdown(
            '<div class="section-title">📥 Report Downloads</div>',
            unsafe_allow_html=True
        )

        output_dir = "generated_reports"

        os.makedirs(
            output_dir,
            exist_ok=True
        )

        pdf_path = os.path.join(
            output_dir,
            "IPOVision_AI_Report.pdf"
        )

        excel_path = os.path.join(
            output_dir,
            "IPOVision_AI_Report.xlsx"
        )

        csv_path = os.path.join(
            output_dir,
            "IPOVision_AI_Report.csv"
        )

        # ---------------------------------------------------
        # GENERATE REPORTS
        # ---------------------------------------------------

        self.pdf.generate(
            report,
            pdf_path
        )

        self.excel.generate(
            report,
            excel_path
        )

        self.csv.generate(
            report,
            csv_path
        )

        st.success(
            "✅ Reports generated successfully."
        )

        c1, c2, c3 = st.columns(3)

        # ---------------------------------------------------
        # PDF
        # ---------------------------------------------------

        with c1:

            with open(pdf_path, "rb") as f:

                st.download_button(

                    label="📄 Download PDF",

                    data=f,

                    file_name="IPOVision_AI_Report.pdf",

                    mime="application/pdf"

                )

        # ---------------------------------------------------
        # EXCEL
        # ---------------------------------------------------

        with c2:

            with open(excel_path, "rb") as f:

                st.download_button(

                    label="📊 Download Excel",

                    data=f,

                    file_name="IPOVision_AI_Report.xlsx",

                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"

                )

        # ---------------------------------------------------
        # CSV
        # ---------------------------------------------------

        with c3:

            with open(csv_path, "rb") as f:

                st.download_button(

                    label="📑 Download CSV",

                    data=f,

                    file_name="IPOVision_AI_Report.csv",

                    mime="text/csv"

                )

        st.info(
            """
The generated reports include:

• Prediction Summary

• Dynamic ICI

• Recommendation

• Input Features

• Executive AI Report

These reports can be used for documentation,
presentation, and further analysis.
"""
        )