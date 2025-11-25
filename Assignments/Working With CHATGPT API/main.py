from openai import OpenAI

client = OpenAI(
    # This is the default and can be omitted
    api_key="OPEN_API_KEY"
)

response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {
            "role": "user",
            "content": "Sum of two numbers in python",
        }
    ]
)

print(response)