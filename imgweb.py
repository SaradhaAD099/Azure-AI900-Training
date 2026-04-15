import streamlit as st
import google.generativeai as genai
import requests
st.title("Image Generation")
prompt="A beautiful landscape with mountains and a river"
url="https://image.pollinations.ai/prompt/"+ requests.utils.quote(prompt)
img=requests.get(url).content
with open("b.png","wb") as f:
    f.write(img)
    st.image("b.png")