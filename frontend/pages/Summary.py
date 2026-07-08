import streamlit as st
import requests

st.set_page_config(
    page_title="AI Summary",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Summary Generator")

st.write("Generate intelligent summaries from your uploaded PDF.")

summary_type = st.selectbox(
    "Select Summary Type",
    [
        "short",
        "medium",
        "detailed"
    ]
)

if st.button("Generate Summary"):

    response = requests.post(
    "http://127.0.0.1:8000/summary",
    json={
        "summary_type": summary_type
    }
)

    if response.status_code == 200:
        st.success(response.json()["summary"])
    else:
        st.error(response.text)

   