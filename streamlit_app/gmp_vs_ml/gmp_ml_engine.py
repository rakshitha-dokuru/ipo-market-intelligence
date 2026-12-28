import numpy as np
import pandas as pd

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

from core.dataset_manager import DatasetManager
from core.model_manager import ModelManager
from core.feature_manager import FeatureManager


class GMPMLEngine:

    def __init__(self, base_dir):

        self.dataset_manager = DatasetManager(base_dir)

        self.model_manager = ModelManager(base_dir)

        self.df = None

        self.results = None

    # =====================================================
    # LOAD DATASET
    # =====================================================

    def load_dataset(self):

        if self.df is None:

            self.df = self.dataset_manager.load_ipo_dataset()

        return self.df.copy()

    # =====================================================
    # GENERATE PREDICTIONS
    # =====================================================

    def generate_predictions(self):

        df = self.load_dataset().copy()

# =====================================================
# CREATE MISSING FEATURES IF NECESSARY
# =====================================================

# Historical dataset does not contain Dynamic ICI.
# Use a neutral value for offline evaluation.

        if "ICI_v2" not in df.columns:
            df["ICI_v2"] = 50.0

# Historical dataset stores the grey market information
# under a different column name.

        if "GMP_Proxy" not in df.columns:

            if "Current Gains" in df.columns:
                df["GMP_Proxy"] = df["Current Gains"]

            elif "Current Gain" in df.columns:
                df["GMP_Proxy"] = df["Current Gain"]

            else:
                raise ValueError(
                    "Neither 'GMP_Proxy' nor 'Current Gains' exists in the dataset."
                )

        X = df[
            FeatureManager.get_features()
        ]

        y_true = df[
            FeatureManager.TARGET
        ]

        ml_prediction = self.model_manager.predict_dataframe(X)

        gmp_prediction = df["GMP_Proxy"]

        result = pd.DataFrame({

            "Actual": y_true,

            "ML Prediction": ml_prediction,

            "GMP Prediction": gmp_prediction

        })

        result["ML Error"] = (

            result["Actual"] -

            result["ML Prediction"]

        ).abs()

        result["GMP Error"] = (

            result["Actual"] -

            result["GMP Prediction"]

        ).abs()

        result["Winner"] = np.where(

            result["ML Error"] < result["GMP Error"],

            "ML",

            np.where(

                result["ML Error"] >

                result["GMP Error"],

                "GMP",

                "Tie"

            )

        )

        self.results = result

        return result

    # =====================================================
    # METRICS
    # =====================================================

    def calculate_metrics(self):

        if self.results is None:

            self.generate_predictions()

        df = self.results

        actual = df["Actual"]

        ml = df["ML Prediction"]

        gmp = df["GMP Prediction"]

        metrics = {

            "ML MAE": round(

                mean_absolute_error(

                    actual,

                    ml

                ),

                2

            ),

            "GMP MAE": round(

                mean_absolute_error(

                    actual,

                    gmp

                ),

                2

            ),

            "ML RMSE": round(

                np.sqrt(

                    mean_squared_error(

                        actual,

                        ml

                    )

                ),

                2

            ),

            "GMP RMSE": round(

                np.sqrt(

                    mean_squared_error(

                        actual,

                        gmp

                    )

                ),

                2

            ),

            "ML R²": round(

                r2_score(

                    actual,

                    ml

                ),

                4

            ),

            "GMP R²": round(

                r2_score(

                    actual,

                    gmp

                ),

                4

            )

        }

        return metrics

    # =====================================================
    # WINNER ANALYSIS
    # =====================================================

    def winner_analysis(self):

        if self.results is None:

            self.generate_predictions()

        counts = self.results["Winner"].value_counts()

        total = len(self.results)

        ml = int(counts.get("ML", 0))

        gmp = int(counts.get("GMP", 0))

        tie = int(counts.get("Tie", 0))

        return {

            "Total": total,

            "ML": ml,

            "GMP": gmp,

            "Tie": tie,

            "ML %": round(

                ml * 100 / total,

                2

            ),

            "GMP %": round(

                gmp * 100 / total,

                2

            ),

            "Tie %": round(

                tie * 100 / total,

                2

            )

        }

    # =====================================================
    # EXECUTIVE SUMMARY
    # =====================================================

    def executive_summary(self):

        metrics = self.calculate_metrics()

        winners = self.winner_analysis()

        if metrics["ML MAE"] < metrics["GMP MAE"]:

            recommendation = "Machine Learning"

        else:

            recommendation = "Grey Market Premium"

        return {

            "metrics": metrics,

            "winner": winners,

            "recommendation": recommendation,

            "predictions": self.results

        }