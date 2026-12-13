import streamlit as st
import joblib
import pandas as pd

from pathlib import Path

model = joblib.load(Path(__file__).parent / "model.pkl")

st.title("House Price Prediction System")

st.write("Enter the house details to predict its price.")

st.divider()

area = st.number_input(
    "House Area (sq. ft.)",
    min_value=100,
    max_value=10000,
    value=1500
)

bedrooms = st.number_input(
    "Number of Bedrooms",
    min_value=1,
    max_value=10,
    value=3
)

age = st.number_input(
    "Age of House (Years)",
    min_value=0,
    max_value=100,
    value=5
)

if st.button("Predict House Price"):

    input_data = pd.DataFrame({
        "area": [area],
        "bedrooms": [bedrooms],
        "age": [age]
    })

    prediction = model.predict(input_data)

    st.success(
        "Predicted House Price: ₹"
        + format(float(prediction[0]), ",.2f")
    )