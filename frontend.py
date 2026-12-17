import streamlit as st
import requests
import os
from dotenv import load_dotenv


load_dotenv()

api_key = os.getenv("SERVICE_API_KEYS").split(",")[0]

st.title("AI Question Answering")

question = st.text_input("Enter your question:")
context = st.text_area("Enter your context (optional):")

answer_type = st.radio(
    "Select answer type:",
    ("Substantial answer", "Concise answer")
)
if answer_type == "Substantial answer":
    endpoint = "http://localhost:8000/v2/answer"
else:
    endpoint = "http://localhost:8000/v1/answer-structured"

if st.button("Generate answer "):
    response = requests.post(
        endpoint,
        headers={"X-API-Key": api_key},
        json={
            "question": question,
            "context": context or None
        },
        timeout=60
    )
    
    if response.status_code == 200:
        data = response.json()
        if data['status'] == 'answered':
            st.success(data['answer'])
        else:
            st.warning("Please provide additional context.")
    else:
        st.error(f"Error: {response.status_code}")