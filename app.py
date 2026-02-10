import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
import random

st.set_page_config(layout="wide")
st.title("🚨 Fraud Analytics Dashboard (Local Demo)")

# -------------------------------------------------
# GENERATE FAKE FRAUD DATA
# -------------------------------------------------

np.random.seed(42)

dates = pd.date_range(end=datetime.today(), periods=30)

data = []

for _ in range(1000):
    date = random.choice(dates)
    amount = np.random.randint(1000, 100000)
    risk_score = np.random.randint(10, 100)
    fraud_type = None

    if amount > 80000:
        fraud_type = "HIGH_AMOUNT"
    elif risk_score > 80:
        fraud_type = "HIGH_RISK_CUSTOMER"
    elif risk_score < 20:
        fraud_type = "KYC_ISSUE"

    data.append([
        random.randint(1000, 2000),  # Customer ID
        date,
        amount,
        risk_score,
        fraud_type
    ])

df = pd.DataFrame(data, columns=[
    "CUSTOMER_ID",
    "TXN_DATE",
    "AMOUNT",
    "RISK_SCORE",
    "FRAUD_TYPE"
])

# -------------------------------------------------
# KPI SECTION
# -------------------------------------------------

total_txn = len(df)
total_alerts = df["FRAUD_TYPE"].notna().sum()
fraud_exposure = df[df["FRAUD_TYPE"].notna()]["AMOUNT"].sum()
fraud_percent = round((total_alerts / total_txn) * 100, 2)

st.markdown("## 📊 Executive KPIs")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Transactions", total_txn)
c2.metric("Total Alerts", total_alerts)
c3.metric("Fraud Exposure", f"{fraud_exposure:,}")
c4.metric("Fraud %", f"{fraud_percent}%")

st.divider()

# -------------------------------------------------
# DATE FILTER
# -------------------------------------------------

st.markdown("## 📅 Fraud Trend")

trend = df.groupby("TXN_DATE")["FRAUD_TYPE"].count()

st.line_chart(trend)

st.divider()

# -------------------------------------------------
# FRAUD BY HOUR (Simulated)
# -------------------------------------------------

st.markdown("## ⏰ Fraud by Hour")

df["HOUR"] = np.random.randint(0, 24, size=len(df))
hour_summary = df[df["FRAUD_TYPE"].notna()].groupby("HOUR").size()

st.bar_chart(hour_summary)

st.divider()

# -------------------------------------------------
# FRAUD REASON ANALYSIS
# -------------------------------------------------

st.markdown("## ⚠ Fraud Root Cause")

reason_summary = df[df["FRAUD_TYPE"].notna()].groupby("FRAUD_TYPE").size()

st.bar_chart(reason_summary)

st.divider()

# -------------------------------------------------
# RISK FILTER
# -------------------------------------------------

st.markdown("## 🧠 Risk Analysis")

risk_filter = st.slider("Minimum Risk Score", 0, 100, 50)

filtered = df[df["RISK_SCORE"] >= risk_filter]

st.write("Transactions with Risk >=", risk_filter, ":", len(filtered))

risk_segment = filtered.copy()
risk_segment["RISK_LEVEL"] = risk_segment["RISK_SCORE"].apply(
    lambda x: "HIGH" if x >= 80 else "MEDIUM" if x >= 50 else "LOW"
)

risk_summary = risk_segment.groupby("RISK_LEVEL").size()

st.bar_chart(risk_summary)

st.divider()

# -------------------------------------------------
# TOP CUSTOMERS
# -------------------------------------------------

st.markdown("## 👤 Top Fraud Customers")

top_customers = df[df["FRAUD_TYPE"].notna()] \
    .groupby("CUSTOMER_ID") \
    .size() \
    .sort_values(ascending=False) \
    .head(10)

st.bar_chart(top_customers)

st.divider()

# -------------------------------------------------
# TRANSACTION EXPLORER
# -------------------------------------------------

st.markdown("## 🔍 Transaction Explorer")

search_id = st.number_input("Enter Customer ID", min_value=1000, max_value=2000)

result = df[df["CUSTOMER_ID"] == search_id]

st.dataframe(result)
