import os

# ==========================================
# PROJECT PATHS
# ==========================================

BASE_DIR = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        ".."
    )
)

DATA_DIR = os.path.join(BASE_DIR, "data")
MODEL_DIR = os.path.join(BASE_DIR, "models")

PROCESSED_DATA = os.path.join(
    DATA_DIR,
    "processed",
    "ipo_cleaned.csv"
)

DYNAMIC_ICI_FILE = os.path.join(
    DATA_DIR,
    "dynamic_ici.json"
)

MODEL_FILE = os.path.join(
    MODEL_DIR,
    "hybrid_rf.pkl"
)

SCALER_FILE = os.path.join(
    MODEL_DIR,
    "scaler.pkl"
)

# ==========================================
# APPLICATION
# ==========================================

APP_NAME = "IPOVision AI"

APP_VERSION = "2.0"

PAGE_TITLE = "IPO Market Intelligence Platform"

# ==========================================
# MODEL
# ==========================================

MODEL_NAME = "Hybrid Random Forest"

MODEL_RELIABILITY = 47.06

# ==========================================
# COLORS
# ==========================================

PRIMARY_COLOR = "#2563EB"

SUCCESS_COLOR = "#16A34A"

WARNING_COLOR = "#F59E0B"

DANGER_COLOR = "#DC2626"

SECONDARY_COLOR = "#7C3AED"

BACKGROUND_COLOR = "#F4F7FB"

# ==========================================
# GAUGE LIMITS
# ==========================================

GAUGE_MIN = 0

GAUGE_MAX = 100

# ==========================================
# RECOMMENDATION THRESHOLDS
# ==========================================

BUY_THRESHOLD = 14

WATCH_THRESHOLD = 8