import streamlit as st
import boto3
import json

st.title("ML Prediction App")

feature1 = st.number_input("Feature 1")
feature2 = st.number_input("Feature 2")

if st.button("Predict"):

    runtime = boto3.client("sagemaker-runtime", region_name="ap-southeast-2")

    payload = json.dumps({
        "inputs": [[feature1, feature2]]
    })

    response = runtime.invoke_endpoint(
        EndpointName="YOUR-ENDPOINT-NAME",
        ContentType="application/json",
        Body=payload
    )

    result = response["Body"].read().decode()

    st.success(f"Hasil Prediksi: {result}")