import google.generativeai as genai
from PIL import Image
img = Image.open(r"C:\Users\saran\Downloads\tiger.jpeg")
genai.configure(api_key="AIzaSyCsfL54KrAxKEdU588uNQgB2C1pFVMMeME")
model = genai.GenerativeModel("gemini-2.5-flash")
prompt = input("enter the question: ")
response = model.generate_content([prompt, img])
print(response.text)