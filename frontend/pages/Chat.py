# -------------------------------
# Chat
# -------------------------------

# st.subheader("💬 Ask Questions")

# question = st.text_input(
#     "Ask anything from your PDF"
# )

# if st.button("Ask AI", use_container_width=True):

#     response = requests.post(
#         "http://127.0.0.1:8000/chat",
#         json={
#             "question": question
#         }
#     )

#     if response.status_code == 200:
#         st.success(response.json()["answer"])
#     else:
#         st.error(response.text)

# # st.divider()

import streamlit as st
import requests

st.title("💬 AI Chat")

question = st.text_input(
    "Ask anything from your PDF"
)

if st.button("Ask AI", use_container_width=True):

    response = requests.post(
        "http://127.0.0.1:8000/chat",
        json={
            "question": question
        }
    )

    if response.status_code == 200:
        st.success(response.json()["answer"])
    else:
        st.error(response.text)