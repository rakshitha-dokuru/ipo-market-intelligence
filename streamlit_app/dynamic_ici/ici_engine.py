import json
import os
import pandas as pd


class DynamicICIEngine:

    def __init__(self, base_dir):

        self.base_dir = base_dir

        self.data_dir = os.path.join(
            base_dir,
            "data"
        )

    # ==========================================================
    # LOAD JSON
    # ==========================================================

    def _load_json(self, filename, default):

        file_path = os.path.join(
            self.data_dir,
            filename
        )

        try:

            with open(file_path, "r") as f:

                return json.load(f)

        except:

            return default

    # ==========================================================
    # LOAD CURRENT ICI
    # ==========================================================

    def load_current_ici(self):

        data = self._load_json(

            "dynamic_ici.json",

            {"ici": 50.0}

        )

        return float(data.get("ici", 50.0))

    # ==========================================================
    # NEWS SENTIMENT
    # ==========================================================

    def load_news_sentiment(self):

        data = self._load_json(

            "news_sentiment.json",

            {"sentiment_score": 60}

        )

        return float(

            data.get(

                "sentiment_score",

                60

            )

        )

    # ==========================================================
    # SOCIAL SENTIMENT
    # ==========================================================

    def load_social_sentiment(self):

        data = self._load_json(

            "social_sentiment.json",

            {"sentiment_score": 55}

        )

        return float(

            data.get(

                "sentiment_score",

                55

            )

        )

    # ==========================================================
    # COMPONENT SCORES
    # ==========================================================

    def component_scores(self):

        news = self.load_news_sentiment()

        social = self.load_social_sentiment()

        ici = self.load_current_ici()

        gmp = min(

            ici + 8,

            100

        )

        subscription = min(

            ici + 2,

            100

        )

        market = max(

            ici - 5,

            0

        )

        return {

            "News Sentiment": round(news, 2),

            "Social Sentiment": round(social, 2),

            "GMP Score": round(gmp, 2),

            "Subscription Score": round(subscription, 2),

            "Market Score": round(market, 2)

        }

    # ==========================================================
    # MARKET STATUS
    # ==========================================================

    def market_status(self):

        ici = self.load_current_ici()

        if ici >= 80:

            return "Very Bullish"

        elif ici >= 65:

            return "Bullish"

        elif ici >= 50:

            return "Neutral"

        elif ici >= 35:

            return "Bearish"

        return "Very Bearish"

    # ==========================================================
    # CONFIDENCE
    # ==========================================================

    def confidence_level(self):

        ici = self.load_current_ici()

        if ici >= 80:

            return 95

        elif ici >= 65:

            return 90

        elif ici >= 50:

            return 82

        elif ici >= 35:

            return 70

        return 60

    # ==========================================================
    # TREND
    # ==========================================================

    def generate_trend(self):

        ici = self.load_current_ici()

        trend = []

        for i in range(12):

            value = ici - (11 - i) * 1.2

            value = max(20, min(100, value))

            trend.append(round(value, 2))

        return trend

    # ==========================================================
    # COMPONENT DATAFRAME
    # ==========================================================

    def component_dataframe(self):

        components = self.component_scores()

        return pd.DataFrame({

            "Component": list(

                components.keys()

            ),

            "Score": list(

                components.values()

            )

        })

    # ==========================================================
    # EXECUTIVE SUMMARY
    # ==========================================================

    def executive_summary(self):

        ici = self.load_current_ici()

        status = self.market_status()

        confidence = self.confidence_level()

        return {

            "ICI": round(ici, 2),

            "Status": status,

            "Confidence": confidence,

            "Components": self.component_scores(),

            "Trend": self.generate_trend()

        }