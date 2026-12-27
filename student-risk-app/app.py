from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

st.title("Student Depression Risk Checker")
st.write("Answer 9 short questions about study and daily life. A machine learning model will estimate the risk.")
st.info("This is a student project, not a medical diagnosis.")

age = st.slider("Age", 18, 34, 21)
gender = st.selectbox("Gender", ["Female", "Male"])
pressure = st.slider("Academic pressure (1 = low, 5 = high)", 1, 5, 3)
satisfaction = st.slider("Study satisfaction (1 = low, 5 = high)", 1, 5, 3)
hours = st.slider("Study hours per day", 0, 12, 6)
money = st.slider("Financial stress (1 = low, 5 = high)", 1, 5, 3)
sleep = st.selectbox("Sleep per night", ["Less than 5 hours", "5-6 hours", "7-8 hours", "More than 8 hours"])
diet = st.selectbox("Eating habits", ["Unhealthy", "Moderate", "Healthy"])
family = st.selectbox("Family history of mental illness", ["No", "Yes"])

if st.button("Show my result"):
    model = joblib.load(Path(__file__).parent / "model.pkl")

    answers = pd.DataFrame([{
        "Gender": {"Male": 1, "Female": 0}[gender],
        "Age": age,
        "Academic Pressure": pressure,
        "Study Satisfaction": satisfaction,
        "Sleep Duration": {"Less than 5 hours": 1, "5-6 hours": 2, "7-8 hours": 3, "More than 8 hours": 4}[sleep],
        "Dietary Habits": {"Unhealthy": 1, "Moderate": 2, "Healthy": 3}[diet],
        "Study Hours": hours,
        "Financial Stress": money,
        "Family History of Mental Illness": {"Yes": 1, "No": 0}[family],
    }])

    risk = model.predict_proba(answers)[0][1] * 100
    st.metric("Estimated risk", f"{risk:.0f}%")
    st.write("If you are finding things hard, please talk to someone you trust or a doctor.")
