import json
import os


# ==========================================
# LOAD DYNAMIC ICI
# ==========================================

def load_dynamic_ici(base_dir):

    ici_file = os.path.join(
        base_dir,
        "data",
        "dynamic_ici.json"
    )

    try:

        with open(ici_file, "r") as f:

            return json.load(f)["ici"]

    except:

        return 67.89


# ==========================================
# SUCCESS RATE
# ==========================================

def calculate_success_rate(df):

    return round(

        (
            (df["Listing Gain"] > 0).sum()
            / len(df)
        ) * 100,

        2

    )


# ==========================================
# AVERAGE LISTING GAIN
# ==========================================

def calculate_average_gain(df):

    return round(

        df["Listing Gain"].mean(),

        2

    )


# ==========================================
# AVERAGE GMP
# ==========================================

def calculate_average_gmp(df):

    return round(

        df["GMP_Proxy"].mean(),

        2

    )


# ==========================================
# MARKET HEALTH
# ==========================================

def calculate_market_health(df, ici_score):

    success_rate = calculate_success_rate(df)

    return round(

        (
            success_rate +
            ici_score
        ) / 2,

        2

    )


# ==========================================
# BEST IPO
# ==========================================

def get_best_ipo(df):

    row = df.loc[
        df["Listing Gain"].idxmax()
    ]

    return row["IPO_Name"], round(
        row["Listing Gain"],
        2
    )


# ==========================================
# WORST IPO
# ==========================================

def get_worst_ipo(df):

    row = df.loc[
        df["Listing Gain"].idxmin()
    ]

    return row["IPO_Name"], round(
        row["Listing Gain"],
        2
    )


# ==========================================
# MODEL RELIABILITY
# ==========================================

def model_reliability():

    return 47.06


# ==========================================
# MARKET STATUS
# ==========================================

def market_status(success_rate):

    if success_rate >= 70:
        return "Healthy"

    elif success_rate >= 50:
        return "Stable"

    else:
        return "Weak"


# ==========================================
# RISK LEVEL
# ==========================================

def risk_level(avg_gain):

    if avg_gain >= 20:
        return "Low"

    elif avg_gain >= 10:
        return "Medium"

    return "High"


# ==========================================
# AI RECOMMENDATION
# ==========================================

def ai_recommendation(ici, success_rate):

    if ici >= 70 and success_rate >= 70:
        return "BUY"

    elif ici >= 50:
        return "WATCH"

    return "HOLD"