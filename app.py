import joblib
import streamlit as st

model = joblib.load("model.pkl")

st.title("Crop Recommendation System")

n = st.number_input("Nitrogen (N)", value=90.0)
p = st.number_input("Phosphorus (P)", value=42.0)
k = st.number_input("Potassium (K)", value=43.0)
temp = st.number_input("Temperature (°C)", value=21.0)
humidity = st.number_input("Humidity (%)", value=82.0)
ph = st.number_input("pH", value=6.5)
rainfall = st.number_input("Rainfall (mm)", value=200.0)

if st.button("Predict Crop"):
    prediction = model.predict([[n, p, k, temp, humidity, ph, rainfall]])[0]
    st.success(f"Recommended Crop: {prediction}")
    