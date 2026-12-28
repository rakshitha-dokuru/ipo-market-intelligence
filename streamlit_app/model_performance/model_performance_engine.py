import numpy as np
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

from core.dataset_manager import DatasetManager
from core.model_manager import ModelManager


class ModelPerformanceEngine:

    def __init__(self, base_dir):

        self.dataset_manager = DatasetManager(base_dir)

        self.model_manager = ModelManager(base_dir)

        self.df = None
        self.predictions = None

        self._load()

    # =====================================================
    # LOAD DATA
    # =====================================================

    def _load(self):

        self.df = self.dataset_manager.load_ipo_dataset()

    # =====================================================
    # GENERATE PREDICTIONS
    # =====================================================

    def generate_predictions(self):

        X, y = self.dataset_manager.get_training_data()

        prediction = self.model_manager.predict_dataframe(X)

        self.predictions = X.copy()

        self.predictions["Actual"] = y.values

        self.predictions["Prediction"] = prediction

        self.predictions["Residual"] = (
            self.predictions["Actual"]
            - self.predictions["Prediction"]
        )

        return self.predictions

    # =====================================================
    # METRICS
    # =====================================================

    def calculate_metrics(self):

        if self.predictions is None:

            self.generate_predictions()

        actual = self.predictions["Actual"]

        prediction = self.predictions["Prediction"]

        metrics = {

            "MAE": mean_absolute_error(
                actual,
                prediction
            ),

            "RMSE": np.sqrt(
                mean_squared_error(
                    actual,
                    prediction
                )
            ),

            "R2": r2_score(
                actual,
                prediction
            ),

            "Samples": len(actual),

            "Features": len(
                self.dataset_manager.get_training_data()[0].columns
            )

        }

        return metrics

    # =====================================================
    # FEATURE IMPORTANCE
    # =====================================================

    def feature_importance(self):

        return self.model_manager.feature_importance()

    # =====================================================
    # SUMMARY
    # =====================================================

    def executive_summary(self):

        return {

            "metrics": self.calculate_metrics(),

            "predictions": self.predictions,

            "importance": self.feature_importance()

        }