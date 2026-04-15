import streamlit as st
import google.generativeai as genai
from PIL import Image
img = Image.open(r"C:\Users\saran\OneDrive\Pictures\Screenshots\Screenshot 2026-04-01 143926.png")
genai.configure(api_key="AIzaSyCsfL54KrAxKEdU588uNQgB2C1pFVMMeME")
model = genai.GenerativeModel("gemini-2.5-flash")
st.title("Image content generator")
prompt = st.text_input("Enter the question: ")
response = model.generate_content([prompt, img])
st.write(response.text)