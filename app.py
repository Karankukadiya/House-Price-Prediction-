import streamlit as st
import joblib
import numpy as np

# Load trained model
model = joblib.load("house_price_model.pkl")

st.title("🏠House Price Prediction")

# Input fields for user
size = st.number_input("Size (sqft)", min_value=500, max_value=10000, value=2306)
bedrooms = st.number_input("Number of Bedrooms", min_value=1, max_value=10, value=5)
location_index = st.number_input("Location Index", min_value=1, max_value=10, value=3)
age = st.number_input("Age of Property (years)", min_value=0, max_value=100, value=21)

# Prediction button
if st.button("Predict Price"):
    input_data = np.array([[size, bedrooms, location_index, age]])
    predicted_price = model.predict(input_data)
    st.success(f"Predicted Price: ₹ {predicted_price[0]:,.2f}")