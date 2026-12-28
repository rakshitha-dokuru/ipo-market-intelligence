"""
feature_manager.py

Central Feature Manager for IPOVision AI

This file acts as the single source of truth for:

• Machine Learning Features
• Target Variable
• Dataset Names
• Model Names
• Engineered Features
• Validation Utilities

Every module in the project should import
definitions from this file instead of
hardcoding column names.
"""


class FeatureManager:

    # =====================================================
    # ORIGINAL DATASET FEATURES
    # =====================================================

    BASE_FEATURES = [

        "QIB",

        "HNI",

        "RII",

        "Total",

        "Issue_Size(crores)",

        "Offer Price"

    ]

    # =====================================================
    # ENGINEERED FEATURES
    # =====================================================

    ENGINEERED_FEATURES = [

        "ICI_v2",

        "GMP_Proxy"

    ]

    # =====================================================
    # COMPLETE FEATURE SET
    # =====================================================

    FEATURES = BASE_FEATURES + ENGINEERED_FEATURES

    # =====================================================
    # TARGET COLUMN
    # =====================================================

    TARGET = "Listing Gain"

    # =====================================================
    # DATASET FILES
    # =====================================================

    IPO_DATASET = "ipo_cleaned.csv"

    GMP_DATASET = "gmp_dataset.csv"

    # =====================================================
    # MODEL FILES
    # =====================================================

    HYBRID_MODEL = "hybrid_rf.pkl"

    SCALER = "scaler.pkl"

    # =====================================================
    # FEATURE METHODS
    # =====================================================

    @classmethod
    def get_features(cls):

        return cls.FEATURES.copy()

    @classmethod
    def get_base_features(cls):

        return cls.BASE_FEATURES.copy()

    @classmethod
    def get_engineered_features(cls):

        return cls.ENGINEERED_FEATURES.copy()

    @classmethod
    def get_target(cls):

        return cls.TARGET

    @classmethod
    def feature_count(cls):

        return len(cls.FEATURES)

    # =====================================================
    # VALIDATION
    # =====================================================

    @classmethod
    def validate_dataframe(cls, dataframe):

        """
        Validate ONLY the original dataset columns.

        Engineered features (ICI_v2 and GMP_Proxy)
        are created automatically by DatasetManager,
        so they are intentionally excluded here.
        """

        missing = []

        for column in cls.BASE_FEATURES:

            if column not in dataframe.columns:

                missing.append(column)

        if cls.TARGET not in dataframe.columns:

            missing.append(cls.TARGET)

        return missing

    # =====================================================
    # ENGINEERED FEATURE CHECK
    # =====================================================

    @classmethod
    def has_engineered_features(cls, dataframe):

        return all(

            column in dataframe.columns

            for column in cls.ENGINEERED_FEATURES

        )

    # =====================================================
    # DATASET SUMMARY
    # =====================================================

    @classmethod
    def summary(cls):

        return {

            "Base Features": cls.BASE_FEATURES,

            "Engineered Features": cls.ENGINEERED_FEATURES,

            "Total Features": len(cls.FEATURES),

            "Target": cls.TARGET,

            "Model": cls.HYBRID_MODEL

        }