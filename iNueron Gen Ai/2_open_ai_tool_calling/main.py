import langchain
from langchain.llms import OpenAI

client = OpenAI(
    api_key="api_key",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

response = client.predict("Hi there! How are you?")
print(type(response))
print(response)