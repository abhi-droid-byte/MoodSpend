# app.py
import streamlit as st
st.write("🚀 MoodSpend AI is loading...")
import pandas as pd
from datetime import datetime
import os
from ml.preprocess import preprocess
from ml.clustering import cluster_expenses
from ml.anomaly import detect_impulse

DATA_PATH = "C:\\Users\\abhis\\MoodSpend\\data\\expenses.csv"

st.set_page_config(page_title="MoodSpend AI", layout="centered")
st.title("💰 MoodSpend AI")
st.subheader("Understand *why* you spend, not just where")

# Load or create data
if os.path.exists(DATA_PATH):
    df = pd.read_csv(DATA_PATH)
else:
    df = pd.DataFrame(columns=["amount","category","mood","hour","day","time_gap"])

# ---- Input Section ----
st.header("Log an Expense (5 seconds)")

amount = st.number_input("Amount (₹)", min_value=1)
category = st.selectbox("Category", ["Food","Shopping","Travel","Entertainment","Bills","Other"])
mood = st.selectbox("Mood", ["Happy 🙂","Neutral 😐","Stressed 😤","Sad 😔","Bored 😴"])

if st.button("Add Expense"):
    now = datetime.now()
    hour = now.hour
    day = now.weekday()

    if len(df) == 0:
        time_gap = 0
    else:
        time_gap = hour - df.iloc[-1]["hour"]

    new_row = {
        "amount": amount,
        "category": category,
        "mood": mood,
        "hour": hour,
        "day": day,
        "time_gap": abs(time_gap)
    }

    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    df.to_csv(DATA_PATH, index=False)

    st.success("Expense logged successfully!")



st.header("📊 Emotional Spending Insights")

if len(df) > 5:
    features = preprocess(df)
    df["cluster"] = cluster_expenses(features)
    df = detect_impulse(df)

    st.subheader("Impulse Spending Alerts")
    impulse_df = df[df["impulse"] == True]

    if len(impulse_df) == 0:
        st.success("No impulsive spending detected 🎉")
    else:
        st.warning(f"{len(impulse_df)} impulsive purchases detected")

    st.subheader("Mood vs Average Spend")
    mood_avg = df.groupby("mood")["amount"].mean()
    st.bar_chart(mood_avg)
else:
    st.info("Log at least 5 expenses to unlock insights")