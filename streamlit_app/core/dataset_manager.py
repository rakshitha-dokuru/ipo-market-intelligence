"""
dataset_manager.py

Central Dataset Manager for IPOVision AI

Responsibilities
----------------
• Load IPO dataset
• Load GMP dataset
• Validate datasets
• Automatically generate engineered features
• Provide ML-ready datasets
"""

import os
import pandas as pd

from core.feature_manager import FeatureManager


class DatasetManager:

    def __init__(self, base_dir):

        self.base_dir = base_dir

        self.data_dir = os.path.join(
            base_dir,
            "data",
            "processed"
        )

        self._ipo_dataset = None
        self._gmp_dataset = None

    # =====================================================
    # LOAD IPO DATASET
    # =====================================================

    def load_ipo_dataset(self):

        if self._ipo_dataset is None:

            file_path = os.path.join(
                self.data_dir,
                FeatureManager.IPO_DATASET
            )

            df = pd.read_csv(file_path)

            df = self._prepare_dataset(df)

            self._ipo_dataset = df

        return self._ipo_dataset.copy()

    # =====================================================
    # LOAD GMP DATASET
    # =====================================================

    def load_gmp_dataset(self):

        if self._gmp_dataset is None:

            file_path = os.path.join(
                self.data_dir,
                FeatureManager.GMP_DATASET
            )

            self._gmp_dataset = pd.read_csv(file_path)

        return self._gmp_dataset.copy()

    # =====================================================
    # PREPARE DATASET
    # =====================================================

    def _prepare_dataset(self, df):

        # ------------------------------
        # Dynamic ICI
        # ------------------------------

        if "ICI_v2" not in df.columns:

            df["ICI_v2"] = 50.0

        # ------------------------------
        # GMP Proxy
        # ------------------------------

        if "GMP_Proxy" not in df.columns:

            if "Current Gains" in df.columns:

                df["GMP_Proxy"] = df["Current Gains"]

            elif "Current Gain" in df.columns:

                df["GMP_Proxy"] = df["Current Gain"]

            elif "CMP(NSE)" in df.columns:

                df["GMP_Proxy"] = (
                    df["CMP(NSE)"] -
                    df["Offer Price"]
                )

            else:

                df["GMP_Proxy"] = 0.0

        return df

    # =====================================================
    # TRAINING DATA
    # =====================================================

    def get_training_data(self):

        df = self.load_ipo_dataset()

        X = df[
            FeatureManager.get_features()
        ]

        y = df[
            FeatureManager.get_target()
        ]

        return X.copy(), y.copy()

    # =====================================================
    # DATASET VALIDATION
    # =====================================================

    def validate_dataset(self):

        df = self.load_ipo_dataset()

        return FeatureManager.validate_dataframe(df)

    # =====================================================
    # DATASET SUMMARY
    # =====================================================

    def dataset_summary(self):

        df = self.load_ipo_dataset()

        return {

            "Rows": len(df),

            "Columns": len(df.columns),

            "Features": FeatureManager.feature_count(),

            "Target": FeatureManager.get_target()

        }

    # =====================================================
    # COLUMN LIST
    # =====================================================

    def columns(self):

        return list(
            self.load_ipo_dataset().columns
        )

    # =====================================================
    # FEATURE DATAFRAME
    # =====================================================

    def get_feature_dataframe(self):

        df = self.load_ipo_dataset()

        return df[
            FeatureManager.get_features()
        ].copy()

    # =====================================================
    # TARGET SERIES
    # =====================================================

    def get_target_series(self):

        df = self.load_ipo_dataset()

        return df[
            FeatureManager.get_target()
        ].copy()