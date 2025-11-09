import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv
from database_tools import save_chat_history, load_chat_history, init_database

load_dotenv()
init_database()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-1.5-flash")

st.set_page_config(page_title="🐾 Cat Companion React Chat", page_icon="🐱")
st.title("🐾 Cat Companion Chatbot (React UI)")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = load_chat_history(10)

for chat in st.session_state.chat_history[::-1]:
    with st.chat_message("user"):
        st.markdown(chat["user"])
    with st.chat_message("assistant"):
        st.markdown(chat["bot"])

if prompt := st.chat_input("Ketik pertanyaanmu..."):
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Mimi berpikir... 🐾"):
            response = model.generate_content(f"Kamu adalah ahli kucing bernama Mimi. {prompt}")
            bot_reply = response.text
            st.markdown(bot_reply)

    save_chat_history(prompt, bot_reply)
    st.session_state.chat_history.insert(0, {"user": prompt, "bot": bot_reply})
