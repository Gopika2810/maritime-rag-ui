import streamlit as st
import requests

API_URL = "https://linty-shona-unhayed.ngrok-free.dev/ask"

st.title("Maritime RAG Assistant")

question = st.text_input("Ask a maritime question")

if st.button("Submit"):

    params = {"question": question}

    response = requests.get(API_URL, params=params)

    result = response.json()

    st.subheader("Answer")
    st.write(result["Answer"])

    st.subheader("Sources")
    for s in result["Sources"]:
        st.write(s)