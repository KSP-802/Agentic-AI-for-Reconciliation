import streamlit as st
import requests
import base64

st.title("Agentic AI Assistant")

query = st.text_input("Ask a question:")

if st.button("Run"):
    res = requests.post("http://localhost:8000/chat", params={"q": query}).json()
    st.json(res)
    if "image_b64" in res:
        st.image(base64.b64decode(res["image_b64"]))