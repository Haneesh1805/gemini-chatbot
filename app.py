import os
import streamlit as st
from google import genai

GEMINI_API_KEY = st.secrets.get("GEMINI_API_KEY") or os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    st.error("GEMINI_API_KEY is not configured. Add it to .streamlit/secrets.toml or set the environment variable.")
    st.stop()

st.set_page_config(
    page_title="Gemini Chatbot",
    page_icon="🤖"
)

st.title("Gemini AI Chatbot")
st.caption("Built with Streamlit and Gemini API")

# Create Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
prompt = st.chat_input("Ask Gemini anything...")

if prompt:
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Gemini is thinking..."):
            response = client.models.generate_content(
                model="gemini-3.6-flash",
                contents=prompt
            )
            

            answer = response.text
            st.markdown(answer)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )