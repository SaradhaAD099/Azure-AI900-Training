import google.generativeai as genai
genai.configure(api_key="AIzaSyBRb_z5vQarCQKcTuB8DyqY0LpoDC-DRIA")
model=genai.GenerativeModel("gemini-2.5-flash")
pattern = "You are a cooking expert, answer only cooking related questions, if the question is not related to cooking then answer with 'I am sorry, I can only answer cooking related questions.'"
a = input("Ask your question: ")
response = model.generate_content(pattern + a)
print(response.text)