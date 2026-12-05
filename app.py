
from flask import Flask, request, send_from_directory
import joblib
import numpy as np
import pandas as pd
import streamlit as st

app = Flask(__name__)

# Load trained model
model = joblib.load('ridgecarpredictor')


# Home page
@app.route('/')
def home():
    return send_from_directory('.', 'index.html')


# Prediction route
@app.route('/predict', methods=['POST'])
def predict():

    present_price = float(request.form['Present_Price'])
    kms_driven = float(request.form['Kms_Driven'])
    fuel_type = float(request.form['Fuel_Type'])
    seller_type = float(request.form['Seller_Type'])
    transmission = float(request.form['Transmission'])
    owner = float(request.form['Owner'])
    age = float(request.form['Age'])

    # Create DataFrame
    data_new = pd.DataFrame({
        'Present_Price': [present_price],
        'Kms_Driven': [kms_driven],
        'Fuel_Type': [fuel_type],
        'Seller_Type': [seller_type],
        'Transmission': [transmission],
        'Owner': [owner],
        'Age': [age]
    })

    # Predict car price
    result = model.predict(data_new)

    prediction = round(result[0], 2)

    return f"""
        <h1>Car Price Prediction</h1>
        <h2>Estimated Car Price: {prediction} Lakhs</h2>
        <a href="/">Go Back</a>
    """


if __name__ == '__main__':
    app.run(debug=True)
