import streamlit as st
import pandas as pd
import joblib


model = joblib.load("diabetes_dtc_model.pkl")

st.title("Diabetes Prediction App")
st.write("Enter patient details to predict diabetes outcome (0 = No, 1 = Yes)")


pregnancies = st.number_input("Number of Pregnancies", min_value=0, max_value=20, value=0)
glucose = st.number_input("Glucose Level", min_value=0, max_value=200, value=120)
blood_pressure = st.number_input("Blood Pressure", min_value=0, max_value=140, value=70)
skin_thickness = st.number_input("Skin Thickness", min_value=0, max_value=100, value=20)
insulin = st.number_input("Insulin Level", min_value=0, max_value=900, value=79)
bmi = st.number_input("BMI", min_value=0.0, max_value=70.0, value=25.0)
dpf = st.number_input("Diabetes Pedigree Function", min_value=0.0, max_value=3.0, value=0.5)
age = st.number_input("Age", min_value=1, max_value=120, value=30)

if st.button("Predict"):
    
    input_data = pd.DataFrame([[pregnancies, glucose, blood_pressure, skin_thickness,
                                insulin, bmi, dpf, age]],
                              columns=["Pregnancies", "Glucose", "BloodPressure",
                                       "SkinThickness", "Insulin", "BMI",
                                       "DiabetesPedigreeFunction", "Age"])
    
    
    prediction = model.predict(input_data)[0]
    
   
    if prediction == 1:
        st.success("This patient has diabetes.")
    else:
        st.success("This patient has no diabetes.")
