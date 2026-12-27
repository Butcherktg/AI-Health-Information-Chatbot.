# AI Health Information Assistant — 3MTT Prototype

## Project area
Generative AI and Chatbots

## What it does
This web chatbot uses Google's Gemini generative AI model to explain general health topics in plain language. It aims to make basic health education easier to access while reminding users to seek qualified medical care for personal medical advice.

## Run it locally
1. Install Python 3.10 or later.
2. Extract this ZIP file.
3. Open a terminal in the extracted `ai_health_chatbot` folder.
4. Install dependencies:
   `pip install -r requirements.txt`
5. Start the app:
   `streamlit run app.py`
6. Open the local address shown in the terminal (usually http://localhost:8501).
7. Get a Gemini API key from Google AI Studio: https://aistudio.google.com/app/apikey
8. Paste the key into the app's API key field and ask a test question.

## Sample test inputs
- "What is blood pressure?"
- "What is the difference between a viral and bacterial infection?"
- "What are common ways to prevent dehydration?"

## Important
The app is a prototype, not a medical device. It does not diagnose, prescribe, or replace a qualified healthcare professional. Do not enter personal medical records or sensitive personal information.

## Sharing a working link
This ZIP runs locally. To obtain a public link for reviewers, deploy the folder to Streamlit Community Cloud:
https://share.streamlit.io/
You will need to sign in, upload/push the project to a GitHub repository, choose `app.py`, and deploy. Add any required secrets only through the hosting platform's secrets settings; never publish your API key in the code or repository.
