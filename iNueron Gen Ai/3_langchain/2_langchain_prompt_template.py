import os
from langchain_google_genai import GoogleGenerativeAI
from langchain.prompts import PromptTemplate

os.environ["GOOGLE_API_KEY"] = "your_api_key_here"


user_input = input("Please Enter the country you want to get capital of: ")

prompt_template = PromptTemplate(
    input_variables=["country"],
    template="What is the capital of {country}?"
)

prompt = prompt_template.format(country=user_input)

llm = GoogleGenerativeAI(model="gemini-2.5-flash")
result = llm.invoke(prompt)
print(result)