import streamlit as st
import numpy as np
import joblib
from PIL import Image

# Load Model
model = joblib.load("beer_model.pkl")

# Page Title
st.title("🍺 Beer Alcohol Prediction App")

# Heading
st.header("Enter Beer Consumption Details")

# Load and Display Image
image = Image.open("image.jpg")

st.image(image, width=500)

# Input Fields with Default Values
beer = st.number_input(
    "Beer Servings",
    min_value=0.0,
    value=50.0
)

spirit = st.number_input(
    "Spirit Servings",
    min_value=0.0,
    value=20.0
)

wine = st.number_input(
    "Wine Servings",
    min_value=0.0,
    value=10.0
)

# Prediction Button
if st.button("Predict Total Alcohol"):

    input_data = np.array([
        [beer, spirit, wine]
    ])

    prediction = model.predict(input_data)

    st.success(
        f"Predicted Total Litres of Pure Alcohol: {prediction[0]:.2f}"
    )