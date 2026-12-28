"""
model_manager.py

Central Model Manager for IPOVision AI

Responsibilities
----------------
• Load Hybrid RF model
• Load Scaler
• Single prediction
• Batch prediction
• Model metadata
"""

import os
import joblib
import pandas as pd

from core.feature_manager import FeatureManager


class ModelManager:

    def __init__(self, base_dir):

        self.base_dir = base_dir

        self.model = None

        self.scaler = None

        self._load()

    # =====================================================
    # LOAD MODEL
    # =====================================================

    def _load(self):

        model_path = os.path.join(
            self.base_dir,
            "models",
            FeatureManager.HYBRID_MODEL
        )

        scaler_path = os.path.join(
            self.base_dir,
            "models",
            FeatureManager.SCALER
        )

        self.model = joblib.load(model_path)

        self.scaler = joblib.load(scaler_path)

    # =====================================================
    # PREPARE FEATURES
    # =====================================================

    def prepare_features(self, feature_dataframe):

        if isinstance(feature_dataframe, dict):

            feature_dataframe = pd.DataFrame([feature_dataframe])

        feature_dataframe = feature_dataframe[
            FeatureManager.get_features()
        ]

        scaled = self.scaler.transform(feature_dataframe)

        return scaled

    # =====================================================
    # SINGLE PREDICTION
    # =====================================================

    def predict(self, feature_input):

        scaled = self.prepare_features(feature_input)

        prediction = self.model.predict(scaled)[0]

        return round(float(prediction), 2)

    # =====================================================
    # DATAFRAME PREDICTION
    # =====================================================

    def predict_dataframe(self, dataframe):

        scaled = self.prepare_features(dataframe)

        prediction = self.model.predict(scaled)

        return prediction

    # =====================================================
    # FEATURE IMPORTANCE
    # =====================================================

    def feature_importance(self):

        return pd.DataFrame({

            "Feature": FeatureManager.get_features(),

            "Importance": self.model.feature_importances_

        }).sort_values(

            "Importance",

            ascending=False

        ).reset_index(drop=True)

    # =====================================================
    # MODEL INFORMATION
    # =====================================================

    def model_summary(self):

        return {

            "Model": "Hybrid Random Forest",

            "Framework": "Scikit-Learn",

            "Features": self.model.n_features_in_,

            "Feature Names": FeatureManager.get_features(),

            "Target": FeatureManager.get_target()

        }

    # =====================================================
    # MODEL OBJECT
    # =====================================================

    def get_model(self):

        return self.model

    # =====================================================
    # SCALER OBJECT
    # =====================================================

    def get_scaler(self):

        return self.scaler