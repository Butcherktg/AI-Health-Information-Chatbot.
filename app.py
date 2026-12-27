import os
import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="AI Health Information Assistant", page_icon="🩺")
st.title("🩺 AI Health Information Assistant")
st.caption("A Generative AI chatbot for general health education")

st.warning(
    "This chatbot provides general health information only. It is not a doctor, "
    "cannot diagnose conditions, and must not be used for emergencies. "
    "For severe symptoms or an emergency, contact a qualified health professional "
    "or go to the nearest emergency department."
)

api_key = st.text_input("Enter your Gemini API key", type="password",
                        help="Get an API key from Google AI Studio.")
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Ask a general health question...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    if not api_key:
        answer = "Please enter your Gemini API key above to start the chatbot."
    else:
        try:
            client = genai.Client(api_key=api_key)
            history = []
            for item in st.session_state.messages[:-1]:
                role = "user" if item["role"] == "user" else "model"
                history.append(types.Content(role=role, parts=[types.Part(text=item["content"])]))

            chat = client.chats.create(
                model="gemini-2.5-flash",
                history=history,
                config=types.GenerateContentConfig(
                    system_instruction=(
                        "You are a careful health education assistant. Give clear, "
                        "plain-language general health information. Do not diagnose, "
                        "prescribe medicines, or recommend changing prescribed treatment. "
                        "Ask the user to consult a qualified clinician for personal advice. "
                        "For possible emergency symptoms such as difficulty breathing, "
                        "chest pain, severe bleeding, unconsciousness, or stroke signs, "
                        "tell the user to seek emergency care immediately. Be respectful "
                        "and concise. Mention uncertainty where appropriate."
                    ),
                    temperature=0.3,
                    max_output_tokens=600,
                ),
            )
            response = chat.send_message(prompt)
            answer = response.text or "Sorry, I could not generate a response. Please try again."
        except Exception as e:
            answer = f"Unable to connect to the AI service. Check your API key and internet connection. Details: {e}"

    with st.chat_message("assistant"):
        st.markdown(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer})

with st.sidebar:
    st.header("About this project")
    st.write(
        "This prototype uses Google's Gemini generative AI model to answer "
        "general health-education questions in conversational language."
    )
    st.write("**Problem addressed:** People may struggle to understand basic health information.")
    st.write("**Limitations:** It does not diagnose, prescribe, or replace professional care.")
    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()
