import streamlit as st
import requests

st.title("🎙️ Voice AI Agent")

user_input = st.text_input("Enter text to process:")

if st.button("Send to Backend"):
    if user_input.strip():
        response = requests.post("http://127.0.0.1:8000/process/", json={"text": user_input})
        if response.status_code == 200:
            st.success(response.json()["response"])
        else:
            st.error("Error communicating with backend")

