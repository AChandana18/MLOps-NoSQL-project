import streamlit as st

st.title("Customer Monthly Charge Predictor")

# Collect user input
age = st.number_input("Enter Age", min_value=0)
tenure = st.number_input("Enter Tenure (in years)", min_value=0)
services = st.multiselect("Select Subscribed Services", ["Internet", "Phone", "TV"])

# Submit button
if st.button("Predict"):
    # Send data to FastAPI
    import requests
    payload = {
        "age": int(age),
        "tenure": int(tenure),
        "services": services
    }
    try:
        response = requests.post("http://127.0.0.1:8000/predict/", json=payload)
        result = response.json()
        st.success(f"Predicted Monthly Charge: ${result['predicted_monthly_charge']}")
    except Exception as e:
        st.error(f"Error connecting to backend: {e}")
