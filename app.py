import streamlit as st
import pandas as pd
import joblib

model = joblib.load("vehicle_maintenance_model.pkl")

st.title("🚗 Vehicle Maintenance Prediction")
st.write("Enter vehicle details below.")

vehicle_type = st.selectbox(
    "Vehicle Type",
    ["Truck", "Van", "Bus", "Car"]
)

vehicle_age = st.number_input(
    "Vehicle Age (Years)",
    min_value=0.2,
    max_value=22.0,
    value=5.0
)

manufacturer = st.selectbox(
    "Manufacturer Category",
    ["Domestic", "Asian", "European", "Commercial_OEM"]
)

fuel_type = st.selectbox(
    "Fuel Type",
    ["Diesel", "Electric", "Hybrid", "Petrol"]
)

mileage = st.number_input(
    "Mileage (KM)",
    min_value=1000.0,
    max_value=950000.0,
    value=50000.0
)

daily_distance = st.number_input(
    "Average Daily Distance (KM)",
    min_value=8.0,
    max_value=399.6,
    value=40.0
)

engine_hours = st.number_input(
    "Engine Hours",
    min_value=50.0,
    max_value=30542.7,
    value=2500.0
)

last_service = st.number_input(
    "Last Service (Days Ago)",
    min_value=1,
    max_value=730,
    value=100
)

previous_repairs = st.number_input(
    "Previous Repairs Count",
    min_value=0,
    max_value=15,
    value=2
)

engine_temp = st.number_input(
    "Engine Temperature (°C)",
    min_value=73.7,
    max_value=130.3,
    value=90.0
)

engine_vibration = st.number_input(
    "Engine Vibration Level",
    min_value=0.08,
    max_value=2.75,
    value=0.5
)

battery_voltage = st.number_input(
    "Battery Voltage",
    min_value=10.81,
    max_value=14.23,
    value=12.5
)

oil_pressure = st.number_input(
    "Oil Pressure",
    min_value=12.0,
    max_value=72.2,
    value=40.0
)

brake_wear = st.number_input(
    "Brake Wear Percentage",
    min_value=5.0,
    max_value=98.4,
    value=40.0
)

tire_pressure = st.number_input(
    "Tire Pressure (PSI)",
    min_value=24.5,
    max_value=114.0,
    value=32.0
)

if st.button("Predict"):

    input_data = pd.DataFrame({
        "Vehicle_Type": [vehicle_type],
        "Vehicle_Age_Years": [vehicle_age],
        "Manufacturer_Category": [manufacturer],
        "Fuel_Type": [fuel_type],
        "Mileage_KM": [mileage],
        "Average_Daily_Distance_KM": [daily_distance],
        "Engine_Hours": [engine_hours],
        "Last_Service_Days_Ago": [last_service],
        "Previous_Repairs_Count": [previous_repairs],
        "Engine_Temperature_C": [engine_temp],
        "Engine_Vibration_Level": [engine_vibration],
        "Battery_Voltage": [battery_voltage],
        "Oil_Pressure": [oil_pressure],
        "Brake_Wear_Percentage": [brake_wear],
        "Tire_Pressure_PSI": [tire_pressure]
    })

    prediction = model.predict(input_data)[0]

    if prediction == 1:
        st.error("⚠️ Maintenance Required")
    else:
        st.success("✅ Maintenance Not Required")