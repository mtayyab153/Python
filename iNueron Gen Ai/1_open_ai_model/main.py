import openai
from openai import OpenAI
from pprint import pprint  # Add this import

my_key = "api_key"

openai.api_key = my_key

openai_models = openai.models.list()
pprint(list(openai_models))  # Use pprint for


client = OpenAI(
    api_key=my_key
) 

response = client.chat.completions.create(
    model="gpt-3.5-turbo",  # Specify the model
    messages=[ 
        {
            "role": "system",
            "content": "You are a helpful assistant."
        },
        {
            "role": "user",
            "content": "What is the capital of France?"
        }
    ])

print(response.choices[0].message['content'])  # Print the response content          