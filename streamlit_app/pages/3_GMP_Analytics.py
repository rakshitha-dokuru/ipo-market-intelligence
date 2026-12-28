import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

st.title("GMP Analytics Dashboard")

# =========================
# LOAD DATA
# =========================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(__file__)
    )
)

DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "ipo_cleaned.csv"
)

df = pd.read_csv(DATA_PATH)

# =========================
# CREATE GMP PROXY
# =========================

df["GMP_Proxy"] = (
    df["CMP(NSE)"] -
    df["Offer Price"]
)

# =========================
# KPI METRICS
# =========================

st.subheader("Market Metrics")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Average GMP",
        round(df["GMP_Proxy"].mean(), 2)
    )

with col2:
    st.metric(
        "Average Listing Gain",
        round(df["Listing Gain"].mean(), 2)
    )

with col3:
    corr = round(
        df["GMP_Proxy"].corr(
            df["Listing Gain"]
        ),
        3
    )

    st.metric(
        "Correlation",
        corr
    )

# =========================
# SCATTER PLOT
# =========================

st.subheader(
    "GMP Proxy vs Listing Gain"
)

fig, ax = plt.subplots(
    figsize=(8,5)
)

ax.scatter(
    df["GMP_Proxy"],
    df["Listing Gain"],
    alpha=0.6
)

ax.set_xlabel("GMP Proxy")
ax.set_ylabel("Listing Gain (%)")

st.pyplot(fig)

# =========================
# REGRESSION PLOT
# =========================

st.subheader(
    "Regression Trend"
)

fig2, ax2 = plt.subplots(
    figsize=(8,5)
)

sns.regplot(
    x=df["GMP_Proxy"],
    y=df["Listing Gain"],
    ax=ax2
)

st.pyplot(fig2)

# =========================
# TOP GMP IPOs
# =========================

st.subheader(
    "Top GMP IPOs"
)

top_gmp = df.sort_values(
    "GMP_Proxy",
    ascending=False
)

st.dataframe(
    top_gmp[
        [
            "IPO_Name",
            "GMP_Proxy",
            "Listing Gain"
        ]
    ].head(10)
)

# =========================
# BENCHMARK TABLE
# =========================

st.subheader(
    "Benchmark Metrics"
)

benchmark = pd.DataFrame({

    "Metric":[
        "Average GMP",
        "Average Listing Gain",
        "Correlation"
    ],

    "Value":[
        round(df["GMP_Proxy"].mean(),2),
        round(df["Listing Gain"].mean(),2),
        corr
    ]

})

st.dataframe(benchmark)