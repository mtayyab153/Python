import os
from langchain_google_genai import GoogleGenerativeAI

os.environ["GOOGLE_API_KEY"] = "your_api_key_here"

llm = GoogleGenerativeAI(model="gemini-2.5-flash")
result = llm.invoke("Can you tell me who won the recent cricket world cup in 2024?")
print(result)