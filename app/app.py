import streamlit as st
import pandas as pd
import joblib


# Load Model
model = joblib.load(
    "models/water_leak_model.pkl"
)


# Title
st.title("💧 Water Leak Anomaly Detection System")

st.write(
    "AI-based system to identify pipeline conditions requiring field inspection."
)


# Input Features

flow = st.number_input(
    "Flow Rate (LPM)",
    value=100.0
)

pressure = st.number_input(
    "Pressure (bar)",
    value=3.0
)

temperature = st.number_input(
    "Temperature (°C)",
    value=25.0
)

rainfall = st.number_input(
    "Rainfall (mm)",
    value=0.0
)

pipe_age = st.number_input(
    "Pipe Age (years)",
    value=10
)

diameter = st.number_input(
    "Pipe Diameter (mm)",
    value=300
)

vibration = st.number_input(
    "Vibration",
    value=0.5
)


# Prediction Button

if st.button("Predict Leak Status"):

    input_data = pd.DataFrame({

        "FlowRate_LPM":[flow],
        "Pressure_bar":[pressure],
        "Temperature_C":[temperature],
        "Rainfall_mm":[rainfall],
        "PipeAge_years":[pipe_age],
        "PipeDiameter_mm":[diameter],
        "Vibration":[vibration],

        "District_Zone_B":[0],
        "District_Zone_C":[1],
        "District_Zone_D":[0],

        "PipeMaterial_PVC":[1],
        "PipeMaterial_Steel":[0]

    })


    # Match training features
    input_data = input_data[model.feature_names_in_]


    # Prediction
    prediction = model.predict(input_data)


    if prediction[0] == 1:

        st.error(
            "⚠️ Leak detected - Field inspection required"
        )

    else:

        st.success(
            "✅ Normal condition - No immediate action required"
        )