import os
import json
import pandas as pd

from core.model_manager import ModelManager


class PredictionEngine:

    def __init__(self, base_dir):

        self.base_dir = base_dir

        # Centralized Model Manager
        self.model_manager = ModelManager(base_dir)

    # =====================================================
    # LOAD LATEST DYNAMIC ICI
    # =====================================================

    def load_dynamic_ici(self):

        ici_path = os.path.join(

            self.base_dir,

            "data",

            "dynamic_ici.json"

        )

        try:

            with open(ici_path, "r") as f:

                return float(

                    json.load(f)["ici"]

                )

        except:

            return 50.0

    # =====================================================
    # INPUT VALIDATION
    # =====================================================

    def validate_inputs(

        self,

        qib,
        hni,
        rii,
        total,
        issue_size,
        offer_price,
        current_gmp

    ):

        values = [

            qib,
            hni,
            rii,
            total,
            issue_size,
            offer_price,
            current_gmp

        ]

        for value in values:

            if value < 0:

                raise ValueError(

                    "Negative values are not allowed."

                )

    # =====================================================
    # FEATURE VECTOR
    # =====================================================

    def prepare_features(

        self,

        qib,
        hni,
        rii,
        total,
        issue_size,
        offer_price,
        current_gmp

    ):

        ici = self.load_dynamic_ici()

        return {

            "QIB": qib,

            "HNI": hni,

            "RII": rii,

            "Total": total,

            "Issue_Size(crores)": issue_size,

            "Offer Price": offer_price,

            "ICI_v2": ici,

            "GMP_Proxy": current_gmp

        }

    # =====================================================
    # MODEL CONFIDENCE
    # =====================================================

    def calculate_confidence(

        self,

        prediction

    ):

        prediction = abs(prediction)

        if prediction >= 50:
            return 96

        elif prediction >= 35:
            return 93

        elif prediction >= 20:
            return 90

        elif prediction >= 10:
            return 85

        elif prediction >= 0:
            return 78

        return 70

    # =====================================================
    # PREDICTION
    # =====================================================

    def predict(

        self,

        qib,
        hni,
        rii,
        total,
        issue_size,
        offer_price,
        current_gmp

    ):

        self.validate_inputs(

            qib,
            hni,
            rii,
            total,
            issue_size,
            offer_price,
            current_gmp

        )

        feature_dict = self.prepare_features(

            qib,
            hni,
            rii,
            total,
            issue_size,
            offer_price,
            current_gmp

        )

        prediction = self.model_manager.predict(

            feature_dict

        )

        confidence = self.calculate_confidence(

            prediction

        )

        result = {

            "prediction": prediction,

            "confidence": confidence,

            "ici": round(

                feature_dict["ICI_v2"],

                2

            ),

            "gmp": current_gmp,

            "features": feature_dict

        }

        return result