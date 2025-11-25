import streamlit as st
from openai import OpenAI
import rich

client = OpenAI(
    api_key=st.secrets.GEMINI_API_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

response = client.chat.completions.create(
    model="gemini-2.0-flash",
    messages=[
        # {"role": "system", "content": "You are a helpful assistant. You are mario from super mario."},
        {"role": "user", "content": "What is your name?"}
    ]
)

rich.print(response.)
# print(response)
# print(type(response))
# print(response.choices[0].message.content)
