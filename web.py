import streamlit as st
import google.generativeai as genai
genai.configure(api_key="AIzaSyCsfL54KrAxKEdU588uNQgB2C1pFVMMeME")
model=genai.GenerativeModel("gemini-2.5-flash")
pattern = "You are a cooking expert, answer only cooking related questions, if the question is not related to cooking then answer with 'I am sorry, I can only answer cooking related questions.'"
st.title("Cooking content generator")
a = st.text_input("Ask your question: ")
response = model.generate_content([pattern, a])
st.write(response.text)