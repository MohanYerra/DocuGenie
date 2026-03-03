
import streamlit as st
import requests, os

st.set_page_config(page_title="DocuGenie", page_icon="🧠")
st.title("DocuGenie 🧠")
api = os.getenv("API_URL", "http://localhost:8000/chat")

if "history" not in st.session_state:
    st.session_state["history"] = []

msg = st.chat_input("Ask a question...")
if msg:
    try:
        resp = requests.post(api, json={"message": msg}, timeout=60).json()
        st.session_state["history"].append(("user", msg))
        st.session_state["history"].append(("bot", resp.get("output","")))
    except Exception as e:
        st.error(f"API error: {e}")

for role, text in st.session_state["history"]:
    with st.chat_message("assistant" if role=="bot" else "user"):
        st.write(text)
