import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

st.title("IPO Comparison Dashboard")

# -------------------------
# DATA LOADING
# -------------------------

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

# -------------------------
# TABLE
# -------------------------

display_df = df[
    [
        "IPO_Name",
        "Listing Gain",
        "QIB",
        "Total"
    ]
].head(10)

display_df.columns = [
    "IPO",
    "Listing Gain",
    "QIB",
    "Total"
]

st.dataframe(display_df)

# -------------------------
# BAR CHART
# -------------------------

top_10 = df.sort_values(
    "Listing Gain",
    ascending=False
).head(10)

fig, ax = plt.subplots(figsize=(10,5))

ax.bar(
    top_10["IPO_Name"],
    top_10["Listing Gain"]
)

ax.set_title("Top IPO Listing Gains")
ax.set_ylabel("Listing Gain (%)")
plt.xticks(rotation=45)

st.pyplot(fig)

# -------------------------
# SUMMARY METRICS
# -------------------------

st.subheader("Market Summary")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Average Listing Gain",
        round(df["Listing Gain"].mean(),2)
    )

with col2:
    st.metric(
        "Maximum Gain",
        round(df["Listing Gain"].max(),2)
    )

with col3:
    st.metric(
        "Total IPOs",
        len(df)
    )

# -------------------------
# TOP PERFORMERS
# -------------------------

st.subheader("Top 5 IPOs")

st.dataframe(
    top_10[
        [
            "IPO_Name",
            "Listing Gain",
            "QIB",
            "Total"
        ]
    ].head(5)
)