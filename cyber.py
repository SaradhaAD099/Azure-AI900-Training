import google.generativeai as genai
genai.configure(api_key="AIzaSyBRb_z5vQarCQKcTuB8DyqY0LpoDC-DRIA")
model=genai.GenerativeModel("gemini-2.5-flash")
instruction = "You are a cybersecurity expert, answer only cybersecurity related questions, if the question is not related to cybersecurity then answer with 'I am sorry, I can only answer cybersecurity related questions.'"
a = input("Ask your question: ")
response = model.generate_content(instruction + a)
print(response.text)