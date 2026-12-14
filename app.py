# Import libraries
import streamlit as st
import pandas as pd
import numpy as np
import joblib

# Load trained model
model = joblib.load("diabetes_model.pkl")

# Application title
st.title("Diabetes Prediction using Logistic Regression")

st.write("Enter the following details to predict the outcome.")

# User input fields
pregnancies = st.number_input("Pregnancies", min_value=0, value=1)

glucose = st.number_input("Glucose", min_value=0.0, value=120.0)

blood_pressure = st.number_input(
    "Blood Pressure", min_value=0.0, value=70.0
)

skin_thickness = st.number_input(
    "Skin Thickness", min_value=0.0, value=20.0
)

insulin = st.number_input("Insulin", min_value=0.0, value=80.0)

bmi = st.number_input("BMI", min_value=0.0, value=25.0)

dpf = st.number_input(
    "Diabetes Pedigree Function",
    min_value=0.0,
    value=0.5
)

age = st.number_input("Age", min_value=0, value=30)

# Prediction button
if st.button("Predict"):

    # Create input DataFrame
    input_data = pd.DataFrame({
        "Pregnancies": [pregnancies],
        "Glucose": [glucose],
        "BloodPressure": [blood_pressure],
        "SkinThickness": [skin_thickness],
        "Insulin": [insulin],
        "BMI": [bmi],
        "DiabetesPedigreeFunction": [dpf],
        "Age": [age]
    })

    # Replace invalid zero values with NaN
    zero_cols = [
        "Glucose",
        "BloodPressure",
        "SkinThickness",
        "Insulin",
        "BMI"
    ]

    input_data[zero_cols] = input_data[zero_cols].replace(
        0, np.nan
    )

    # Predict outcome
    prediction = model.predict(input_data)[0]

    # Predict probability
    probability = model.predict_proba(input_data)[0][1]

    # Display prediction
    if prediction == 1:
        st.warning("Predicted Outcome: Diabetes Positive")
    else:
        st.success("Predicted Outcome: Diabetes Negative")

    st.write(
        f"Estimated Positive-Class Probability: {probability:.2%}"
    )

st.caption(
    "Educational demonstration only. "
    "This prediction is not a medical diagnosis."
)