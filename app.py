
import streamlit as st
import pandas as pd
import pickle

# Load trained model
with open('rf_model.pkl', 'rb') as f:
    model = pickle.load(f)

st.set_page_config(page_title="AI Water Quality Monitor", layout="centered")

st.title("💧 AI-Driven Water Quality Assessment")

st.write("Enter water parameters to check safety:")

# Input fields
ph = st.number_input("pH", 0.0, 14.0, 7.0)
hardness = st.number_input("Hardness", 0.0, 500.0, 180.0)
solids = st.number_input("Solids", 0.0, 100000.0, 20000.0)
chloramines = st.number_input("Chloramines", 0.0, 15.0, 7.0)
sulfate = st.number_input("Sulfate", 0.0, 500.0, 330.0)
conductivity = st.number_input("Conductivity", 0.0, 1000.0, 420.0)
organic_carbon = st.number_input("Organic Carbon", 0.0, 50.0, 14.0)
trihalomethanes = st.number_input("Trihalomethanes", 0.0, 200.0, 65.0)
turbidity = st.number_input("Turbidity", 0.0, 10.0, 4.0)

if st.button("Analyze Water"):

    quality_score = (
        ph +
        hardness/100 +
        solids/10000 +
        chloramines +
        sulfate/100 +
        conductivity/100 +
        organic_carbon +
        trihalomethanes/10 +
        turbidity
    )

    input_data = pd.DataFrame([[
        ph, hardness, solids, chloramines, sulfate,
        conductivity, organic_carbon, trihalomethanes,
        turbidity, quality_score
    ]], columns=[
        'ph','Hardness','Solids','Chloramines','Sulfate',
        'Conductivity','Organic_carbon','Trihalomethanes',
        'Turbidity','quality_score'
    ])

    prob = model.predict_proba(input_data)[0][1]
    health = round(prob * 100, 2)

    if health >= 70:
        status = "SAFE ✅"
    elif health >= 40:
        status = "MONITOR ⚠️"
    else:
        status = "UNSAFE 🚨"

    st.subheader("Result")
    st.write("Health Score:", health, "%")
    st.write("Status:", status)
