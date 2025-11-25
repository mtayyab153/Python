import os
from langchain_google_genai import GoogleGenerativeAI

# os.environ["GOOGLE_API_KEY"] = "your_api_key_here"

llm = GoogleGenerativeAI(model="gemini-2.5-flash")
result = llm.invoke("What is the capital of France?")
print(result)