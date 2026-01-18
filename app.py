import google.generativeai as genai
from prompts import startup_validation_prompt

genai.configure(api_key="YOUR_GEMINI_API_KEY")

model = genai.GenerativeModel("gemini-pro")

idea = input("Enter your startup idea: ")

prompt = startup_validation_prompt(idea)
response = model.generate_content(prompt)

print("\n📊 Startup Idea Validation Result:\n")
print(response.text)
