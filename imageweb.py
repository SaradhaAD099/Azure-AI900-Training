import streamlit as st
import google.generativeai as genai
from PIL import Image
genai.configure(api_key="AIzaSyCsfL54KrAxKEdU588uNQgB2C1pFVMMeME")
model=genai.GenerativeModel("gemini-2.5-flash")
st.title("Image Analysis")
a=st.file_uploader("Upload an image",type=["png","jpg","jpeg"])
prompt=st.text_input("Enter your question: ")
if st.button('submit'):
    img=Image.open(a)
    response=model.generate_content([img,prompt])
    st.write(response .text)