import streamlit as st
import pandas as pd
import joblib
# page configuration
st.set_page_config(page_title="Car Price Prediction", page_icon="🚗",
layout="centered" )
# streamlit run main.py
model = joblib.load('ridgecarpredictor')
st.title("Car Price Prediction")
st.subheader("Enter the details of the car to predict its price")
st.divider()
st.header("enter Car Details")
p1 = st.number_input("Present Price (in Lakhs)", min_value=0.0, value=9.34)
p2 = st.number_input("Kilometers Driven", min_value=0, value=15000)
p3 = st.selectbox("Fuel Type", ['Petrol', 'Diesel', 'CNG'])
p4 = st.selectbox("Seller Type", ['Dealer', 'Individual'])
p5 = st.selectbox("Transmission Type", ['Manual', 'Automatic'])
p6 = st.selectbox("prior owners", [0, 1, 2])
p7 = st.number_input("Car Age(years)", min_value=0, value=5)
fuel_type={'Petrol':0, 'Diesel':1, 'CNG':2}
seller_type={'Dealer':0, 'Individual':1}
transmission={'Manual':0, 'Automatic':1}
# prediction button
if st.button("predict car price",use_container_width=True):
    data_new = pd.DataFrame({
        'Present_Price': [p1],
        'Kms_Driven': [p2],
        'Fuel_Type': [fuel_type[p3]],
        'Seller_Type': [seller_type[p4]],
        'Transmission': [transmission[p5]],
        'Owner': [p6],
        'Age': [p7]
    })
    result = model.predict(data_new)
    st.success("car price prediction is done successfully")
    st.metric("Estimated Car Price (in Lakhs)", round(result[0], 2))

st.caption("This app is developed by vismaya vk")