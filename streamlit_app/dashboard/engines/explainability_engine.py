import os
import shap
import pandas as pd
import plotly.express as px
import numpy as np
from core.model_manager import ModelManager

class ExplainabilityEngine:

    def __init__(self, base_dir):

        self.base_dir = base_dir

        self.model_manager = ModelManager(base_dir)

        self.model = self.model_manager.model

        self.scaler = self.model_manager.scaler

        self.explainer = shap.TreeExplainer(
            self.model
        )
    # =====================================================
    # LOAD MODEL
    # =====================================================


    # =====================================================
    # PREPARE INPUT
    # =====================================================

    def prepare_input(self, feature_dataframe):

        scaled = self.scaler.transform(feature_dataframe)

        return pd.DataFrame(
            scaled,
            columns=feature_dataframe.columns
        )

    # =====================================================
    # SHAP VALUES
    # =====================================================

    def shap_values(self, feature_dataframe):

        X = self.prepare_input(feature_dataframe)

        values = self.explainer.shap_values(X)

        if isinstance(values, list):
            values = values[0]

        values = np.asarray(values)

        return X, values

    # =====================================================
    # FEATURE IMPORTANCE
    # =====================================================

    def feature_importance(self, feature_dataframe):

        X, shap_values = self.shap_values(feature_dataframe)

        feature_values = feature_dataframe.iloc[0]

        rows = []

        for feature, shap_value in zip(X.columns, shap_values[0]):

            direction = (
                "⬆ Increased Prediction"
                if shap_value >= 0
                else "⬇ Decreased Prediction"
            )

            rows.append({

                "Feature": feature,

                "Value": round(float(feature_values[feature]), 4),

                "SHAP": round(float(abs(shap_value)), 6),

                "Raw_SHAP": round(float(shap_value), 6),

                "Direction": direction

            })

        importance_df = pd.DataFrame(rows)

        importance_df = importance_df.sort_values(

            "SHAP",

            ascending=False

        ).reset_index(drop=True)

        return importance_df

    # =====================================================
    # PLOTLY CHART
    # =====================================================

    def feature_chart(self, feature_dataframe):

        df = self.feature_importance(feature_dataframe)

        fig = px.bar(

            df,

            x="SHAP",

            y="Feature",

            orientation="h",

            color="SHAP",

            color_continuous_scale="Blues"

        )

        fig.update_layout(

            template="plotly_white",

            height=500,

            title="SHAP Feature Contribution",

            yaxis=dict(categoryorder="total ascending")

        )

        return fig

    # =====================================================
    # POSITIVE CONTRIBUTORS
    # =====================================================

    def positive_contributors(self, feature_dataframe):

        df = self.feature_importance(feature_dataframe)

        return (
            df[df["Raw_SHAP"] > 0]
            .sort_values("SHAP", ascending=False)
            .reset_index(drop=True)
        )

    # =====================================================
    # NEGATIVE CONTRIBUTORS
    # =====================================================

    def negative_contributors(self, feature_dataframe):

        df = self.feature_importance(feature_dataframe)

        return (
            df[df["Raw_SHAP"] < 0]
            .sort_values("SHAP", ascending=False)
            .reset_index(drop=True)
        )

    # =====================================================
    # TOP FEATURES
    # =====================================================

    def top_features(self, feature_dataframe, top_n=3):

        df = self.feature_importance(feature_dataframe)

        return df.head(top_n)
    # =====================================================
    # EXECUTIVE SUMMARY
    # =====================================================

    def executive_summary(self, feature_dataframe):

        top = self.top_features(feature_dataframe, 3)

        lines = []

        for _, row in top.iterrows():

            lines.append(

                f"• {row['Feature']} ({row['Direction']})"

            )

        return f"""
The Hybrid Random Forest model generated this prediction by
primarily considering the following factors:

{chr(10).join(lines)}

These variables contributed the strongest influence on the
estimated IPO listing gain according to SHAP values.
"""